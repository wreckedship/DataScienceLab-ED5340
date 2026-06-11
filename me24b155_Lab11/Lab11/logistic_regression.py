import csv
import numpy as np
import math

temp = []
hum = []
win = []
cloud = []
pres = []
y = []

with open('weather_forecast_data.csv', mode = 'r') as file:
    reader = list(csv.reader(file))
    for row in reader[1:]:
        temp.append(float(row[0]))
        hum.append(float(row[1]))
        win.append(float(row[2]))
        cloud.append(float(row[3]))
        pres.append(float(row[4]))
        y.append(1 if row[5] == 'rain' else 0)


#Normalising 
x1 = np.array(temp)
x2 = np.array(hum)
x3 = np.array(win)
x4 = np.array(cloud)
x5 = np.array(pres)

x1 = (x1 - np.mean(x1)) / np.std(x1)
x2 = (x2 - np.mean(x2)) / np.std(x2)
x3 = (x3 - np.mean(x3)) / np.std(x3)
x4 = (x4 - np.mean(x4)) / np.std(x4)
x5 = (x5 - np.mean(x5)) / np.std(x5)
x = []
for i in range(len(x1)):
    x.append([1,x1[i],x2[i],x3[i],x4[i],x5[i]])

def func(w0,w1,w2,w3,w4,w5,i):
    return float(w0 + w1*x1[i] + w2*x2[i] + w3*x3[i] + w4*x4[i] + w5*x5[i])

def gradient(w0,w1,w2,w3,w4,w5):
    grad = []

    for j in range(6):
        dfdw0 = 0
        for i in range(2000):
            dfdw0 += ((1/(1+math.e**-(func(w0,w1,w2,w3,w4,w5,i)))) - y[i])*x[i][j]
        dfdw0 = dfdw0/2000
        grad.append(dfdw0)
    return np.array(grad)

def stat_point(w00, w10,w20, w30,w40,w50, lr=0.1, max_iter=1000):
    w0,w1,w2,w3,w4,w5 = w00, w10,w20, w30,w40,w50
    for i in range(max_iter):
        grad = gradient(w0,w1,w2,w3,w4,w5)
        w0 = w0 - lr * grad[0]
        w1 = w1 - lr * grad[1]
        w2 = w2 - lr * grad[2]
        w3 = w3 - lr * grad[3]
        w4 = w4 - lr * grad[4]
        w5 = w5 - lr * grad[5]
    return w0,w1,w2,w3,w4,w5

w0,w1,w2,w3,w4,w5 = stat_point(-3,-1,2,0,2,0)
print(f"Weights : ({w0},{w1},{w2},{w3},{w4},{w5})")

TP = 0
FP = 0
AP = 0
corr = 0
wrong = 0
#Performance Evaluation
for i in range(2000,2500):
    y1 = 1/(1+math.e**-(func(w0,w1,w2,w3,w4,w5,i)))
    if y1 >= 0.5: y1 = 1
    else: y1 = 0

    if y1 == y[i]:
        corr += 1
    else:
        wrong +=1

    if y1 == 1:
        if y1 == y[i]:
            TP += 1
        else:
            FP += 1

    if y[i] == 1:
        AP += 1

accuracy = corr/(corr+wrong)
precision = TP/(TP+FP)
recall = TP/AP

f1score = 2 * (precision * recall) / (precision + recall)

print(accuracy)
print(precision)
print(recall)
print(f1score)