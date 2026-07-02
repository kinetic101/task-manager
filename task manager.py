L1=[]

T1=Input("Enter A Task")
l1.append(t1)
b=input("got more task")
if b=="y":
    c=input("enter a task")
    l1.append(c)
t2=input("got more task")
if t2=="y":
    c=input("enter a task")
    l1.append(t2)
    f2=input("got more task")
if f2=="y":
    c=input("enter a task")
    l1.append(f2)
f3=input("got more task")
if f3=="y":
    c=input("enter a task")
    l1.append(f3)    
print(l1) 
r1=int(input("which task is completed"))
if r1==0:
    l1.pop(0)
elif r1==1:
     l1.pop(1)   
elif r1==2:
     l1.pop(2)
elif r1==3:
     l1.pop(3)     
elif r1==4:
     l1.pop(4)
elif r1==5:
     l1.pop(5)
print(l1)   
  
