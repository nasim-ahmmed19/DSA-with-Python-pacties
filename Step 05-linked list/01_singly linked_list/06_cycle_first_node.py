from sll_base import SLL
# obj=SLL()
# obj.append(6)
# obj.append(7)
# obj.traversal()

class problem(SLL):
    def cycle(self,pos:int):
        if self.head==None or pos<0:
            return
        lenth=1
        curr=self.head
        while curr.next is not None:
            curr=curr.next
            lenth+=1
        if pos>=lenth:
            print(f"Invalid position {pos}. List length is {lenth}.")
            return
        temp=self.head
        for _ in range(pos):
            temp=temp.next
        curr.next=temp

 # Brute Force Solution  TC=O(N)   SC=O(N)
def has_cycle(head):
    re=set()
    curr=head
    while curr is not None:
        if curr in re:
            return curr
        re.add(curr)
        curr=curr.next
    return None

# OPTIMAL SOLUTION  TC=O(N)   SC=O(1)
def optimal(head):
    slow=head
    fast=head
    while fast is not None and fast.next is not None:
        slow=slow.next
        fast=fast.next.next
        if slow==fast:
            slow=head
            while slow!=fast:
                slow=slow.next
                fast=fast.next
            return slow
    return None

obj=problem()
obj.append(5)
obj.append(6)
obj.append(7)
obj.append(8)
obj.cycle(1)
print(has_cycle(obj.head))
print(optimal(obj.head))


        


