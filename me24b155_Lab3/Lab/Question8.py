mat1 = [[1,2,3],[3,4,5],[7,8,9]]
mat2 = [[4,5,6],[1,6,5],[2,5,6]]

print("Matrices Used in the problem")
for row in mat1: print(row)
print("")
for row in mat2: print(row)

# Swap row 0 and row 2 in matrix 1
mat1[0], mat1[2] = mat1[2], mat1[0]

print("After swapping rows:")
for row in mat1: print(row)

# Swap column 0 and column 2 in matrix 2
for row in mat2:
    row[0], row[2] = row[2], row[0]

print("After swapping columns:")
for row in mat2: print(row)