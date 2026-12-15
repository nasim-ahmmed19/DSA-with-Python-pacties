from sll_base import SLL

class Reverse(SLL):
    def reverse(self):
        temp=self.head
        prev=None
        while temp is not None:
            front=temp.next
            temp.next=prev
            prev=temp
            temp=front
        self.head=prev
        
    
obj=Reverse()
obj.append(5)
obj.append(6)
obj.append(7)
obj.append(8)
obj.traversal()
obj.reverse()
print()
obj.traversal()


