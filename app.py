class Node:
    def __init__(self,data,next_node=None):
        self.data = data
        self.next = next_node



class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def prepend(self,data) :
        self.head = Node(data,next_node=self.head)


    def append(self,data):
        
        if self.head is None:
            self.head = Node(data)
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = Node(data)    



    def insert(self,index,data):
        if index < 0:
            return None
        
        if index == 0:
            self.prepend(data)
            return
        
        current = self.head
        k = 0
        while current and k < index - 1:
            current = current.next
            k += 1

        if current is None:
            return 

        current.next = Node(data,next_node=current.next)    


    def find(self,data_key):
        current = self.head
        while current and current.data != data_key:
            current = current.next
        return current    

    def delete(self,data_key):
        prev = None
        current = self.head
        while current and current.data != data_key:
            prev = current
            current = current.next

        if current is None:
            return False

        if prev is None:
            self.head = current.next
        else:
            prev.next = current.next


        return True        

            




    def __iter__(self):

        current = self.head
        while current:
            yield current.data
            current = current.next


    def __repr__(self):
        return "->".join(map(str,self)) + "->None"       





list1 = SinglyLinkedList()
list1.append(10)
list1.append(20)
list1.append(30)
list1.prepend(1)
list1.prepend(2)
list1.prepend(3)
# print(list1.head.data) 
  
print("previous case",list1)
list1.insert(2, 25)
print("after insertion",list1)