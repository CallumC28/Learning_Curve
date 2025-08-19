def bubbleSort(arr):
    n = len(arr) #Determines the length of the array
    for i in range(n-1): #Outer loop which represents each itteration through the entire array
        swapped = False 
        for j in range(n-i-1): #inner for loop itterate over the unsorted part of the array
            if arr[j] > arr[j+1]: #Compares adjacent elements then bubbling the larger all the way to the top of the list
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        # Print the current state of the array after each iteration
        print("Step", i+1, ":", arr)
        
        if not swapped:
            break

# Example array to be sorted
array_to_sort = [64, 34, 25, 12, 22, 11, 90]

# Sorting the array using Bubble Sort
bubbleSort(array_to_sort)

# Printing the sorted array
print("Sorted array:", array_to_sort)

#BigO squared (little 2)
