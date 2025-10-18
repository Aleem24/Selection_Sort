def selection_sort(arr):
    for i in range(len(arr)):
        min_index = i

        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr

numbers = [76, 39, 13, 91, 25]
print("Original array:", numbers)
# selection_sort(numbers)
print("Sorted array", selection_sort(numbers))
