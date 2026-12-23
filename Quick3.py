def quick_sort_tail_opt(arr, low, high):
  while low < high:
    p = lomuto_partition(arr, low, high)
    # Recurse on smaller half, iterate on larger half
    if p - low < high - p:
      quick_sort_tail_opt(arr, low, p - 1)
      low = p + 1
    else:
      quick_sort_tail_opt(arr, p + 1, high)
      high = p - 1


nums = [38, 27, 43, 3, 9, 82, 10]
quick_sort_tail_opt(nums, 0, len(nums) - 1)
print("Tail-opt sorted:", nums)