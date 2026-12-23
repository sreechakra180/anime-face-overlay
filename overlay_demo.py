"""Try the overlay without a camera, on drawn faces with known points."""
from pathlib import Path

import cv2
import numpy as np

from overlay import CHARACTER_POINTS, overlay, placement

HERE = Path(__file__).resolve().parent
picture = cv2.imread(str(HERE / "image.png"))[:, :, :3]
_, mask = cv2.threshold(cv2.cvtColor(picture, cv2.COLOR_BGR2GRAY), 240, 255, cv2.THRESH_BINARY_INV)
mask = np.stack([mask / 255.0] * 3, axis=2)


def drawn_face(tilt, scale):
    """A simple drawing, tilted and scaled, with its eye and mouth corners."""
    frame = np.full((360, 420, 3), (225, 215, 205), np.uint8)
    turn = cv2.getRotationMatrix2D((210, 170), tilt, scale)
    at = lambda x, y: tuple(int(v) for v in turn @ np.array([x, y, 1.0]))
    cv2.ellipse(frame, at(210, 180), (int(70 * scale), int(92 * scale)), -tilt, 0, 360, (150, 190, 235), -1)
    points = [at(172, 160), at(248, 160), at(188, 215), at(232, 215)]
    for p in points[:2]:
        cv2.circle(frame, p, 7, (60, 60, 60), -1)
    cv2.line(frame, points[2], points[3], (70, 70, 180), 4)
    return frame, points


rows = []
print("tilt  size   largest distance between face points and character points")
for tilt, scale in ((0, 1.0), (20, 1.0), (-15, 0.75)):
    frame, points = drawn_face(tilt, scale)
    result = overlay(frame, points, picture, mask)
    h, w = picture.shape[:2]
    matrix = placement([(x * w, y * h) for x, y in CHARACTER_POINTS], points)
    placed = [matrix @ np.array([x * w, y * h, 1.0]) for x, y in CHARACTER_POINTS]
    print(f"{tilt:4d}  {scale:.2f}   {max(np.hypot(*(a - b)) for a, b in zip(placed, points)):.1f} pixels")
    rows.append(np.vstack([frame, result]))
cv2.imwrite(str(HERE / "overlay_demo.png"), np.hstack(rows))
