class Employee:
    def __init__(self, name , position):
        self.name=name
        self.position=position

    def get_info(self):
        return f"{self.name}={self.position}"
    

    @staticmethod 
    def is_valid_position(position):
        valid_positions=["CEO","CFO","CTO","CMO"]
        return position in valid_positions

employee1=Employee("Eugene", "CEO")
employee1=Employee("Enegue", "CFO")
employee3=Employee("Eneeug", "CTO")
employee4=Employee("Gnueee", "CMO")
print(Employee.is_valid_position("cfo"))
print(employee1.get_info())