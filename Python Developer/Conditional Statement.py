# Conditional Statement
x = input("enter your x value : ")
y = input("enter your y value : ")

if x.isdigit() and y.isdigit():
    add = int(x) + int(y)
    print("="*20)
    print("adding two values : ", add)
    print("="*20)

elif x.isalpha() and y.isalpha():
    concatination = x + y
    print("="*20)
    print("adding two words : ", concatination)
    print("="*20)

else:
    result = x + y
    print("="*20)
    print("result is : ", result)
    print("="*20)
