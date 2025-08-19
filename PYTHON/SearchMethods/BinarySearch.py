def binarySearch(arr, target):
    """
    Binary Search function
    Args:
        arr: List[int], The sorted list to search through
        target: int, The value to search for
    Returns:
        int, The index of the target value if found, else -1
    """
    # Define the starting and ending indices of the array
    left, right = 0, len(arr) - 1
    
    # Perform binary search iteratively
    while left <= right:
        # Calculate the mid index
        mid = (left + right) // 2
        
        # If the target value is found at the mid index, return it
        if arr[mid] == target:
            return mid
        
        # If the target is greater than the value at mid index, search in the right half
        elif arr[mid] < target:
            left = mid + 1
        
        # If the target is smaller than the value at mid index, search in the left half
        else:
            right = mid - 1
    
    # If the target value is not found in the array, return -1
    return -1

# Example sorted array
sorted_array = [1, 3, 5, 7, 9, 11, 13]

# Target value to search for
target_value = 7

# Perform binary search
index = binarySearch(sorted_array, target_value)

# Print the result
if index != -1:
    print(f"Target value {target_value} found at index {index}.")
else:
    print(f"Target value {target_value} not found in the array.")
