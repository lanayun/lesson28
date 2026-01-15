class parrot:
    specees = "bird"
    def __init__ (self,name,age):
        self.name = name
        self.age = age

blue = parrot("danny",11)
woo = parrot("artur",12)
print("blue is a ",blue.specees)
print("woo is a ",woo.specees)
print("Blue is a ",blue.name," and age is ",blue.age)
print(F"Woo is a {woo.name} and age is {woo.age}")