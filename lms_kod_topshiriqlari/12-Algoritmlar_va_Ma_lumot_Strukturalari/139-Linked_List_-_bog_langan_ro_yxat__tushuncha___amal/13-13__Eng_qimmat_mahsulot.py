class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

# Kodingizni shu yerga yozing
narxlar = list(map(int, input().split()))
head = None
for x in narxlar[::-1]:
    yangi = Node(x)
    yangi.next = head
    head = yangi
eng_katta = head.value 
node = head
while node != None:
    if node.value > eng_katta:
        eng_katta = node.value 
    node = node.next
print(eng_katta)