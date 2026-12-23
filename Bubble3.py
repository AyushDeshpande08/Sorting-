class ListNode:

  def __init__(self, val=0, next=None):
    self.val = val
    self.next = next


def bubble_sort_linked_list(head):
  if not head or not head.next:
    return head
  swapped = True
  while swapped:
    swapped = False
    prev = None
    curr = head
    while curr and curr.next:
      nxt = curr.next
      if curr.val > nxt.val:
        swapped = True
        if prev:
          prev.next = nxt
        else:
          head = nxt
        curr.next = nxt.next
        nxt.next = curr
        prev = nxt
      else:
        prev = curr
        curr = nxt
  return head