def insertionSort(arr):
    for i in range(1, len(arr)): #Sequentailly selects each element of the array starting at index 1 which is the second element in the array (in this case 11)
        key = arr[i] #Selected Element = key
        j = i - 1
        while j >= 0 and arr[j] > key: #Compares the key with elements in the sorted section of the array (so all the elements before the key in the array)
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        # Print the current state of the array after each iteration
        print("Step", i, ":", arr)

# Example array to be sorted
array_to_sort = [12, 11, 13, 5, 6]

# Sorting the array using Insertion Sort
insertionSort(array_to_sort)

# Printing the sorted array
print("Sorted array:", array_to_sort)
