#a basic bubble sort function
#a basic bubble sort function
# Refactored bubble sort function.
def bubble_sort(arr):
    """Sort a list in ascending order in place and return it."""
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
    """Return the sum of the squares of the values in ``numbers``."""
    # Simplified implementation.
    return sum(x * x for x in numbers)