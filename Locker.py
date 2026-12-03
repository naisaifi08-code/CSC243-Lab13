class Locker:
    def __init__(self, name, pin):
        self.name = name
        self.__pin = pin
        self.__closed = True
        self.__wrong = 0
        
    def get_wrong(self):
        return self.__wrong
    
    def is_closed(self):
        if self.__closed:
            return True
        else:
            return False
        
    def __stuck(self):
        if self.__wrong >= 3:
            return True
        else:
            return False
        
    def is_stuck(self):
        return self.__stuck()
    
    def close(self):
        if self.is_stuck() == True:
            print("Locker stuck")
        elif self.is_closed() == True:
            print("Already closed.")
        else:
            self.__closed = True
            print("closed.")
            
    def set_pin(self, pin):
        if self.is_closed() == True:
            print("Cannot change pin.")
        else:
            print("Pin changed.")
            self.__pin = pin
            
    def __str__(self):
        if self.is_stuck() == True:
            return "Locker " + self.name + ": stuck"
        elif self.__closed == True:
            return "Locker " + self.name + ": closed"
        else:
            return "Locker " + self.name + ": open"
        
    def open(self, pin):
        if self.is_stuck() == True:
            print("Locker stuck.")
        elif self.is_closed() == False:
             print("Already open.")
        elif self.__pin != pin:
            self.__wrong += 1
            print("Wrong pin.")
            if self.is_stuck() == True:
                print("Locker stuck.")
        else:
            self.__closed = False
            self.__wrong = 0
            print("Open.")
                
                
box = Locker ("A12", 4410)
print(box)
print(box.is_closed())
print(box.get_wrong())
print(box.is_stuck())
box.close()
box.set_pin(1000)
print(box, "\n")

box.open(1111)
print(box.get_wrong())
box.open(2222)
print(box.get_wrong())
box.open(4410)
print(box)
print(box.get_wrong())
print(box.is_closed())
box.set_pin(5500)
box.open(5500)
box.close()
print(box)
box.open(4410)
box.open(1234)
box.open(9999)
print(box.is_stuck())
print(box)
box.open(5500)
box.close()
box.set_pin(1)

