class node:
    def __init__(self,val):
        self.val=val
        self.next=None
node1=node(10)
node2=node(20)
node3=node(30)
node1.next=node2
node2.next=node3

print('node1 memory address:', node1)
print('node1.next memory address:',node1.next)
print('node2 memory address:',node2)
print(node1.next==node2)

print('node2 :')
print(node2.val)
print(node1.next.val)
print()

print('node3 :')
print(node3.val)
print(node2.next.val)
print(node1.next.next.val)