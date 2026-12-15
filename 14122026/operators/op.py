l=12
b=24
print("area of rectangle ",l*b)
print("Perimeter of rectangle ",2*(l+b))

a=int(input("enter the 1st num "))
b=int(input("enter the 2nd num "))
print("Addition ",a+b)
print("Subtraction ",a-b)
print("Multiplication ",a*b)
print("Division ",a/b)
print("Modulus ",a%b)


price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
total = price * quantity
print("Total Bill =", total)


fruits = ["apple", "banana", "mango", "orange"]
fruit = input("Enter fruit name: ")
if fruit in fruits:
    print("Fruit is available")
else:
    print("Fruit is not available")
    
    
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("AND =", a & b)
print("OR =", a | b)
print("XOR =", a ^ b)
print("Left Shift =", a << b)
print("Right Shift =", a >> b)

