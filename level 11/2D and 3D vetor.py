import math
class vector_2D:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def show(self):
        print(f"{self.x}i + {self.y}j")
class vector_3D(vector_2D):
    def __init__(self,x,y,z):
        super().__init__(x,y)
        self.z=z
    def showd(self):
        print(f"{self.x}i + {self.y}j + {self.z}k ")
        
obj=vector_3D(3,4,5)
obj.showd()
obj.show()