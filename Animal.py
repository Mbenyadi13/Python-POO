class Animal:
    
    def __init__(self,size):
        self.set_size(size)

    def seDeplacer(self):
        pass

    def set_size(self,size):
        if size<=0:
            raise ValueError('size must be higher than 0')
        else:
            self.__size=size

    def get_size(self):
        return self.__size
        
    def __str__(self):
        return f'cet animal fait {self.size} m.'

