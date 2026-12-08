from typing import List, Tuple, Set
from utils import get_input_in_folder


def str_to_matrix(input_str: str) -> List[List[str]]:
    return [list(line) for line in input_str.strip().split('\n')]


def pair_permutations(row: List[str]) -> List[Tuple[int, int]]:
    pos = [i for i, val in enumerate(row) if val == '#']
    return [
        (pos[i], pos[j])
        for i in range(len(pos))
        for j in range(i + 1, len(pos))
        if i != j
    ]


def find_grid_squares(matrix: List[List[str]]) -> Set[Tuple[Tuple[int, int], Tuple[int, int], Tuple[int, int], Tuple[int, int]]]:
    squares_found = set()

    for row in range(len(matrix)):
        for pair in pair_permutations(matrix[row]):
            col1, col2 = pair
            dist = abs(col2 - col1)

            corner1 = (row + dist, col1)
            corner2 = (row + dist, col2)

            if (
                corner1[0] < len(matrix) and
                corner2[0] < len(matrix) and
                matrix[corner1[0]][corner1[1]] == '#' and
                matrix[corner2[0]][corner2[1]] == '#'
            ):
                square_coordinates = tuple(sorted([(row, col1), (row, col2), corner1, corner2]))
                squares_found.add(square_coordinates)

    return squares_found


def find_rotated_squares(matrix: List[List[str]]) -> Set[Tuple[Tuple[int, int], Tuple[int, int], Tuple[int, int], Tuple[int, int]]]:
    points = [(r, c) for r in range(len(matrix)) for c in range(len(matrix[0])) if matrix[r][c] == '#']
    squares_found = set()

    point_pairs = [
        (points[i], points[j])
        for i in range(len(points))
        for j in range(i + 1, len(points))
        if i != j
    ]

    # Iterate through point pairs as vectors and check for perpendicular vectors
    for (p1, p2) in point_pairs:
        vector = (p2[0] - p1[0], p2[1] - p1[1])
        # Perpendicular vector
        perp_vector = (-vector[1], vector[0])

        # Calculate the other two corners of the square
        corner3 = (p1[0] + perp_vector[0], p1[1] + perp_vector[1])
        corner4 = (p2[0] + perp_vector[0], p2[1] + perp_vector[1])

        if (
            0 <= corner3[0] < len(matrix) and
            0 <= corner3[1] < len(matrix[0]) and
            0 <= corner4[0] < len(matrix) and
            0 <= corner4[1] < len(matrix[0]) and
            matrix[corner3[0]][corner3[1]] == '#' and
            matrix[corner4[0]][corner4[1]] == '#'
        ):
            square_coordinates = tuple(sorted([p1, p2, corner3, corner4]))
            squares_found.add(square_coordinates)

    return squares_found


if __name__ == "__main__":
    input_data = get_input_in_folder('03')

    matrix = str_to_matrix(input_data)
    
    squares = find_grid_squares(matrix)

    print(len(squares))
    print(squares)

    rotated_squares = find_rotated_squares(matrix)

    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")

    print(len(rotated_squares))
    print(rotated_squares)
