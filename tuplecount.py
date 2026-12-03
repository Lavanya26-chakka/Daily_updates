#create a tuple of numbers then count how many times of number is repeating
numbers=(10,20,3,4,44,10,11,66,20,4,10,11)
input1=int(input("enter a number:"))
count=numbers.count(input1)
print(input1," is repeating",count, "times")