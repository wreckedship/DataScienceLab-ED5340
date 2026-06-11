name = ("Ram", "Sham", "Shamu")
age = (26,28,27)
salary = (75000,100000,25000)

#Using Comprehension
lst1 = [[name[i],age[i],salary[i]] for i in range(3)]
print(lst1)
print("------------------------------------------------------------------------")

#Without comprehension
lst2 = []
for i in range(3):
    temp = tuple([name[i],age[i],salary[i]])
    lst2.append(temp)

print(lst2)
print("------------------------------------------------------------------------")

#Using zip function
lst3 = list(zip(name, age, salary))
print(lst3)