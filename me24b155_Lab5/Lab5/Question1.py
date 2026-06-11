#a
def square(n):
    return (n**2)

#b
def eveodd(p):
    if(p%2==0):
        print(p,"is even")
    else:
        print(p,"is odd")
#c    
def maxi(a,b,c):
    if(a>b and a>c):
        return a
    elif (b>a and b>c):
        return b
    else:
        return c
#d
def sum(lst):
    sum = 0
    for i in lst:
        sum += i
    return(sum)

lst1 = [4,7,6,9,10]

print(square(2))
print('-----------------------')
eveodd(2)
print('-----------------------')
print(maxi(4,5,10))
print('-----------------------')
print(sum(lst1))