def count_inversions(arr):
  def sort_and_count(a):
    if len(a) <= 1:
      return a, 0
    mid = len(a) // 2
    left, inv_l = sort_and_count(a[:mid])
    right, inv_r = sort_and_count(a[mid:])
    merged = []
    i = j = 0
    inv = inv_l + inv_r
    while i < len(left) and j < len(right):
      if left[i] <= right[j]:
        merged.append(left[i])
        i += 1
      else:
        merged.append(right[j])
        inv += len(left) - i 
        j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, inv

  _, total = sort_and_count(arr)
  return total


print("Total inversions:", count_inversions([2, 4, 1, 3, 5]))  