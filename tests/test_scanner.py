import cv2
import numpy as np
import pytest

from scanner.detector import detect_document
from scanner.filters import FILTERS
from scanner.transform import four_point_transform


def photo(corners):
    image = np.full((1200, 900, 3), 60, np.uint8)
    cv2.fillConvexPoly(image, np.array(corners, np.int32), (235, 235, 235))
    return image


@pytest.mark.parametrize("corners", [
    [(150, 150), (750, 150), (750, 1050), (150, 1050)],   # straight
    [(220, 130), (780, 230), (700, 1080), (100, 960)],    # tilted
    [(450, 80), (820, 600), (450, 1120), (80, 600)],      # diamond
])
def test_detects_and_flattens(corners):
    image = photo(corners)
    found = detect_document(image)
    assert found is not None
    for point in corners:
        assert np.linalg.norm(found - point, axis=1).min() < 15
    page = four_point_transform(image, found)
    assert page.mean() > 200  # almost all paper, little background


def test_blank_image_returns_none():
    assert detect_document(np.zeros((500, 500, 3), np.uint8)) is None


def test_bad_corners_raise():
    with pytest.raises(ValueError):
        four_point_transform(photo([(0, 0)] * 4), [(5, 5)] * 4)


@pytest.mark.parametrize("name", FILTERS)
def test_filters_keep_size(name):
    image = photo([(150, 150), (750, 150), (750, 1050), (150, 1050)])
    assert FILTERS[name](image).shape[:2] == image.shape[:2]
