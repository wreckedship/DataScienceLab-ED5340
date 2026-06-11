#a
def largest2(lst):
    lst = sorted(lst)
    return(lst[len(lst) - 2])

lst1 = [9,4,5,10]
print(largest2(lst1))
print('-----------------------')

#b
def removedup(lst):
    lst = set(lst)
    lst = list(lst)
    print(lst)

lst2 = [1,2,5,4,1,2,3,4]
removedup(lst2)
print('-----------------------')

#c
def mul(*args):
    prod = 1
    for i in args:
        prod *= i
    print(prod)

mul(1,2,4,6,10)
print('-----------------------')

def displaykwarg(**kwargs):
    for k,v in kwargs.items():
        print(k,v)

displaykwarg(k = 'Abc',l='Bca',m = 'Xyz')

