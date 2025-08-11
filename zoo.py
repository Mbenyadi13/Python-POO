
from Animal import Animal
class Zoo:
    def __init__(self,listAnimal):
        self.list_zoo=listAnimal  

    def ajouterAnimal(self,animal):
        self.list_zoo.append(animal)

    def __add__(self,other):
        z= self.list_zoo + other.list_zoo
        return Zoo(z)
    
    def __str__(self):
        y = ""
        for animal in self.list_zoo:
            y += str(animal)
        return y



    
