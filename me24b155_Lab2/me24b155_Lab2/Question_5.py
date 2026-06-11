words = ['Learning', 'Python', 'is', 'fun']

statement = " ".join(words)

print(statement, end = '. \n')
print(statement.replace('Python', 'datascience'), end = '. \n')
print(statement.upper(), end = '. \n')

statement2 = " ".join(words[::-1])
print(statement2, end = '. \n')


print(statement[::-1], end = '. \n')


