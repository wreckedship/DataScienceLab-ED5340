mat1 = [[1,2,3],[3,4,5],[7,8,9]]
mat2 = [[4,5,6],[1,6,5],[2,5,6]]
print("Below are the matrices used")
for row in mat1: print(row)
print(" ")
for row in mat2: print(row)
#Question a
trmat1 = [[mat1[i][j] for i in range(3)] for j in range(3)]
print("Transpose of 1:")
for row in trmat1: print(row)
trmat2 = [[mat2[i][j] for i in range(3)] for j in range(3)]
print("Transpose of 2:")
for row in trmat2: print(row)

#Quetion b
mat3 = [[mat1[i][j]+mat2[i][j] for j in range(3)] for i in range(3)]
print("mat1 + mat2")
for row in mat3: print(row)

#Question c
mat4 = [[mat1[i][j]-mat2[i][j] for j in range(3)] for i in range(3)]
print("mat1 - mat2")
for row in mat4: print(row)

#Question d
diag1 =  [mat1[i][i] for i in range(3)]
print("Diagonal Elements:",diag1)
trace1 = 0
for i in diag1: trace1 += i
print("Trace of 1: ", trace1)

diag2 =  [mat2[i][i] for i in range(3)]
print("Diagonal Elements:",diag2)
trace2 = 0
for i in diag2: trace2 += i
print("Trace of 2: ", trace2)