# Conditional Statement
x = input("enter your x value : ")
y = input("enter your y value : ")

if x.isdigit() and y.isdigit():
    add = int(x) + int(y)
    print("adding two values : ", add)

elif x.isalpha() and y.isalpha():
    concatination = x + y
    print("adding two words : ", concatination)

else:
    result = x + y
    print("result is : ", result)