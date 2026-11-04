class Animal:
    def __init__(self,name):
        self.name=name
    def eat(self):
        print(f"{self.name} can eat")
    def sleep(self):
        print(f"{self.name} can sleep")
    

        
class Prey(Animal):
    def flee(self):
        print(f"{self.name} is fleeing")

class Predator(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")


class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass
rabbit=Rabbit("bugs")
hawk=Hawk("Thunder")
fish=Fish("Nemo")
fish.hunt()
fish.eat()
fish.sleep()
fish.flee()
print(Fish.mro())