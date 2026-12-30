"""Scan looks. Every function takes a BGR image."""
import cv2


def original(image):
    return image


def grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def black_and_white(image):
    # A separate threshold for each neighbourhood copes with shadows.
    return cv2.adaptiveThreshold(
        grayscale(image), 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 15,
    )


def enhanced(image):
    # Boost contrast on lightness only, so colours stay natural.
    l, a, b = cv2.split(cv2.cvtColor(image, cv2.COLOR_BGR2LAB))
    l = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(l)
    return cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2BGR)


FILTERS = {
    "Black and white": black_and_white,
    "Grayscale": grayscale,
    "Enhanced colour": enhanced,
    "Original colour": original,
}
