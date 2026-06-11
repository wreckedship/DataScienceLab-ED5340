class Notebook:
    def __init__(self,name):
        self.__name = name
    def updatenote(self,t,c):
        self.title = t
        self.content = c
        f = open(self.__name,'a')
        f.write('\n')
        f.write(self.title)
        f.write('\n')
        f.write(self.content)
        f.write('\n')
        f.close()
    def shownote(self):
        f = open(self.__name,'r')
        data = f.read()
        print(data)

n = input("Enter name of your notebook file: ")
s1 = Notebook(n)

while True:
    print("File Based Note Storage")
    print("1: Add New Note")
    print("2: Display All Notes")
    print("3: Exit")
    inp = input("Enter desired option: ")
    inp = int(inp)
    if(inp == 3):
        break
    elif(inp == 2):
        s1.shownote()
        print("------------------------------------------------")
    elif(inp == 1):
        t = input("Enter the title of your note: ")
        c = input("Enter content to add to this note: ")
        s1.updatenote(t,c)
        print("Your note was added successfully")
        print("------------------------------------------------")
    else:
        print("Invalid Option, Try Again!")
        print("------------------------------------------------")


