import hashlib
import io

import cv2
import numpy as np
import streamlit as st
from PIL import Image, ImageOps

from scanner.detector import detect_document, full_image_corners, order_points
from scanner.filters import FILTERS
from scanner.transform import four_point_transform

MAX_SIDE = 2000  # keeps memory low on free hosting


def load_image(data):
    """Bytes to a BGR array, respecting the phone's rotation tag."""
    image = ImageOps.exif_transpose(Image.open(io.BytesIO(data))).convert("RGB")
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)


def to_file(image, fmt):
    """Encode a scan as PNG or PDF bytes."""
    if image.ndim == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    buffer = io.BytesIO()
    Image.fromarray(image).save(buffer, format=fmt)
    return buffer.getvalue()


def adjust_corners(image, start, key):
    """Eight sliders, two per corner."""
    h, w = image.shape[:2]
    points = []
    names = ["Top left", "Top right", "Bottom right", "Bottom left"]
    for name, (x, y) in zip(names, start):
        left, right = st.columns(2)
        px = left.slider(f"{name}, across", 0, w - 1, int(np.clip(x, 0, w - 1)), key=f"{key}{name}x")
        py = right.slider(f"{name}, down", 0, h - 1, int(np.clip(y, 0, h - 1)), key=f"{key}{name}y")
        points.append((px, py))
    return order_points(points)


st.set_page_config(page_title="Scanly", page_icon="📄")
st.title("Scanly")
st.write("Turn a photo of a page or receipt into a flat, clean scan.")

source = st.radio("Image source", ["Upload", "Camera"], horizontal=True)
if source == "Upload":
    file = st.file_uploader("Choose a photo", type=["jpg", "jpeg", "png"])
else:
    file = st.camera_input("Take a photo")

if file is None:
    st.stop()

data = file.getvalue()
try:
    image = load_image(data)
except Exception:
    st.error("That file could not be read. Try another JPG or PNG.")
    st.stop()

key = hashlib.md5(data).hexdigest()  # new image, fresh sliders
corners = detect_document(image)
found = corners is not None
if not found:
    corners = full_image_corners(image)
    st.warning("No document edges found. Set the corners below.")

if st.toggle("Adjust corners", value=not found, key=f"{key}toggle"):
    corners = adjust_corners(image, corners, key)

choice = st.selectbox("Filter", list(FILTERS))

try:
    scan = FILTERS[choice](four_point_transform(image, corners))
except ValueError as error:
    st.error(str(error))
    st.stop()

outline = image.copy()
thickness = max(2, max(image.shape[:2]) // 200)
cv2.polylines(outline, [corners.astype(np.int32)], True, (153, 72, 219), thickness)

before, after = st.columns(2)
before.image(outline, channels="BGR", caption="Original")
after.image(scan, channels="BGR" if scan.ndim == 3 else "RGB", caption="Scan")

png, pdf = st.columns(2)
png.download_button("Download PNG", to_file(scan, "PNG"), "scan.png", "image/png")
pdf.download_button("Download PDF", to_file(scan, "PDF"), "scan.pdf", "application/pdf")
