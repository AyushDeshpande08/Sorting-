def count_inversions_naive(arr):
  inv = 0
  for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
      if arr[i] > arr[j]:
        inv += 1
  return inv


def bubble_sort_swaps(arr):
  arr = arr[:]
  swaps = 0
  n = len(arr)
  for i in range(n):
    for j in range(n - i - 1):
      if arr[j] > arr[j + 1]:
        arr[j], arr[j + 1] = arr[j + 1], arr[j]
        swaps += 1
  return swaps


nums = [5, 1, 4, 2, 8]
print("Inversions:", count_inversions_naive(nums))  
print("Bubble swaps:", bubble_sort_swaps(nums))  