#Question a
bankacc = ["Ram", "Sham", "Ramu", "Shamu", "Shamu"]

#Question b
b = input("Enter name to create new account: ")
#Initially sorting the list for add b in the right position
bankacc.sort()
s=0
for i in range(len(bankacc)):
    if(b>bankacc[i]):
        pass
    else:
        bankacc.insert(i,b)
        s=1
        break
if(s==0):
    bankacc.append(b)
print(bankacc)

#Question c
c = input("Enter a name to delete the account: ")
bankacc.remove(c)
print(bankacc)

#Question d
d = input("Give a name to append at beginning: ")
bankacc.insert(0,d)
print(bankacc)

#Question e
for i in bankacc:
    if(bankacc.count(i) > 1):
        bankacc.remove(i)
print("Removing duplicate elements..")
print(bankacc)

#Question f
bankacc.sort()
print("Sorting...")
print(bankacc)
