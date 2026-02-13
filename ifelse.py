a:int = int(input("enter the value:"))
b:int = int(input("enter the value:"))
c:int = int(input("enter the value:"))

if a>=b and a>=c:
    g = a
elif b>=a and b>=c:
    g = b
else:
    g = c
print("greatest number",g)
