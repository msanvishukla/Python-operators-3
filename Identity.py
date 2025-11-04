#pyhton programe to understand indentity operators
x = 1.11
if (type(x) is int):
    print("True")
else :
    print("False")
y = 2.13
if (type(y) is not float):
    print("False")
else :
    print("True")    
if (x is y ) :
    print("X and Y is having the same identity")
else :
    print("X and Y has a different indentity")       
        