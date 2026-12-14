import math
import numpy as np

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

        points = np.array(self.points)
        target= np.array(query_point)
        dist_sq = np.sum((points - target) ** 2, axis=1)
        nearest_index = np.argmin(dist_sq)
        return tuple(points[nearest_index])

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
