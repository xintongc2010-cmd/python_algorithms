import numpy as np


def linear_search_2d(grid: list[list[int]], target: int) -> tuple[int, int]:
    """
    Search each row from left to right and return the first matching position.

    Return (-1, -1) if the target is absent.
    """
    for row in range(len(grid)):
        for column in range(len(grid[row])):

            if grid[row][column] == target:
                return (row, column)

    return (-1, -1)


def random_search_2d(grid: list[list[int]], target: int) -> tuple[int, int]:
    """
    Pick random cells up to half the total number of cells, rounded down.

    Draw the row and column independently. Skip positions outside shorter
    rows and allow repeat visits. Return the matching position or (-1, -1)
    if the attempt limit is reached.
    """
    pass


def binary_search_2d(grid: list[list[int]], target: int) -> tuple[int, int]:
    """
    Search a rectangular grid sorted in ascending order when read row by row.

    Treat the grid as one sorted sequence of indices. Return a matching
    (row, column) position or (-1, -1) if the target is absent.
    """

    rows = len(grid)
    columns = len(grid[0])

    low_index = 0
    high_index = rows * columns - 1

    while low_index <= high_index:
        mid = (low_index + high_index) // 2

        row = mid // columns
        col = mid % columns

        if grid[row][col] == target:
            return (row, col)

        elif grid[row][col] < target:
            low_index = mid + 1

        else:
            high_index = mid - 1

    return -1


def main():
    grid = [[4, 9, 2], [6, 1, 8], [5, 7, 3]]
    target = 7

    print("Linear search for", target, "in", grid)
    print("Result:", linear_search_2d(grid, target))

    # print("\nRandom search for", target, "in", grid)
    # print("Result:", random_search_2d(grid, target))
    #
    sorted_grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    target = 6
    print("\nBinary search for", target, "in", sorted_grid)
    print("Result:", binary_search_2d(sorted_grid, target))


if __name__ == "__main__":
    main()
