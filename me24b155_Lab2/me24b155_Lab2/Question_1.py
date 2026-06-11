a = input("Enter your Number: ")
b = 0
for i in range(2, int(a)):
    if(int(a)%i == 0):
        print("Given number is not a prime")
        b = 1
        break

if(int(a) == 1):
    print("1 is a unique number")
elif(b==0):
    print("Given number is prime")