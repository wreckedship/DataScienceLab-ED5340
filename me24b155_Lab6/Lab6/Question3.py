#a
class poly:
    def __init__(self,lst1):
        self.lst = lst1

    def __sub__(self,other):
        lst2 = []
        if(len(self.lst) > len(other.lst)):
            for i in range(len(self.lst)):
                if(i< len(other.lst)):
                    lst2.append(self.lst[i] - other.lst[i])
                else:
                    lst2.append(self.lst[i])
        elif(len(self.lst) < len(other.lst)):
            for i in range(len(other.lst)):
                if(i< len(self.lst)):
                    lst2.append(self.lst[i] - other.lst[i])
                else:
                    lst2.append(-other.lst[i])
        else:
            for i in range(len(self.lst)):
                lst2.append(self.lst[i] - other.lst[i])      
        return lst2
        
class deriv(poly):
    def __init__(self, lst1):
        super().__init__(lst1)
        for i in range(len(self.lst)):
            self.lst[i] = (i*self.lst[i])
    def printout(self):
        print(self.lst)
        
    
p1 = poly([2,1,1])
p2 = poly([3,4,6,5,1])

print(p1-p2)
p3 = deriv([2,3,1,3])
p4 = deriv([2,3,1])
p3.printout()
print(p3-p4)
