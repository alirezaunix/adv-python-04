class Person():
    
    def __init__(self,color,gender,nation):
        self.color=color
        self.gender=gender
        self.nation=nation
        
    def printInfo(self):
        print(f"Color is {self.color}")
        print(f"Gender is {self.gender}")
        print(f"Nation is {self.nation}")
    


p1=Person("Yellow","Female","Chiness")
p1.printInfo()
