"""Flatten a tilted document into a top-down view."""
import cv2
import numpy as np

from .detector import order_points


def four_point_transform(image, corners):
    rect = order_points(corners)
    tl, tr, br, bl = rect
    width = int(max(np.linalg.norm(tr - tl), np.linalg.norm(br - bl)))
    height = int(max(np.linalg.norm(bl - tl), np.linalg.norm(br - tr)))
    if width < 10 or height < 10:
        raise ValueError("The corners are too close together. Move them apart.")

    target = np.array(
        [[0, 0], [width - 1, 0], [width - 1, height - 1], [0, height - 1]],
        dtype="float32",
    )
    matrix = cv2.getPerspectiveTransform(rect, target)  # map corners to a rectangle
    return cv2.warpPerspective(image, matrix, (width, height))
