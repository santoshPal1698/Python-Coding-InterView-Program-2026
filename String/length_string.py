# sting is count single space

str = "santoshKumarPal"
print(len(str))


# Using While loop

def lenth(str):
    counter = 0
    while str[counter : ]:
        counter += 1
    return counter

str = "hsdhfkjhsdfh"
print(lenth(str))        



# using for loop

def lenn(str):
    counter = 0
    for i in str:
        counter +=1
    return counter
str = "santosh"
print(lenn(str))        


def count(arr):
    sum=0;
    for i in arr:
        sum+=i;
    return sum;

print(count([2,4]));
