class Person: 
    def __init__(self,name,email):
        self.name = name 
        self.email = email 

    def __str__(self):
        return f"{self.name}, {self.email}"
    
class Author(Person):
    def __init__(self,name,email,bio):
        super().__init__(name,email) 
        self.bio = bio 

class Reader(Person):
    def __init__(self,name,email,number):
        super().__init__(name,email)
        self.number = number

class PrumiumReader(Reader):
    def __init__(self,name, email, number,bonus):
        super().__init__(name,email,number)
        self.bonus = bonus 

        

