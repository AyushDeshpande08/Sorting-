import random


def quick_sort_3way(arr, low, high):
  if low >= high:
    return

  # Pick random pivot to avoid O(n^2) worst-case triggers
  rand_idx = random.randint(low, high)
  arr[low], arr[rand_idx] = arr[rand_idx], arr[low]
  pivot = arr[low]

  lt, i, gt = low, low + 1, high
  while i <= gt:
    if arr[i] < pivot:
      arr[lt], arr[i] = arr[i], arr[lt]
      lt += 1
      i += 1
    elif arr[i] > pivot:
      arr[i], arr[gt] = arr[gt], arr[i]
      gt -= 1
    else:
      i += 1

  quick_sort_3way(arr, low, lt - 1)
  quick_sort_3way(arr, gt + 1, high)


nums = [4, 2, 4, 3, 1, 4, 2]
quick_sort_3way(nums, 0, len(nums) - 1)
print("3-way sorted:", nums)