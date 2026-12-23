def quick_sort_tuples(arr, low, high):
  if low < high:
    pivot = arr[low][0]
    i = low + 1
    for j in range(low + 1, high + 1):
      if arr[j][0] < pivot:
        arr[i], arr[j] = arr[j], arr[i]
        i += 1
    arr[low], arr[i - 1] = arr[i - 1], arr[low]
    p = i - 1
    quick_sort_tuples(arr, low, p - 1)
    quick_sort_tuples(arr, p + 1, high)


items = [(4, "A"), (4, "B"), (2, "C")]
quick_sort_tuples(items, 0, len(items) - 1)
print("Result:", items)  # [(2, 'C'), (4, 'B'), (4, 'A')] -> (4,'B') moved before (4,'A')