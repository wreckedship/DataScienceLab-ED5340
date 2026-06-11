#a
def fact(n):
    if n>1:
        return n*fact(n-1)
    else:
        return 1

print(fact(5))
print('-----------------------')

#b
def fibo(n):
    if n==2:
        return 1
    elif n==1:
        return 0
    else:
        return fibo(n-1)+fibo(n-2)

print(fibo(3))
print('-----------------------')

#c
def digisum(n):
    if(n > 0):
        return((n - n//10*10) + int(digisum(n//10)))
    else:
        return 0

print(digisum(123456789))
print('-----------------------')