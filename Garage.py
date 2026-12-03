class Garage:
    def __init__(self, name, cars):
        self.name = name
        self.__cars = cars
        self.__open = False
        self.__moves = 0
    
    def get_cars(self):
        return self.__cars
    
    def get_moves(self):
        return self.__moves
    
    def is_open(self):
        if self.__open == False:
            return False
        else:
            return True
    
    def open_door(self):
        if self.__open == True:
            print("Already open.")
        else:
            self.__open = True
            print("Door open.")
    
    def close_door(self):
        if self.__open == False:
            print("Already closed.")
        else:
            self.__open = False
            print("Door closed.")
        
    def __str__(self):
        if self.__open == True:
            return "Garage " + str(self.name) + ": " + str(self.__cars) + " cars, open"
        else:
            return "Garage " + str(self.name) + ": " + str(self.__cars) + " cars, closed"
    
    def __door_ok(self):
        if self.__open == True:
            return True
        else:
            return False
    
    def __space_ok(self, n):
        if n > self.__cars:
            return False
        elif self.__cars + n > 6:
            return False
        else:
            return True
    
    def __cars_ok(self, n):
        if n > self.__cars:
            return False
        else:
            return True
        
    def __ready_in(self, n):
        if self.__open == True and self.__space_ok(n) == True:
            return True
        else:
            return False
    
    def can_enter(self, n):
        return self.__ready_in(n)
    
    def enter(self, n):
        if n <= 0:
            print("Invalid number.")
        elif self.__open == False:
            print("Door closed.")
        elif self.__space_ok(n) == False:
            print("Garage full.")
        else:
            self.__cars += n
            self.__moves += 1
            print("In: ", n, "car(s).")
    
    def leave(self, n):
        if n <= 0:
            print("Invalid number.")
        elif self.__open == False:
            print("Door closed.")
        elif self.__cars_ok(n) == False:
            print("Not enough cars.")
        else:
            self.__cars -= n
            self.__moves += 1
            print("Out: ", n, "car(s).")
        
            
g = Garage("G1", 2)
print(g)
print(g.is_open())
print(g.get_cars())
print(g.get_moves())
g.close_door()
g.open_door()
g.open_door()
print(g, "\n")

print(g.can_enter(1))
print(g.can_enter(5))
g.enter(1)
print(g.get_cars())
print(g.get_moves())
g.enter(4)
g.enter(0)
g.leave(10)
g.leave(2)
print(g.get_cars())
g.leave(2)
g.close_door()
g.enter(1)
g.open_door()
g.open_door()
print(g.get_moves())
print(g)



