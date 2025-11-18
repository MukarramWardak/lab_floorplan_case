import numpy as np
import cv2


def compute_free_space_mask(cv_img, detection_result, use_detectron2=True):
    """
    Create a free-space mask:
    - 255 = free
    - 0   = occupied
    
    Args:
        cv_img: Input image
        detection_result: Either Detectron2 Instances or YOLO result
        use_detectron2: If True, expects Detectron2 format; if False, expects YOLO format
    """
    h, w, _ = cv_img.shape
    mask = np.zeros((h, w), dtype=np.uint8)

    if use_detectron2:
        # Detectron2 format
        if not hasattr(detection_result, 'pred_masks') or len(detection_result) == 0:
            return mask
        
        pred_masks = detection_result.pred_masks.numpy()
        for m in pred_masks:
            mask[m] = 255
    else:
        # YOLO format
        if detection_result.masks is None:
            return mask
        
        for m in detection_result.masks.data:
            m = (m.cpu().numpy() * 255).astype("uint8")
            mask[m == 255] = 255

    return mask
