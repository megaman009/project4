import operator

ops = {
    
    "*": operator.mul,
    "/": operator.truediv,
    "+": operator.add,
    "-": operator.sub
    
}

x = float(input("enter x "))
op = input("math op ")
y = float(input("enter y "))

if op in ops:
    result = ops[op](x,y)
    print("result = ", result)
else:
    print("invalid")