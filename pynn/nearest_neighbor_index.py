import math
import numpy as np

# Function to do the algorithm process of the custom object without constructing an object.
def find_nearest_neighbor(points_list, query_points):
    results = []
    for query_point in query_points:
        points = np.array(points_list)
        target= np.array(query_point)

        # Computes the squared Euclidean distance from every point in points to a single target point.
        dist_sq = np.sum((points - target) ** 2, axis=1)
        nearest_index = np.argmin(dist_sq)

        # Returning the tuple results.
        results.append(tuple(points[nearest_index]))
    return results

# Object to retain the initial logic if the developers want to retain the structure.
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

        # Setting variables as np arrays to make logic faster.
        points = np.array(self.points)
        target= np.array(query_point)

        # Computes the squared Euclidean distance from every point in points to a single target point.
        dist_sq = np.sum((points - target) ** 2, axis=1)
        nearest_index = np.argmin(dist_sq)

        # Returning the tuple results.
        return tuple(points[nearest_index])

    def find_nearest(self, query_point):
        """_summary_

        Method that runs the local _find_nearest_fast method

        Args:
            query_point (tuple): The point to run the nearest method on.

        Returns:
            tuple: The results of _find_nearest_fast 
        """

        return self._find_nearest_fast(query_point)

    def update_points(self, points: list):
        """_summary_

        Method to update the points attribute to not re-construct the object and update the attribute.

        Args:
            points (list): The list of points to update.
        """
        self.points = points