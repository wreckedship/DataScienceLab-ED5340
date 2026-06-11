lst1 = input("Enter numbers seperated by space:").split()
tar = input("Input target sum: ")
tar  = int(tar)
for i in range(len(lst1)):
    lst1[i] = int(lst1[i])

lst1.sort()
for i in lst1:
    if i<tar and (tar-i) in lst1[i+1:]:
        print("Pair Found")
        s=1
        break
else:
    print("No pair found")


