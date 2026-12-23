def lomuto_partition(arr, low, high):
  pivot = arr[high]
  i = low - 1
  for j in range(low, high):
    if arr[j] <= pivot:
      i += 1
      arr[i], arr[j] = arr[j], arr[i]
  arr[i + 1], arr[high] = arr[high], arr[i + 1]
  return i + 1


nums = [38, 27, 43, 3, 9, 82, 10]
pivot_idx = lomuto_partition(nums, 0, len(nums) - 1)
print("After partition:", nums)  # [3, 9, 10, 38, 27, 82, 43]
print("Pivot final index:", pivot_idx)  # 2