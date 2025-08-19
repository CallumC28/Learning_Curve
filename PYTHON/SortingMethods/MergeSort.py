def mergeSort(arr):
    """
    Merge Sort function
    Args:
        arr: List[int], The unsorted list
    Returns:
        List[int], The sorted list
    """
    # Base case: If the length of the array is 1 or less, it's already sorted
    if len(arr) <= 1:
        return arr
    
    # Split the array into two halves
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    
    # Recursively sort each half
    left_half = mergeSort(left_half)
    right_half = mergeSort(right_half)
    
    # Merge the sorted halves
    sorted_arr = merge(left_half, right_half)
    return sorted_arr

def merge(left, right):
    """
    Merge function to combine two sorted lists
    Args:
        left: List[int], The left half of the array
        right: List[int], The right half of the array
    Returns:
        List[int], The merged and sorted list
    """
    merged = []
    left_index = right_index = 0
    
    # Compare elements from both lists and append the smaller one to the merged list
    while left_index < len(left) and right_index < len(right):
        if left[left_index] < right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    
    # Append remaining elements from the left list
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1
    
    # Append remaining elements from the right list
    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1
    
    return merged

# Example array to be sorted
array_to_sort = [38, 27, 43, 3, 9, 82, 10]

# Sorting the array using Merge Sort
sorted_array = mergeSort(array_to_sort)

# Printing the sorted array
print("Sorted array:", sorted_array)
