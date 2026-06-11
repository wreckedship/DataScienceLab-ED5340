import random
x = input("Number of elements in the list: ")
x = int(x)

lst1 = [random.randint(1,100) for i in range(x)]
print(lst1)

#Sorting
lst1.sort()

med = 0
if(x%2 == 0):
    med = (lst1[x//2-1] + lst1[(x//2)])/2
else:
    med = lst1[(x//2)]

print("Median = ",med)

lst2 = [i for i in lst1 if i<med]
lst3 = [i for i in lst1 if i>med]
#In the above logic the median element won't be include if x is odd
# and the median is not in the list is x is even
print("Elements before the median:",lst2)
print("Elements after the median:",lst3)