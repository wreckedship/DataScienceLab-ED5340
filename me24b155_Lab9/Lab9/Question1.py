
def func(w):
    return(w**2 + 54/w)

a = 1
b = 100
n = 100

dw = (b-a)/n

w = []

for i in range(0,n+1):
    w.append(a + i*dw)

range = []
while True:
    if func(w[0]) >= func(w[1]) <= func(w[2]):
        range.append(w[0])
        range.append(w[2])
        break
    else:
        if len(w) > 3:
            w.pop(0)
        else:
            print("No minimum exists")
            break

print(range)


#Interval Halving Method
a = range[0]
b = range[1]
l = b-a

while True:
    wm = (a+b)/2
    w1 = a + l/4
    w2 = b - l/4
    if func(w1) < func(wm):
        b = wm
        wm = w1
    elif func(w2) < func(wm):
        a = wm
        wm = w2
    else:
        a = w1
        b = w2

    l = b-a
    if(l < 1e-12):
        print('a =',a)
        print('b =',b)
        break

