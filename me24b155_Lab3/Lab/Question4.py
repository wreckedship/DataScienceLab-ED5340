lst1 = [3,6,4,9]
lst2 = [1,7,2,7]
print("Below are two lists that are taken for the problem")
print(lst1,lst2)
#Question a - Element Wise addition
lst3= [(lst1[i] + lst2[i]) for i in range(len(lst2))]
print("Element Wise added list")
print(lst3)
#Length of lists should be same for both 1 and 2 

#Question b - Element Wise multiplication
lst4 = [(lst1[i] * lst2[i]) for i in range(len(lst2))]
print("Element wise multiplication")
print(lst4)

#Question c - Unique Characters
a = input("Enter string to get a list of unqiue characters of the string: ")
lst5 = [a[i] for i in range(len(a)) if a[i] not in a[:i]]

print(lst5)