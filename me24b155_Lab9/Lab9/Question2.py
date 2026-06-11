
def func(w1,w2):
    return((w1-8)**2 + (w2-8)**2)


ws = [0,0]
dir = [1,2]

def singlevarfunc(alpha):
    return(func(ws[0]+alpha*dir[0], ws[1]+alpha*dir[1]))

a = 0
b = 100
n = 1000

dw = (b-a)/n

w = []

for i in range(0,n+1):
    w.append(a + i*dw)

range = []
while True:
    if singlevarfunc(w[0]) >= singlevarfunc(w[1]) <= singlevarfunc(w[2]):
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
    if singlevarfunc(w1) < singlevarfunc(wm):
        b = wm
        wm = w1
    elif singlevarfunc(w2) < singlevarfunc(wm):
        a = wm
        wm = w2
    else:
        a = w1
        b = w2

    l = b-a
    if(l < 1e-12):
        alp = b
        break 


print('Optimal Alpha =',alp)
print('Minimum Value of f =',singlevarfunc(alp))

