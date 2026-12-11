# a bubble sort function that sorts a list of numbers in ascending order
# Refactored bubble_sort function.
def bubble_sort(arr):
    """Sort a list of numbers in ascending order, modifying it in place.

    Args:
        arr: The list of numbers to sort.

    Returns:
        The same list, sorted in ascending order.
    """
    n = len(arr)
    # Traverse through all array elements
    for i in range(n):
        swapped = False
        # Last i elements are already sorted
        for j in range(0, n-i-1):
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def sum_of_squares(numbers):
    """Return the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(x**2 for x in numbers)
