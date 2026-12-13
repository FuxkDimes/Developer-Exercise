import math
import numpy as np
from scipy.spatial.distance import cdist

class NearestNeighborIndex():
    """_summary_

        A custom object that index a set of provided points to provide fast nearest
        neighbor lookup. For now, it is simply a stub that performs an inefficient traversal of all
        points every time.
    """

    def __init__(self, points: list):
        """
        _summary_
        
        The initial constructor method that runs once the object is created. This function is always run
        once the object is created. Ensure when creating your object that this is being called.

        Args:
            points (list): An array of 2D tuples that will be indexed.
        """
        self.points = points

    def _find_nearest_fast(self, query_point):
        """_summary_

        Internal method that returns the point that is closest to query_point.
        Args:
            query_point (tuple): _description_

        Returns:
           min_point (tuple): Indexed points of the argument query_point. If there are no indexed points, None is returned.
        """


        min_dist = None
        min_point = None

        for point in self.points:
            deltax = point[0] - query_point[0]
            deltay = point[1] - query_point[1]
            dist = math.sqrt(deltax * deltax + deltay * deltay)
            if min_dist is None or dist < min_dist:
                min_dist = dist
                min_point = point

        return min_point

    def find_nearest(self, query_point):
        """_summary_

        Method that runs the 

        Args:
            query_point (tuple): _description_

        Returns:
            _type_: The results of _find_nearest_fast 
        """

        # TODO implement me so this class runs much faster.
        return self._find_nearest_fast(query_point)
