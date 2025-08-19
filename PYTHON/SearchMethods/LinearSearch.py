def linearSearch(arr, target):
    """
    Linear Search function
    Args:
        arr: List[int], The list to search through
        target: int, The value to search for
    Returns:
        int, The index of the target value if found, else -1
    """
    # Iterate through each element of the array
    for i in range(len(arr)):
        # If the current element matches the target, return its index
        if arr[i] == target:
            return i
    # If the target is not found in the array, return -1
    return -1

# Example array
array_to_search = [4, 2, 7, 1, 9, 5]

# Target value to search for
target_value = 7

# Perform linear search
index = linearSearch(array_to_search, target_value)

# Print the result
if index != -1:
    print(f"Target value {target_value} found at index {index}.")
else:
    print(f"Target value {target_value} not found in the array.")
