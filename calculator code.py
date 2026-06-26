print("calculator")
print("1.add")
print("2.substract")
print("3.multiple")
print("4.divide")

#enter choice

ch=int(input("enter choice (1-4)"))

if ch==1:
    a=int (input("enter A:"))
    b=int (input("enter B:"))
    c=a+b
    print("sum",c)

elif ch==2:
    a=int(input("enter A:"))
    b=int(input("enter B:"))
    c=a-b
    print("substract",c)

elif ch==3:
    a=int(input("enter A:"))
    b=int(input("enter B:"))
    c=a*b
    print("multiple",c)

elif ch==4:
    a=int(input("enter A:"))
    b=int (input("enter B:"))
    c=a/b
    print("divide",c)
else:
    print("invalid")
