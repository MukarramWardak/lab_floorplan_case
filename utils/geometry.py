def is_point_in_free_space(point, mask):
    x, y = point
    h, w = mask.shape

    if x < 0 or x >= w or y < 0 or y >= h:
        return False

    return mask[y, x] == 255
