import cv2

def draw_circle(cv_img, center, radius, color, thickness):
    cv2.circle(cv_img, center, radius, color, thickness)
    return cv_img
