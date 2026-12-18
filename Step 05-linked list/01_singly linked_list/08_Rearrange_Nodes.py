from sll_base import SLL
obj=SLL()
obj.append(5)
obj.append(6)
obj.append(7)
obj.append(8)
obj.append(9)
obj.append(10)
obj.append(11)
obj.append(12)

obj.traversal()
print()

# Brute force solution
def Rearrange(head):
    if head is None:
        return 
    curr=head
    my_list=[]
    while curr is not None :
        my_list.append(curr.val)
        if curr.next is not None:
            curr=curr.next.next
        else:
            break

    if head.next is None:
        return 
    temp=head.next
    while temp is not None:
        my_list.append(temp.val)
        if temp.next is not None:
            temp=temp.next.next
        else:
            break
    obj2=SLL()
    for i in my_list:
        obj2.append(i)
    return obj2.traversal()
        

Rearrange(obj.head)

# OPTIMAL SOLUTION
def optimal(head):
    if head is None or head.next is None:
        return head
    odd=head
    even=head.next
    even_head=even
    while even is not None and even.next is not None:
        odd.next=odd.next.next
        odd=odd.next
        even.next=even.next.next
        even=even.next
    odd.next=even_head
    return head

print()
curr=optimal(obj.head)
while curr is not None:
    print(curr.val,end=' ')
    curr=curr.next
