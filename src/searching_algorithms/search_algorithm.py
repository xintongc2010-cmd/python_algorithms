
class searching_algorithms:
    """
    Base class for all searching algorithms.

    Stores the list to be searched, the target number,
    and the index where the target is found.

    Attributes:
        list_to_search (list[int]): The list of integers to search through.
        target_number (int): The integer to find.
        target_index (int): The index of the target number, or -1 if the target was not found.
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

    def searching(self) -> None:
        pass


class linear_search(searching_algorithms):

    """
    Set up a linear search.
    Search through the list sequentially for the target number.

    The algorithm checks each element from the beginning of the list
    until the target is found or the end of the list is reached.

    If found, the target's index is stored in target_index.

    Args:
        list_to_search (list[int]): The list of integers to search.
        target_number (int): The integer to search for.
    """

    def __init__(self, list_to_search: list[int], target_number: int):

        super().__init__(list_to_search, target_number)

    def searching(self):
        found = False
        index = 0

        while index < len(self.list_to_search) and found == False:

            if self.list_to_search[index] == self.target_number:
                self.target_index = index
                found = True

            else:
                index += 1

        if found == False:
            print("Not found")


class recursive_linear_search(searching_algorithms):

    """
    Search for a target value using the recursive linear search algorithm.

    Args:
        list_to_search (list[int]): Integers sorted in ascending order.
        target_number (int): The integer to search for.
    """

    def __init__(self, list_to_search: list[int], target_number: int):
        super().__init__(list_to_search, target_number)

    def searching(self, index: int = 0):

        if index == 0:
            self.target_index = -1

        if index >= len(self.list_to_search):
            return -1

        if self.list_to_search[index] == self.target_number:
            self.target_index = index
            return index

        return self.searching(index+1)


class binary_search(searching_algorithms):
    def __init__(self, list_to_search: list[int], target_number: int):
        """
        Set up a binary search.

        Search a sorted list for the target number using binary search.

        The algorithm repeatedly checks the midpoint of the remaining
        search area and removes half of the search area each time.

        If found, the target's index is stored in target_index.

        Args:
            list_to_search (list[int]): Integers sorted in ascending order.
            target_number (int): The integer to search for.
        """
        super().__init__(list_to_search, target_number)

    def searching(self):
        found = False
        lowerBound = 0
        upperBound = len(self.list_to_search) - 1

        while lowerBound <= upperBound and found == False:

            midpoint = (lowerBound + upperBound) // 2

            if self.list_to_search[midpoint] == self.target_number:
                self.target_index = midpoint
                found = True

            elif self.list_to_search[midpoint] > self.target_number:
                upperBound = midpoint - 1

            else:
                lowerBound = midpoint + 1

        if found == False:
            print("Not found")


class recursive_binary_search(searching_algorithms):
    def __init__(self, list_to_search: list[int], target_number: int):
        """
        Set up a recursive binary search.

        Args:
            list_to_search (list[int]): Integers sorted in ascending order.
            target_number (int): The integer to search for.
        """
        super().__init__(list_to_search, target_number)

    def searching(self, lowerBound: int = 0, upperBound=None):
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
    def __init__(self, list_to_search: list[int], target_number: int, step: int = 1):
        """
        Sets up a jump search with a chosen step size.

        Search for a target value using the jump search algorithm.

        The algorithm moves through a sorted list in fixed-size steps before
        searching the smaller section where the target may be located.

        Args:
            list_to_search (list[int]): Integers sorted in ascending order.
            target_number (int): The integer to search for.
            step (int): Number of indices to jump per block. Defaults to 1.

        """
        self.step = step
        super().__init__(list_to_search, target_number)

    def searching(self):
        found = False
        index = 0
        upperBound = len(self.list_to_search) - 1

        while found == False and index <= upperBound:
            new_index = index + self.step

            if self.list_to_search[new_index] == self.target_number:
                self.target_index = new_index
                found = True
                break

            if self.list_to_search[new_index] < self.target_number:
                index += 1
                continue

            for value in range(index, new_index):

                if self.list_to_search[value] == self.target_number:
                    self.target_index = value
                    found = True

            index += 1

        if found == False:
            print("Not found")


class recursive_jump_search(searching_algorithms):
    def __init__(self, list_to_search: list[int], target_number: int, step: int = 1):
        """
        Sets up a jump search with a chosen step size.

        Search for a target value using the recursive jump search algorithm.

        The algorithm moves through a sorted list in fixed-size steps before
        searching the smaller section where the target may be located.

        Args:
            list_to_search (list[int]): Integers sorted in ascending order.
            target_number (int): The integer to search for.
            step (int): Number of indices to jump per block. Defaults to 1.
        """
        self.step = step
        super().__init__(list_to_search, target_number)

    def searching(self, index: int = 0, upperBound=None):
        upperBound = len(self.list_to_search) - 1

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
            return -1

        if self.list_to_search[index] == self.target_number:
            self.target_index = index
            return index

        return self.searching(index + 1, upperBound)


def main():
    my_linear_search = linear_search(
        list_to_search=[1, 2, 4, 6, 8, 10], target_number=4)
    my_linear_search.searching()
    print(
        f"[Linear Search] The target number is at index: {my_linear_search.target_index}")

    my_binary_search = binary_search(
        list_to_search=[1, 2, 4, 6, 8, 10], target_number=4)
    my_binary_search.searching()
    print(
        f"[Binary Search] The target number is at index: {my_binary_search.target_index}")

    my_jump_search = jump_search(
        list_to_search=[1, 6, 9, 15, 17, 21, 30, 48, 61, 99], target_number=30, step=3)
    my_jump_search.searching()
    print(
        f"[Jump Search] The target number is at index: {my_jump_search.target_index}")

    my_recursive_binary_search = recursive_binary_search(
        list_to_search=[1, 2, 4, 6, 8, 10], target_number=10)
    my_recursive_binary_search.searching()
    print(
        f"[Recursive Binary Search] The target number is at index: {my_recursive_binary_search.target_index}")

    my_recursive_linear_search = recursive_linear_search(
        list_to_search=[1, 2, 4, 6, 8, 10], target_number=4)
    my_recursive_linear_search.searching()
    print(
        f"[Recursive Linear Search] The target number is at index: {my_recursive_linear_search.target_index}")


main()
