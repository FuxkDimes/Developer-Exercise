# Importing the necessary packages to run the code.
import random
from pynn.nearest_neighbor_index import NearestNeighborIndex

# Function to get a random point
def rand_point():
    return (random.uniform(-1000, 1000), random.uniform(-1000, 1000))

# Set the index points and query points
index_points = [rand_point() for _ in range(10000)]
query_points = [rand_point() for _ in range(1000)]

# Set the object with your index points
uut = NearestNeighborIndex(index_points)
results = []

# Iterate through the points and append the results.
for query_point in query_points:
    results.append(uut.find_nearest(query_point))

# Print your results
print(results)