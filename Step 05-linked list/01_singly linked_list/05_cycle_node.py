class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

class sll:
    def __init__(self):
        self.head=None
    def append(self,val):
        new_node=Node(val)
        if self.head==None:
            new_node.next=self.head
            self.head=new_node
        else:
            curr=self.head
            while curr.next is not None:
                curr=curr.next
            curr.next=new_node

    def traversal(self):
        if self.head==None:
            print('SLL is empty !')
        else:
            curr=self.head
            while curr is not None:
                print(curr.val,end=' ')
                curr=curr.next

    def cycle(self,pos:int):
        if pos<0:
            return
        
        curr=self.head
        while curr.next is not None:
            curr=curr.next
        
        temp=self.head
        for i in range(0,pos+1):
            temp=temp.next
        curr.next=temp
    def hasCycle(self):
        fast=self.head
        slow=self.head
        while fast is not None and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
            if slow==fast:
                return True
        return False

obj=sll()
obj.append(5)
obj.append(7)
obj.append(8)
obj.append(9)
obj.cycle(-2)
print(obj.hasCycle())

