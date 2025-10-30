
    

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


        