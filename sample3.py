number = 3
first_number = 5

name = input("What is your name?")
print(name)

decision = True

if decision:
    print("Hello", name, "!")
else:
    print("You don't exist")


#Numeric data types

#Integers can be negative.
integer = 5
print(type(number), number) #outputs <class 'int'> 3


#float
#div mod example

dividend = int(input("Dividend?")) #we typecast the input to int.
divisor = int(input("Divisor?"))


print(dividend / divisor)

answer = divmod(dividend, divisor)

print(answer)

#to get only the dividend or divisor, using array indexing.

print("The quotient is " +str(answer[0]))
print("The remainder is " +str(answer[1]))


float = 3.333
print(type(float), float)  #outputs <class 'float'> 3.333

#Strings

examplestring = "Hello, world!"
#example, only output lo, wor

print(examplestring[-10:-3]) #basically its the opposite.
print(examplestring[3:10])

print(examplestring[:-1]) #since u ENDED at -1, does not include!
print(examplestring[-6:])