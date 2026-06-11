#a
dict1 = {1:'a',2:'b',5:'c',4:'d',10:'e'}

#b
print(dict1[10])
print("---------------------------------------------------")

#c
dict1[11] = 'g'
print(dict1)
print("---------------------------------------------------")

#d
dict1[10] = 'f'
print(dict1)
print("---------------------------------------------------")

#e
dict1.pop(10)
print(dict1)
print("---------------------------------------------------")

#f
var = input("Input a string to count frequency of characters: ")
dict2 = {}
for i in var:
    if i in dict2.keys():
        dict2[i] += 1
    else:
        dict2[i] = 1

print(dict2)
print("---------------------------------------------------")

#g
dict3 = {}
dict3.update(dict2)
dict3.update(dict1)
print(dict3)
print("---------------------------------------------------")

#h
for k in dict1.keys():
    print(k, end=" ")
print()
for v in dict1.values():
    print(v, end=" ")

print()
print("---------------------------------------------------")

#i
print(dict(sorted(dict1.items())))
print("---------------------------------------------------")

#j
keyvalue = 12
if keyvalue in dict1.keys():
    print("The given key is in the dictionary")
else:
    print("The given key is not in the dictionary")