from Animal import Animal

class Serpent(Animal):
   
    def __init__(self,size,weight):
        super().__init__(size,weight)

        
   
    def seDeplacer(self):
        print("je rampe")

    def __str__(self):
        return f'ce Serpent fait {self.size} m.'
    

Cobra=Serpent(2,30)

