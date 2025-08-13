from typing import List, Tuple
import time


def linearSearch(list_of_items: List[int], item_sought: int) -> Tuple[int, int, float]:
    """
    Performs a linear search on a list to find an item.

    Args:
    list_of_items (List[int]): The list to search through.
    item_sought (int): The item to find in the list.

    Returns:
    Tuple[int, int, float]: The index of the item, the number of comparisons, and the elapsed time.
    """
    item_index = -1
    number_comparisons = 0
    start_time = time.time()

    for index, item in enumerate(list_of_items):
        number_comparisons += 1
        if item == item_sought:
            item_index = index
            break

    elapsed_time = time.time() - start_time
    return (item_index, number_comparisons, elapsed_time)


def binarySearch(list_of_items: List[int], item_sought: int) -> Tuple[int, int, float]:
    """
    Performs a binary search on a list to find an item.

    Args:
    list_of_items (List[int]): The list to search through.
    item_sought (int): The item to find in the list.

    Returns:
    Tuple[int, int, float]: The index of the item, the number of comparisons, and the elapsed time.
    """
    item_index = -1
    number_comparisons = 0
    start_time = time.time()


    low = 0
    high = len(list_of_items) - 1

    while low <= high:
        mid = (low + high) // 2
        number_comparisons += 1
        if list_of_items[mid] < item_sought:
            low = mid + 1
        elif list_of_items[mid] > item_sought:
            high = mid - 1
        else:
            item_index = mid
            break

    elapsed_time = time.time() - start_time
    return (item_index, number_comparisons, elapsed_time)

def trinarySearch(list_of_items: List[int], item_sought: int) -> Tuple[int, int, float]:
    """
    Performs a trinary search on a list to find an item.

    Args:
    list_of_items (List[int]): The list to search through.
    item_sought (int): The item to find in the list.

    Returns:
    Tuple[int, int, float]: The index of the item, the number of comparisons, and the elapsed time.
    """
    item_index = -1
    number_comparisons = 0
    start_time = time.time()

    low = 0
    high = len(list_of_items) - 1

    while low <= high:
        third = (high - low) // 3
        mid1 = low + third
        mid2 = high - third
        number_comparisons += 2

        if list_of_items[mid1] == item_sought:
            item_index = mid1
            break
        elif list_of_items[mid2] == item_sought:
            item_index = mid2
            break
        if item_sought < list_of_items[mid1]:
            high = mid1 - 1
        elif item_sought > list_of_items[mid2]:
            low = mid2 + 1
        else:
            low = mid1 + 1
            high = mid2 - 1

    elapsed_time = time.time() - start_time
    return (item_index, number_comparisons, elapsed_time)
    
def testFunction(searchFunction, list_of_items, item_sought):
    """
    Tests a given search function with a specified list and item.

    Args:
    searchFunction (Callable): The search function to test.
    list_of_items (List[int]): The list to search through.
    item_sought (int): The item to find in the list.
    """
    result = searchFunction(list_of_items, item_sought)
    print(f"{searchFunction.__name__} result: {result}")

# Example usage
if __name__ == '__main__':
    list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    item1 = 5

    testFunction(linearSearch, list1, item1)
    testFunction(binarySearch, list1, item1)
    testFunction(trinarySearch, list1, item1)

# Check if the program is being run directly (i.e. not being imported)
if __name__ == '__main__':

    def testFunction(search_function, alist, item):
        res = search_function(alist, item)
        print(f"\n{search_function.__name__} results")
        print(f"    input list size: {len(alist)}")
        print(f"    item sought: {item}")
        print(f"    item index: {res[0]}")
        print(f"    number of comparisons: {res[1]}")
        print(f"    elapsed time: {res[2]:.6f} seconds")

    # test functions with a list containing ~20 items
    list1 = [2, 3, 6, 10, 11, 17, 20, 23, 24, 29, 31, 34, 38, 39, 42, 47, 53, 71]
    item1 = 3
    testFunction(linearSearch, list1, item1)
    testFunction(binarySearch, list1, item1)
    testFunction(trinarySearch, list1, item1)

    # test functions with a list containing ~20 items and non-existent item
    list2 = [2, 3, 6, 10, 11, 17, 20, 23, 24, 29, 31, 34, 38, 39, 42, 47, 53, 71]
    item2 = 100
    testFunction(linearSearch, list2, item2)
    testFunction(binarySearch, list2, item2)
    testFunction(trinarySearch, list2, item2)

    # a list of odd numbers from 1 to 1e9
    list3 = list(range(0, int(5e6), 2))
    item3 = int(4e6)
    testFunction(linearSearch, list3, item3)
    testFunction(binarySearch, list3, item3)
    testFunction(trinarySearch, list3, item3)

    # a list of odd numbers from 1 to 1e8 with non-existent item
    list4 = list(range(1, int(1e7), 1))
    item4 = int(1e7)
    testFunction(linearSearch, list4, item4)
    testFunction(binarySearch, list4, item4)
    testFunction(trinarySearch, list4, item4)
