set1 = {1,2,3,4,5,6,7,8,9}
set2 = {3,5}
set3 = {0,10,11,20}
set4 = {10,11,12,13}
set5 = {1,5,8}

#Question a
if(set1&set2 == set2):
    print("This set is a subset of Set 1")
else:
    print("This set is not a subset of Set 1")
print("---------------------------------------------------")


#Question b
if(set1&set3):
    print("The given sets are not disjoint")
else:
    print("The sets are disjoint")
print("---------------------------------------------------")

#Question c
set4.clear()
print(set4)
print("---------------------------------------------------")

#Question d
print(set1&set2&set5)
print("---------------------------------------------------")

#Question e
set6 = input('Enter string to remove duplicate words from: ').split()
set6 = set(set6)
print(set6)