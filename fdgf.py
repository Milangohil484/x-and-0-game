s=[]
front=-1
rear=-1
def push():
    if len(s)>=5 :
        print("the queue is overflow!")
    else:
        element=int(input("enter the  number"))
        s.append(element)

def dequeue():
    if len(s)==0:
        print("the queue is empty!")
    else:
        s.pop(0)

def show():
    if len(s)==0:
        print("the queue is empty!")
    else:
       print(s)
   

def peak():
    if len(s)==0:
        print("the queue is empty! you can't access top element")
    
    else:
         print(s[-1])
    

while True:
    print("enter 1.inqueue 2.dequeue 3.show queue  4. top element 5. exit")
    choice=int (input())
    if choice==1:
      push()
      
    elif choice==2:
      dequeue()
    elif choice==3:
      show()
    elif choice==4:
       peak()
    elif choice==5:
      break
    else:
      print("enter correct input !")


        