class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Queue:
    def __init__(self):
        self.rare=None
        self.front=None
    def inqueue(self,data):
        newnode=Node(data)
        if self.rare is None:
            self.front=self.rare=newnode
        else:
            self.rare.next=newnode
            self.rare=newnode
    def dequeue(self):
        if self.front is None:
            print("the queue is empty ")
        else:
            self.front=self.front.next
            if self.front.next is None:
                self.rear=None
                return
    def peak(self):
        if self.front is None:
            print("the queue is empty ")
        else:
            print(f"the peak  value is :{self.front.data}")
    def display(self):
        if self.front is None:
            print("the queue is empty ")
        temp=self.front
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()
Q=Queue()
while True:
     print("enter 1.inqueue 2.dequeue 3.show queue  4. top element 5. exit")
     choice=int (input())
     if choice==1:
         a=int(input("enter the number :"))
         Q.inqueue(a)
      
     elif choice==2:
         Q.dequeue()
     elif choice==3:
         Q.display()
      
     elif choice==4:
         Q.peak()
     elif choice==5:
         break
     else:
         print("enter correct input !")

