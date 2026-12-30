"""Find the four corners of a document in a photo."""
import cv2
import numpy as np


def order_points(pts):
    """Return corners as top-left, top-right, bottom-right, bottom-left."""
    pts = np.array(pts, dtype="float32")
    center = pts.mean(axis=0)
    # Sort clockwise by angle around the centre, so no corner is picked twice.
    angles = np.arctan2(pts[:, 1] - center[1], pts[:, 0] - center[0])
    pts = pts[np.argsort(angles)]
    start = np.argmin(pts.sum(axis=1))  # top-left has the smallest x + y
    return np.roll(pts, -start, axis=0)


def full_image_corners(image):
    h, w = image.shape[:2]
    return np.array([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]], dtype="float32")


def detect_document(image):
    """Return 4 ordered corners in original pixels, or None if not found."""
    # Work on a small copy: faster, and less fine noise.
    scale = min(1.0, 800 / max(image.shape[:2]))
    small = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)

    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)          # remove grain
    edges = cv2.Canny(blur, 50, 150)                  # outline strong edges
    edges = cv2.dilate(edges, np.ones((3, 3), np.uint8))  # close small gaps

    contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    min_area = 0.2 * small.shape[0] * small.shape[1]

    for contour in sorted(contours, key=cv2.contourArea, reverse=True):
        if cv2.contourArea(contour) < min_area:
            break
        # Simplify the outline; a sheet of paper should reduce to 4 points.
        approx = cv2.approxPolyDP(contour, 0.02 * cv2.arcLength(contour, True), True)
        if len(approx) == 4 and cv2.isContourConvex(approx):
            return order_points(approx.reshape(4, 2) / scale)
    return None
