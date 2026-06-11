#Question a
for i in range(1,501):
    if(i%6!=0):
        continue #Execute and goes to next iteration directly
        #if i not divisible by 6.
    
    if(i%7 == 0):
        print(i, end=" ") #This confirms that i is divisible by both
        #Cause the last condition didn't get fired

print(" ")

for i in range(1,501):
    if(i%6==0 and i%7==0): #This checks both the conditions in one go.
        print(i, end=" ")
    else:
        pass #Else does nothing and ulimately goes to next iteration
        #As there's no code inside the loop after this

