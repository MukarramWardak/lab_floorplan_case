import cv2
import numpy as np
import sys
import os

# Add detectron2 to path if installed locally
if os.path.exists('./detectron2'):
    sys.path.insert(0, os.path.abspath('./detectron2'))

from utils.geometry import is_point_in_free_space
from utils.drawing import draw_circle

from detection.detectron2_model import Detectron2FreeSpaceDetector
from detection.free_space import compute_free_space_mask

from config import CIRCLE_RADIUS_PX, CIRCLE_COLOR, CIRCLE_THICKNESS


def main():
    img_path = "example_floorplan.jpg"
    cv_img = cv2.imread(img_path)

    if cv_img is None:
        raise FileNotFoundError(f"Could not load: {img_path}")

    detector = Detectron2FreeSpaceDetector(threshold=0.5)
    detection_output = detector.segment(cv_img)
    free_space_mask = compute_free_space_mask(cv_img, detection_output, use_detectron2=True)

    target_x = 520
    target_y = 450

    if not is_point_in_free_space((target_x, target_y), free_space_mask):
        print("Not free space — choose another point")
        return

    print("✅ Space available, placing object...")

    cv_img = draw_circle(
        cv_img,
        center=(target_x, target_y),
        radius=CIRCLE_RADIUS_PX,
        color=CIRCLE_COLOR,
        thickness=CIRCLE_THICKNESS,
    )
    out_path = "output_floorplan.png"
    cv2.imwrite(out_path, cv_img)

    print(f"Saved edited image → {out_path}")


if __name__ == "__main__":
    main()
