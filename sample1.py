"""
Ansell A. Fajardo
Demo Week 2 BTCS2
"""



name = input("Enter your name: ")
age = input("How old are you? ")
color = input("What is your favourite color? ")


# Method 1

print("Hello " + name + "!" )
print("You are " + age + " years old")
print("Your favorite color is " + color )


# Method 2 String Interpolation
print(f"Hello {name}!")
print(f"You are {age} years old")
print(f"Your favourite color is {color}")

print(f"Hello {name} you are {age} years old crazy" )


# Method 3 : Using , in print(), automatically puts a space in between.

print("Hello" ,name, "!")
print("You are" , age , " years old")
print("Your favourite color is" , color )