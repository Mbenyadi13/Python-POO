from Animal import Animal
class Oiseau(Animal):

    def __init__(self,size,weight,altitudeMax):
        super().__init__(size,weight)
        self.altitudeMax= altitudeMax
    

    def seDeplacer(self):
        print("je vole")
    
    def __str__(self):
        return f'cet Oiseau fait {self.size} m.'
    

Merle = Oiseau(size=10,weight=50,altitudeMax=500)
print(Merle.altitudeMax)
