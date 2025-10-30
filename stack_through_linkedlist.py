class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
        self.length=0
    def push (self,data):
        if self.length>=5:
            print("The stack is overflow!")
            return
        else:
            newNode=Node(data)
            newNode.next=self.top
            self.top=newNode
            self.length+=1
            print(f"the push value is {data}")
    def remove(self):
        if self.length==0:
            print("The stack is empty!")
            return
        else:
            p=self.top.data
            self.top=self.top.next
            self.length-=1
            print(f" the removed value is {p}")
    def peak(self):
        if self.length==0:
            print("The stack is empty!")
            return
        else:
            print(f"the peak value is : {self.top.data} ")
    def show_stack(self):
        if self.length==0 :
            print("The stack is empty!")
            return
        else:
            print("print data top -> bottom")
            temp=self.top
            while temp:
                print(temp.data,end=" ")
                temp=temp.next
            print()
stack = Stack()
while  True:
        print("Enter 1- push, 2- pop ,3- peak value ,4 -display, 5 -return")
        choose=int(input())
        if choose==1:
            a=int(input("Enter value to insert : "))
            stack.push(a)
        elif choose==2:
            stack.remove()
        elif choose==3:
            stack.peak()
        elif choose==4:
            stack.show_stack()
        elif choose==5:
            break
        else:
            print("incorrect input!")


    

        




        
    