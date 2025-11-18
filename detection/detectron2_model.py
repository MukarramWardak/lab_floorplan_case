import torch
from detectron2.engine import DefaultPredictor
from detectron2.config import get_cfg
from detectron2 import model_zoo


class Detectron2FreeSpaceDetector:
    def __init__(self, config_file=None, weights_file=None, threshold=0.5):
        """
        Initialize Detectron2 model for instance segmentation.
        
        Args:
            config_file: Path to config file (e.g., "COCO-InstanceSegmentation/mask_rcnn_R_50_FPN_3x.yaml")
            weights_file: Path to weights file or model zoo identifier
            threshold: Confidence threshold for detections
        """
        self.cfg = get_cfg()
        
        # Default to Mask R-CNN if no config provided
        if config_file is None:
            config_file = "COCO-InstanceSegmentation/mask_rcnn_R_50_FPN_3x.yaml"
        
        self.cfg.merge_from_file(model_zoo.get_config_file(config_file))
        self.cfg.MODEL.ROI_HEADS.SCORE_THRESH_TEST = threshold
        
        if weights_file is None:
            self.cfg.MODEL.WEIGHTS = model_zoo.get_checkpoint_url(config_file)
        else:
            self.cfg.MODEL.WEIGHTS = weights_file
        
        # Use GPU if available
        self.cfg.MODEL.DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
        
        self.predictor = DefaultPredictor(self.cfg)
    
    def segment(self, cv_img):
        """
        Run Detectron2 segmentation on image.
        
        Args:
            cv_img: OpenCV image (BGR format)
            
        Returns:
            Detectron2 Instances object with pred_boxes, pred_classes, pred_masks, scores
        """
        outputs = self.predictor(cv_img)
        return outputs["instances"].to("cpu")
