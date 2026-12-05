class searching_algorithms:
    """
    Parent class for searching algorithms.

    Stores the list, the target number, and the result shared by subclasses.

    Attributes:
        list_to_search (list[int]): The list of integers to search through.
        target_number (int): The integer to find.
        target_index (int): The index of a match, or -1 before a search or
            after a search that found no match.
    """

    def __init__(self, list_to_search: list[int], target_number: int) -> None:
        """
        Initialise the search list, target number, and result index.

        Args:
            list_to_search (list[int]): The list of integers to search.
            target_number (int): The integer to search for.
        """
        self.list_to_search = list_to_search
        self.target_number = target_number
        self.target_index = -1

    def searching(self) -> int | None:
        """
        Define the search method used by subclasses.

        Subclasses store the result in target_index. Recursive subclasses
        also return that index.
        """
        pass


class linear_search(searching_algorithms):
    """
    Search a list of integers using iterative linear search.
    """

    def __init__(self, list_to_search: list[int], target_number: int) -> None:
        """
        Initialise a linear search.

        Args:
            list_to_search (list[int]): The integers to search in any order.
            target_number (int): The integer to search for.
        """
        super().__init__(list_to_search, target_number)

    def searching(self) -> None:
        """
        Check each element from the beginning of the list.

        Store the first matching index in target_index, or -1 if the target
        is absent.
        """
        self.target_index = -1
        for index, number in enumerate(self.list_to_search):
            if number == self.target_number:
                self.target_index = index
                return


class recursive_linear_search(searching_algorithms):
    """
    Search a list of integers using recursive linear search.
    """

    def __init__(self, list_to_search: list[int], target_number: int) -> None:
        """
        Initialise a recursive linear search.

        Args:
            list_to_search (list[int]): The integers to search in any order.
            target_number (int): The integer to search for.
        """
        super().__init__(list_to_search, target_number)

    def searching(self, index: int = 0) -> int:
        """
        Check one element per call until a match or the end of the list.

        Store the result in target_index.

        Args:
            index (int): The index to check next. Defaults to 0.

        Returns:
            int: The first matching index from index onwards, or -1 if absent.
        """
        if index >= len(self.list_to_search):
            self.target_index = -1
            return -1

        if self.list_to_search[index] == self.target_number:
            self.target_index = index
            return index

        return self.searching(index + 1)


class binary_search(searching_algorithms):
    """
    Search a sorted list of integers using iterative binary search.
    """

    def __init__(self, list_to_search: list[int], target_number: int) -> None:
        """
        Initialise a binary search.

        Args:
            list_to_search (list[int]): Integers sorted in ascending order.
            target_number (int): The integer to search for.
        """
        super().__init__(list_to_search, target_number)

    def searching(self) -> None:
        """
        Check the midpoint and discard the half that cannot contain the target.

        Repeat until a match is found or the search range is empty. Store a
        matching index in target_index, or -1 if the target is absent.
        """
        self.target_index = -1
        lowerBound = 0
        upperBound = len(self.list_to_search) - 1

        while lowerBound <= upperBound:
            midpoint = (lowerBound + upperBound) // 2

            if self.list_to_search[midpoint] == self.target_number:
                self.target_index = midpoint
                return

            if self.list_to_search[midpoint] > self.target_number:
                upperBound = midpoint - 1
            else:
                lowerBound = midpoint + 1


class recursive_binary_search(searching_algorithms):
    """
    Search a sorted list of integers using recursive binary search.
    """

    def __init__(self, list_to_search: list[int], target_number: int) -> None:
        """
        Initialise a recursive binary search.

        Args:
            list_to_search (list[int]): Integers sorted in ascending order.
            target_number (int): The integer to search for.
        """
        super().__init__(list_to_search, target_number)

    def searching(self, lowerBound: int = 0, upperBound: int | None = None) -> int:
        """
        Check the midpoint and search the relevant half recursively.

        Store the result in target_index when a match is found or the
        search range is empty.

        Args:
            lowerBound (int): First index in the search range. Defaults to 0.
            upperBound (int | None): Last index in the search range. None
                uses the last index of the list.

        Returns:
            int: A matching index, or -1 if the target is absent from the range.
        """
        if upperBound is None:
            upperBound = len(self.list_to_search) - 1
            self.target_index = -1

        if lowerBound > upperBound:
            self.target_index = -1
            return -1

        else:
            midpoint = (lowerBound + upperBound) // 2

            if self.list_to_search[midpoint] == self.target_number:
                self.target_index = midpoint
                return midpoint

            elif self.list_to_search[midpoint] > self.target_number:
                return self.searching(lowerBound, midpoint - 1)

            else:
                return self.searching(midpoint + 1, upperBound)


