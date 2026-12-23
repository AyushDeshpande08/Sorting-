def merge_sort_count(arr):
  merges = [0]

  def merge(left, right):
    merges[0] += 1
    res = []
    i = j = 0
    while i < len(left) and j < len(right):
      if left[i] <= right[j]:
        res.append(left[i])
        i += 1
      else:
        res.append(right[j])
        j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res

  def sort(a):
    if len(a) <= 1:
      return a
    mid = len(a) // 2
    return merge(sort(a[:mid]), sort(a[mid:]))

  return sort(arr), merges[0]


sorted_arr, count = merge_sort_count([12, 11, 13, 5, 6, 7])
print("Sorted:", sorted_arr, "| Merges:", count)  