from random import randint
n1=int(randint(1,100))
count=0
n=-1
while(n!=0):
    count=count+1
    n=int (input("Enter the value : "))
    if(n>n1):
        print("Enter smaller  number")
    elif(n<n1):
        print("Enter the bigger number ")
    else:
        print("correct value! ")
        break
print(f"By {count} attempt you guess the correct number  ")