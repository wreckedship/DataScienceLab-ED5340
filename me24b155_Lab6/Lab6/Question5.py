#a
#Assuming the file has words with space seperation
f = open('sample.txt','r')
data = f.read()
lst = data.split()
print(len(lst))

#b
dict1 = {}
for i in lst:
    if i in dict1.keys():
        dict1[i] += 1
    else:
        dict1[i] = 1
print(dict1)
max = [0,0]
for k,v in dict1.items():
    if v> max[1]:
        max[0] = k
        max[1] = v

print("The word with Highest frequency is",max[0])