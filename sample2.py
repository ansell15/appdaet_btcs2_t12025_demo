dividend = int(input("Dividend"))
divisor = input("Divisor: " )
divisor = int(divisor) #change to int

print(dividend / divisor)

answer= divmod(dividend, divisor)
print(answer)


#Similar to arrays or list, accessing it to array indexing.
print("The quotient is " + str(answer[0])) #convert back to string
print("The remainder is " + str(answer[1]))



print("""
Sample Code using divmod

You may run this application anytime.


"""

)