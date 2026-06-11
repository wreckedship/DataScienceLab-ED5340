import json

#a
f = open('employees.json', 'r')
data = json.load(f)

print(data)
print('----------------------------------------------')

#b
for i in data.values():
    for j in i:
        if j['id'] == 101:
            print(j)

f.close()

#c
f = open('employees.json', 'w')
newdict = {'id':104,'name':'Sar','age':20,'department':'Mangement','skills':['None']}
for i in data.values():
    i.append(newdict)
json.dump(data,f, indent=1)
f.seek(0)
f.close()
