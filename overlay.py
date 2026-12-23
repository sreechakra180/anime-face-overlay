"""Place the character on a face, using four points: both outer eye corners and both mouth corners."""
import cv2
import numpy as np

# Where the same four points are in image.png, as fractions of its width and height.
# Change these when you use another picture.
CHARACTER_POINTS = [(0.41, 0.20), (0.567, 0.20), (0.46, 0.30), (0.52, 0.30)]


def placement(source, target):
    """Best shift, turn and size for all four points (the high limit keeps every point in the fit)."""
    return cv2.estimateAffinePartial2D(np.float32(source), np.float32(target), ransacReprojThreshold=1000)[0]


def overlay(frame, face_points, picture, mask):
    """face_points: left eye, right eye, left mouth corner, right mouth corner, in pixels."""
    h, w = picture.shape[:2]
    source = np.float32([(x * w, y * h) for x, y in CHARACTER_POINTS])
    matrix = placement(source, face_points)
    if matrix is None:
        return frame
    size = (frame.shape[1], frame.shape[0])
    picture = cv2.warpAffine(picture, matrix, size, flags=cv2.INTER_CUBIC)
    mask = cv2.warpAffine(mask, matrix, size)
    return (frame * (1 - mask) + picture * mask).astype(np.uint8)
