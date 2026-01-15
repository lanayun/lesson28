class vehicle:

    def __init__ (self,speed,mile):
        self.speed = speed
        self.mile = mile
        print()

car1 = vehicle(150,50)
print(F"max speed is {car1.speed}")
print(F"Mile is {car1.mile}")