class jump_search(searching_algorithms):
    """
    Search a sorted list of integers using iterative jump search.
    """

    def __init__(self, list_to_search: list[int], target_number: int, step: int = 1) -> None:
        """
        Initialise a jump search with a chosen step size.

        Args:
            list_to_search (list[int]): Integers sorted in ascending order.
            target_number (int): The integer to search for.
            step (int): Positive number of indices per block. Defaults to 1.

        Raises:
            TypeError: If step is not an integer.
            ValueError: If step is less than 1.
        """
        if not isinstance(step, int):
            raise TypeError("step must be an integer")
        if step < 1:
            raise ValueError("step must be positive")

        self.step = step
        super().__init__(list_to_search, target_number)

    def searching(self) -> None:
        """
        Skip blocks whose final value is smaller than the target.

        Scan the first block that could contain the target. Store the first
        matching index in target_index, or -1 if the target is absent.
        """
        self.target_index = -1
        index = 0

        while index < len(self.list_to_search):
            new_index = min(index + self.step - 1,
                            len(self.list_to_search) - 1)

            if self.list_to_search[new_index] < self.target_number:
                index = new_index + 1
                continue

            for candidate_index in range(index, new_index + 1):
                if self.list_to_search[candidate_index] == self.target_number:
                    self.target_index = candidate_index
                    return

            break


class recursive_jump_search(searching_algorithms):
    """
    Search a sorted list of integers using recursive jump search.
    """

    def __init__(self, list_to_search: list[int], target_number: int, step: int = 1) -> None:
        """
        Initialise a recursive jump search with a chosen step size.

        Args:
            list_to_search (list[int]): Integers sorted in ascending order.
            target_number (int): The integer to search for.
            step (int): Positive number of indices per block. Defaults to 1.

        Raises:
            TypeError: If step is not an integer.
            ValueError: If step is less than 1.
        """
        if not isinstance(step, int):
            raise TypeError("step must be an integer")
        if step < 1:
            raise ValueError("step must be positive")

        self.step = step
        super().__init__(list_to_search, target_number)

    def searching(self, index: int = 0, upperBound: int | None = None) -> int:
        """
        Jump between blocks, then search recursively within the selected block.

        Skip blocks whose final value is smaller than the target. Store the
        result in target_index.

        Args:
            index (int): Start of the next block or next element to check.
                Defaults to 0.
            upperBound (int | None): Defaults to None while jumping. When
                scanning a block, this is its last index.

        Returns:
            int: The first matching index in the search range, or -1 if absent.
        """
        if index == 0 and upperBound is None:
            self.target_index = -1

        if index >= len(self.list_to_search):
            self.target_index = -1
            return -1

        if upperBound is None:
            new_index = min(index + self.step - 1,
                            len(self.list_to_search) - 1)

            if self.list_to_search[new_index] < self.target_number:
                return self.searching(new_index + 1)

            return self.searching(index, new_index)

        if index > upperBound:
            self.target_index = -1
            return -1

        if self.list_to_search[index] == self.target_number:
            self.target_index = index
            return index

        return self.searching(index + 1, upperBound)


def main():
    cases = [
        ("empty list", [], 2, [-1]),
        ("one item, present", [2], 2, [0]),
        ("one item, absent", [2], 5, [-1]),
        ("first item", [1, 3, 5, 7, 9], 1, [0]),
        ("last item / shorter final block", [1, 3, 5, 7, 9], 9, [4]),
        ("duplicates", [1, 3, 3, 3, 9], 3, [1, 2, 3]),
        ("absent, below list", [1, 3, 5, 7, 9], 0, [-1]),
        ("absent, between items", [1, 3, 5, 7, 9], 4, [-1]),
        ("absent, above list", [1, 3, 5, 7, 9], 10, [-1]),
    ]

    for search_class in [recursive_linear_search, recursive_binary_search,
                         recursive_jump_search, jump_search]:
        steps = [1, 3, 20] if search_class in [
            jump_search, recursive_jump_search] else [None]
        for step in steps:
            for description, numbers, target, expected_indices in cases:
                if step is None:
                    search = search_class(numbers, target)
                else:
                    search = search_class(numbers, target, step=step)

                returned_index = search.searching()
                result = search.target_index
                assert result in expected_indices, (description, result)
                if search_class is not jump_search:
                    assert returned_index == result

    for search_class in [jump_search, recursive_jump_search]:
        search = search_class([1, 3, 5], 3, step=2)
        search.searching()
        assert search.target_index == 1
        search.target_number = 4
        search.searching()
        assert search.target_index == -1

        for invalid_step in [0, -1]:
            try:
                search_class([1, 3, 5], 3, step=invalid_step)
            except ValueError:
                pass
            else:
                raise AssertionError(
                    "A zero or negative step must be rejected")

        try:
            search_class([1, 3, 5], 3, step=1.5)
        except TypeError:
            pass
        else:
            raise AssertionError("A non-integer step must be rejected")


if __name__ == "__main__":
    main()
