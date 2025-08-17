# object = A "bundle" of related attributes (variables) and methods (functions)
#          E.g. phone, cup, book
#          You need a "class" to create many objects

# class = (blueprint) used to design the structure and layout of an object

from car import Car

car1 = Car('Ford', 'Mustang', 2020, 'black', False)
car2 = Car('Mazda', '3', '2021', 'red', True)

print(car2.model)
print(car2.year)
print(car2.color)
print(car2.for_sale)

car1.drive()
car1.stop()
car2.drive()
car2.stop()

car1.describe()
car2.describe()