#a
f = open("userdata.txt",'a')
str = input("Enter your name, age and city : ")
f.write('\n')
f.write(str)
f.close()

#b
n = int(input("Enter number of users you want data for : "))
f = open("userdata.txt","r")
data = f.readlines()
for i in data[:n]:
    print(i, end="")
f.close()