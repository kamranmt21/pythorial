class Car():  # Class
    code = '45'  # Class Object Attribute
    def __init__(self, manufacturer: str, model: str, car_class: str, color: str, length: int):  # this is constructor method in python
        self.manufacturer = manufacturer
        self.model = model
        self.car_class = car_class
        self.color = color
        self.length = length
    def start(self):  # method: a function inside a class
        pass
    def run(self):
        pass
    def __str__(self):  # equivalent to "toString" in Java
        return 'manufacturer: ' + self.manufacturer + ' model: ' + self.model + ' car_class: ' + self.car_class + ' color: ' + self.color
    def __len__(self):  # Special (Magic or Dunder) Methods
        return self.length


my_car = Car('peugeot', '405', 'sedan', 'metalic silver', 450)
print(type(my_car))

class Pride111(Car):
    def __init__(self, color: str, manufacture_date: str):
        Car.__init__(self, 'pride', '111', 'hatch back', color, 400)
        self.manufacture_date = manufacture_date
    def start(self):
        Car.start(self)
        print('ghar ghar')
    def run(self):
        Car.run(self)
        print('gher gher gher')


class BMWX5(Car):
    def __init__(self, color: str):
        super().__init__('BMW', 'X5', 'SUV', color, 480)  # استفاده از تابع Super() هم امکان پذیر است
    def start(self):
        Car.start(self)
        print('vroom vroom')
    def run(self):
        Car.run(self)
        print('ghizh')


car_1 = Pride111('white', '96')
car_2 = BMWX5('metalic white')

print(car_1.manufacturer)
print(car_2.model)

car_1.start()
car_1.run()

car_2.start()
car_2.run()

print(car_2)
print(len(car_2))

