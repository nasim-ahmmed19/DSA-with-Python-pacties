from sll_base import SLL



class problem(SLL):
    def cycle(self, pos: int):
        if self.head is None or pos < 0:
            return

        # Count total nodes and find the last node
        length = 1
        curr = self.head
        while curr.next is not None:
            curr = curr.next
            length += 1

        # Check if pos is within valid index bounds
        if pos >= length:
            print(f"Invalid position {pos}. List length is {length}.")
            return

        # Move temp to the node at index pos
        temp = self.head
        for _ in range(pos):
            temp = temp.next

        # Connect last node to temp to create a cycle
        curr.next = temp


# 1. Separate function to check cycle
def has_cycle_func(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

obj=problem()
obj.append(5)
obj.append(7)
obj.append(8)
obj.append(9)
obj.cycle(2)
print(has_cycle_func(obj.head))




