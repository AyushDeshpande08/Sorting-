def merge_sort_list(head):
  if not head or not head.next:
    return head

  slow, fast = head, head.next
  while fast and fast.next:
    slow = slow.next
    fast = fast.next.next

  mid = slow.next
  slow.next = None

  left = merge_sort_list(head)
  right = merge_sort_list(mid)

  dummy = tail = ListNode()
  while left and right:
    if left.val <= right.val:
      tail.next, left = left, left.next
    else:
      tail.next, right = right, right.next
    tail = tail.next
  tail.next = left or right
  return dummy.next