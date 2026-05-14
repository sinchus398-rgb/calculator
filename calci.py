a=int(input("enter the number"))
b=int(input("enter the number"))
result=0
select=("+,-,*,/")
choice=input("enter your choice")
if choice=="+":
    result=a+b
    print("addition=",result)
elif choice=="-":
    result=a-b
    print("subtraction=",result)
elif choice=="*":
    result=a*b
    print("multiplication+",result)
elif choice=="/":
    if b!=0:
       result=a/b
       print("division=",result)
    else:
        print("invalid input")
else:
    print("invalid input")
    
    