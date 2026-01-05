def sort_dll(head):
    i = head
    while i:
        j = i.next
        while j:
            if i.data > j.data:
                i.data, j.data = j.data, i.data
            j = j.next
        i = i.next
