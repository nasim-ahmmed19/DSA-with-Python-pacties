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
        if position <0:
            print(f'Erorr position {position}.Please type correct position.')
            return
        if self.head==None:
            if position==0:
                self.head=new_node
            else:
                print('SLL is empty .Please type correct index.')
        elif position==0:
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

    # DELETE
    def delete(self,val):
        curr=self.head
        if curr==None:
            print('SLL is empty cannot found any deletable Node.')
        
        elif curr.next is not None:
            if curr.val==val:
                self.head=curr.next
            else:
                found=False
                prev=None
                while curr is not None:
                    if curr.val==val:
                        found=True
                        break
                    prev=curr
                    curr=curr.next
                if found:
                    prev.next=curr.next
                else:
                    print(f"Node with value {val} not found.")

        else:
            if curr.val==val:
                self.head=None
            else:
                print(f"Node with value {val} not found.")