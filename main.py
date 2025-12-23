#find the sum of natural numbers
n = int(input("Enter your number:"))
sum = 0
i = 1 
while i <= n:
    sum = i+sum
    i = i+1
print("the sum is;",sum)