#The functions were written static, which I decided to move to a functions.py file to ensure this can be imported to improve cleanliness.

import math

def find_nearest_slow(query_point, haystack):
    """
    _Summary_
    
    find_nearest_slow returns the point that is closest to query_point. If there are no indexed
    points, None is returned.
    Args:
        query_point (tuple): the initial point to query.
        haystack (list): the list of points to query against.

    Returns:
        min_point (tuple): A tuple of the nearest neighbor.
    """

    min_dist = None
    min_point = None

    for point in haystack:
        deltax = point[0] - query_point[0]
        deltay = point[1] - query_point[1]
        dist = math.sqrt(deltax * deltax + deltay * deltay)
        if min_dist is None or dist < min_dist:
            min_dist = dist
            min_point = point

    return min_point