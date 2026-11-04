#object oriented programming
class Car:
    def __init__(self, model, year, color, for_sale):
        self.model=model
        self.year=year
        self.color=color
        self.for_sale=for_sale
    def drive(self):
        print(f"You drive the {self.color} {self.model} ")
car1=Car("Porsche", 1990, "olive", False)
car2=Car("Mercedes",2018,"navy", True)
car3=Car("Honda",1989,"red",True)
print(car3.model)
print(car3.year)
print(car3.color)
print(car3.for_sale)
car3.drive()
