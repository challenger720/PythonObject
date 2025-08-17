class Car:
    def __init__(self, make, model, year, color, for_sale):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f"You are driving {self.make} {self.model}")

    def stop(self):
        print(f"You stop the {self.make} {self.model}")

    def describe(self):
        print(f"{self.year} {self.color} {self.make} {self.model}")