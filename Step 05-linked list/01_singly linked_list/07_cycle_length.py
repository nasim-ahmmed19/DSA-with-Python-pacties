from sll_base import SLL
def cycle_length(head):
    count=0
    slow=head
    fast=head
    while fast is not None and fast.next is not None:
        slow=slow.next
        fast=fast.next.next
        if slow==fast:
            fast=fast.next
            count+=1
            while slow !=fast:
                fast=fast.next
                count+=1
            return count
    return count


obj=SLL()
obj.append(1)
obj.append(2)
obj.append(3)
obj.append(4)
obj.append(5)
obj.append(6)

obj.cycle(1)
print(cycle_length(obj.head))
    