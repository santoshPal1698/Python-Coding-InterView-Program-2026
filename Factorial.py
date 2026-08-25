def factorial(num):
    if(num<=1):
        return 1
    else:
        return(num*factorial(num-1))


res = int(input("Enter an Number:"))
print("Factorial number is:", factorial(res))




# Output is:
# Enter a Number : 5
# 1x2x3x4x5 =120
# Factorial number is: 120


