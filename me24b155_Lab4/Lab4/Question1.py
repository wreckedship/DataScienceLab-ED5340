tup1 = (1,3,6,5,10)

#Question a
maxt = max(tup1)
mint = min(tup1)

print("Maximum:",maxt)
print("Minimum:",mint)
print("---------------------------------------------------")    

#Question b
tup2 = []

for i in range(1, len(tup1)+1):
    tup2.append(tup1[len(tup1) - i])

tup2 = tuple(tup2)

print(tup2)
print("---------------------------------------------------")

#Question c
tup3 = tup1 + tup2
print(tup3)
print("---------------------------------------------------")

#Question d
tup4 = (4,5,6,7,8)

for i in tup4:
    if(i%2 == 0):
        print(i,end=" ")

print()
print("---------------------------------------------------")

#Question e
a,b,c,d,e = tup1
print(a,b,c,d,e)
print(*tup1)
