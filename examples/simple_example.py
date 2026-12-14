"""
This example script shows you how to run the nearest neighbor logic with determined scripts, the comments have a brief description on how to run them.
"""
# Importing the necessary packages to run the code.
import random
from pynn.nearest_neighbor_index import NearestNeighborIndex, find_nearest_neighbor

# Function to get a random point
def rand_point():
    return (random.uniform(-1000, 1000), random.uniform(-1000, 1000))

# Set the index points and query point, you don't need to have these if you already have a list of points and a point to query with and can replace them with your own points.
index_points = [rand_point() for _ in range(10000)]
query_points = [rand_point() for _ in range(1000)]

# Set the object with your index points
uut = NearestNeighborIndex(index_points)

# To change the index points without creating a new object use this method.
uut.update_points(index_points)

# Establish a blank list to append into
results = []

# Iterate through the points and append the results.
for query_point in query_points:
    # Append the results to that list.
    results.append(uut.find_nearest(query_point))

# If you want to run the results without creating an object use this function and pass these parameters
results_func = find_nearest_neighbor(index_points, query_points)

# Print your results
print(results)
print(results_func)