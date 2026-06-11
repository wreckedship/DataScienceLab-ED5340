#a
sq = lambda a : a**2

print(sq(4))
print('-----------------------')

#b
lst1 = [2,5,7]
print(list(map(sq, lst1)))
print('-----------------------')

#c
eve = lambda a : a%2 == 0

print(list(filter(eve,lst1)))
print('-----------------------')



