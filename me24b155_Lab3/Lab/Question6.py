import random
x = input("Enter list length: ")
x = int(x)
lst1 = [random.randint(10,100) for i in range(x)]

print("Generated list:", lst1)

print("Even Numbers: ", end="")
for i in lst1:
    if(i%2 == 0):
        print(i, end=" ")

print("")

print("Odd Numbers: ", end="")
for i in lst1:
    if(i%2 != 0):
        print(i, end=" ")


