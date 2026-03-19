class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    def drive(self):
        print(f"Driving {self.make} {self.model} {self.year}")
    def stop(self):
        print(f"Stopping {self.make} {self.model} {self.year}")
    def get_make(self):
        return self.make
    def get_model(self):
        return self.model
    def get_year(self):
        return self.year