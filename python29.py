class Animal:
    def __init__ (self,name):
        self.name=name
        self.is_alive=True

    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is asleep ")

class cat(Animal):
    def speak(self):
        print("MEOW!")
class human(Animal):
    def speak(self):
        print("CATCALL")
class bird(Animal):
    def speak(self):
        print("CHIRP!")
    

cat=cat("Muchy")
human=human("Nribush")
bird=bird("mithu")
print(cat.name)
print(cat.is_alive)
cat.eat()
cat.sleep()
cat.speak()
