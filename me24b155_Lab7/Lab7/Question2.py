import os
import csv

fname = input("Enter your Library Book Management csv file's name: ")

lst = os.listdir('.')

if fname in lst:
    pass
else:
    f = open(fname,'w')
    f.write("Title,Author,Publication Year,ISBN Number")
    f.close()

while True:
    print("Library Book Management")
    print("1. Add a New Book")
    print("2. Display All Books")
    print("3. Exit")
    inp = input("Enter desired option: ")
    inp = int(inp)
    if(inp == 3):
        break
    elif(inp == 2):
        f = open(fname,'r')
        data = csv.reader(f)
        for row in data:
            if(row == []):
                pass
            else:
                print(row)
        print("--------------------------------------------------")
    elif(inp == 1):
        title = input("Input Title: ")
        aut = input("Input Author: ")
        pub = input("Input Publication Year: ")
        isbn = input("Input ISBN Number: ")

        f = open(fname,'a')
        data = csv.writer(f)
        data.writerow([title,aut,pub,isbn])
        print("Data Added successfully")
        print("--------------------------------------------------")
    else:
        print("Invalid Input, Please try again!")
        print("--------------------------------------------------")




