class Vehicle:
    def __init__(self, model, rental_rate):
        self.model = model
        self.rental_rate = rental_rate

    def calculate_rental(self, duration):
        raise NotImplementedError("Subclasses must implement this method")


class Car(Vehicle):
    def __init__(self, model, rental_rate):
        super().__init__(model, rental_rate)

    def calculate_rental(self, duration):
        return self.rental_rate * duration


class Bike(Vehicle):
    def __init__(self, model, rental_rate):
        super().__init__(model, rental_rate)

    def calculate_rental(self, duration):
        return self.rental_rate * duration


class Truck(Vehicle):
    def __init__(self, model, rental_rate):
        super().__init__(model, rental_rate)

    def calculate_rental(self, duration):
        return self.rental_rate * duration


vehicles = [
    Car("Thar", 4000),
    Bike("NS 200", 1000),
    Truck("Bus", 10000)
]

rental_duration = 5

for vehicle in vehicles:
    print(f"{vehicle.model} rental for {rental_duration} days: {vehicle.calculate_rental(rental_duration)}")
