A = [[1,2,3],[4,5,6],[7,8,9]]
B = [[3,0,9],[4,1,7],[5,3,4]]

#Interchanging Rows
r1 = 0
r2 = 1

lst1 = list(zip(*zip(A[1],A[0],A[2])))
for row in lst1:
    print(row)
print("------------------------------------------------------------------------")

#Interchanging Columns
c1 = 0 
c2 = 2

temp_lst = list(zip(*B))
lst2 = list((zip(temp_lst[2],temp_lst[1],temp_lst[0])))

for row in lst2:
    print(row)