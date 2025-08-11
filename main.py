from Animal import Animal
from zoo import Zoo
from Oiseau import Oiseau
from serpent import Serpent

pandas=Animal(10)    
elephant=Animal(30)
giraffe=Animal(50)
lion= Animal(size=20)

l=[pandas,elephant,giraffe,lion]

z1=Zoo(l)
print(z1.list_zoo)
z1.ajouterAnimal(pandas)
print(z1.list_zoo)

z2= Zoo(l)
z2.ajouterAnimal(elephant)


z3=z1+z2
print(z3)

ani=Animal(20)
print(str(ani))

