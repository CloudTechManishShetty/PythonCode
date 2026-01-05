def delete_at_pos(head, pos):
    temp = head
    for i in range(pos - 1):
        temp = temp.next
    temp.prev.next = temp.next
    if temp.next:
        temp.next.prev = temp.prev
