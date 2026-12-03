# Builds a symmetric matrix of rounded Euclidean distances between points.

import math

def distance_matrix(coordinates): 

    matrix = [[0] * len(coordinates) for _ in coordinates]

    for i in range(len(coordinates)):
        for j in range(i + 1, len(coordinates)):
            x_coord_i, y_coord_i = coordinates[i]
            x_coord_j, y_coord_j = coordinates[j]
            matrix[i][j] = matrix[j][i] = math.floor(math.hypot(x_coord_j - x_coord_i, y_coord_j - y_coord_i) + 0.5)

    return matrix