class Person():
    def __init__(self,fname,lname,idNum):
        self.fname=fname
        self.lname=lname
        self.idNum=idNum
        
    def printInfo(self):
        print(f"Your Name is {self.fname} {self.lname},and Your ID is {self.idNum}")
    
    def printFullname(self):
        print(f"Fullname is {self.fname} {self.lname}")

class Student(Person):
    def __init__(self,fname,lname,idNum,field):
        self.field=field
        super().__init__(fname,lname,idNum)
    
    def printInfo(self):
        print(f"Your Name is {self.fname} {self.lname},and Your ID is {self.idNum}, and Field is {self.field}")
        
class Teacher(Person):
    def __init__(self,fname,lname,idNum,position):
        self.position=position
        super().__init__(fname,lname,idNum)