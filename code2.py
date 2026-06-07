
class Tree:
    count=0
    def __init__(self,name,height):
        self.__name=name
        self.height=height
        Tree.count+=1
    def getname(self):
        print (f"The name is {self.__name} ")
    def getheight(self):
        print (f"The height is {self.height} ")
    def setname(self,value):
        self.__name=value
    @staticmethod
    def getcount():
        return Tree.count

               
class Mango(Tree):
    def __init__(self,name,height,number):
        #Tree.__init__(self,name,height)
        #or better
        super().__init__(name,height)
        self.number=number
    def getnum(self):
        print(f" The number is {self.number}")

plant=Tree("Mango",12)
plant.getname()
mango=Mango("Malda",122,34)
plant2=Tree("Banana",122)
plant2.getheight()
print(Tree.getcount())
mango.getname()
plant.setname("Rubber")
plant.getname()