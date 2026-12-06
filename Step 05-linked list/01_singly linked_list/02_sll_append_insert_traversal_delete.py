class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

class SLL:
    def __init__(self):
        self.head=None
    
    # APPEND
    def append(self,val):
        new_node=Node(val)
        if self.head==None:
            self.head=new_node
        else:
            curr=self.head
            while curr.next is not None:
                curr=curr.next
            curr.next=new_node

    # TRAVERSAL
    def traversal(self):
        if self.head is None:
            print('Singly Linked List is empty')
        else:
            curr=self.head
            while curr is not None:
                print(curr.val,end=' ')
                curr=curr.next

    # INSERT
    def insert(self,val,position):
        new_node=Node(val)
        if position==0:
            new_node.next=self.head
            self.head=new_node
        else:
            curr=self.head
            prev=None
            count=0
            while curr is not None and count<position:
                prev=curr
                curr=curr.next
                count+=1
            prev.next=new_node
            new_node.next=curr

    def delete(self,val):
        temp=self.head
        if temp==None:
            print(f'Singly Linked list is emptey.Can not delete {val}.')
        elif temp.next is not None:
            if temp.val==val:
                self.head=temp.next
                return
            else:
                found=False
                prev=None
                while temp is not None:
                    if temp.val==val:
                        found=True
                        break
                    prev=temp
                    temp=temp.next
                if found:
                    prev.next=temp.next
                    return
                else:
                    print(f'No NODE have value {val}. So Node not Found.')
        else:
            if temp.val==val:
                temp=None
                self.head=None
                return
            else:
                print(f'No NODE have value {val}. So Node not Found.')



obj=SLL()
# obj.append(5)
# obj.append(7)
# obj.append(8)
# obj.append(9)
# obj.append(10)
# obj.insert(6,1)
# obj.insert(11,6)
# obj.insert(4,0)
# obj.delete(4)
# obj.delete(12)
obj.delete(5)

obj.traversal()



