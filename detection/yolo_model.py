from ultralytics import YOLO

class YOLOFreeSpaceDetector:
    def __init__(self, model_name="yolo11x-seg.pt"):
        self.model = YOLO(model_name)

    def segment(self, cv_img):
        """Runs YOLO segmentation."""
        results = self.model(cv_img)
        return results[0]
