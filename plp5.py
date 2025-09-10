#print('Hello World');

class Car:
    def __init__(self,make,model,year):
        self.make = make;
        self.model = model;
        self.year = year;

        def drive():
            print('The vehicle is in drive mode');

class ElectricCar(Car):
    def __init__(self,make,model, year):
        super().__init__(make,model, year)


class Bird:
    def __init__(self,name,age,location):
        self.name = name;
        self.age = age;
        self.location = location;

    def grounded(self):
        print(f'{self.name} cannot fly');


    def flyingAlt(self,height):
        if height == 0:
            self.grounded()
        elif height < 10:
            print(f'{self.name} can barely fly!! ')
        else:
            print(f'{self.name} flies at altitude: {height}');


my_bird = Bird('Kiwi',2,'New Zealand');
my_bird.flyingAlt(9);





