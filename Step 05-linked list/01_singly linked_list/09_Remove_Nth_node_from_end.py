from sll_base import SLL
obj=SLL()
obj.append(4)
obj.append(5)
obj.append(7)
obj.append(8)
obj.append(10)
obj.traversal()

def remove_last(head,pos):
    if pos<1:
        print(f'error index {pos}!')
        return head
    elif head is None:
        print('SLL is empty!')
        return head
    count=0
    curr=head
    while curr is not None:
        count+=1
        curr=curr.next
    if count>=pos:
        indx=count-pos
        temp=head
        if indx==0:
            head=temp.next
            return head
        else:
            for _ in range(indx-1):
                temp=temp.next
            temp.next=temp.next.next
            return head
    else:
        print(f'error position index {pos} !')
        return head

def optimal(head,pos):
    slow,fast=head,head
    if pos<1:
        print(f'error index {pos}!')
        return head
    elif head is None:
        print('SLL is empty!')
        return head
    for _ in range(pos):
        fast=fast.next
    if fast==None:
        return head.next
    while fast.next is not None:
        slow=slow.next
        fast=fast.next
    slow.next=slow.next.next
    return head

print()
# curr=remove_last(obj.head,4)
# while curr is not None:
#     print(curr.val,end=' ')
#     curr=curr.next

print()
curr=optimal(obj.head,2)
while curr is not None:
    print(curr.val,end=' ')
    curr=curr.next
