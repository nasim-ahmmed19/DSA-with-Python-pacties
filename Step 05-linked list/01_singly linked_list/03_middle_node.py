from sll_base import SLL

obj=SLL()
obj.append(5)
obj.append(4)
obj.append(6)
obj.append(8)
obj.append(9)
# obj.traversal()

   
    # BRUTE FORCE SOLUTION    TC=O(N+N/2)  SC=O(1)
def middle(head):
    n=0
    curr=head
    while curr is not None:
        n+=1
        curr=curr.next
    curr=head
    mid=n//2
    for i in range(0,mid):
        curr=curr.next
    return curr

    # OPTIMAL  TC=O(N/2)  SC=O(1)
def optmial_middle(head):
    fast=head
    slow=head
    while fast is not None and fast.next is not None:
        slow=slow.next
        fast=fast.next.next
    return slow



print(middle(obj.head))
print(optmial_middle(obj.head))




