def bubble_sort_passes(arr):
  n = len(arr)
  passes = 0
  for i in range(n):
    swapped = False
    passes += 1
    for j in range(0, n - i - 1):
      if arr[j] > arr[j + 1]:
        arr[j], arr[j + 1] = arr[j + 1], arr[j]
        swapped = True
    if not swapped:
      break
  return arr, passes


print(bubble_sort_passes([1, 2, 3, 4, 5]))  # ([1, 2, 3, 4, 5], 1)
print(bubble_sort_passes([5, 1, 2, 3, 4]))  # ([1, 2, 3, 4, 5], 2)