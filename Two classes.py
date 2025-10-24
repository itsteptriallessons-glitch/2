import time
import random

class Car:
    def __init__(self, model, fuel_capacity):
        self.model = model
        self.fuel_capacity = fuel_capacity
        self.fuel = fuel_capacity

    def drive(self, distance):
        fuel_needed = distance * 0.1  # 0.1 літра на 1 км
        if self.fuel >= fuel_needed:
            self.fuel -= fuel_needed
            print(f"{self.model} проїхав {distance} км. Залишок пального: {self.fuel:.1f} л.")
        else:
            print(f"{self.model} не має достатньо пального для поїздки {distance} км!")

    def refuel(self):
        print(f"Заправка автомобіля {self.model}...")
        time.sleep(1)
        self.fuel = self.fuel_capacity
        print(f"Бак повний ({self.fuel_capacity} л).")


class Driver:
    def __init__(self, name, car):
        self.name = name
        self.car = car

    def take_trip(self):
        print(f"\nВодій {self.name} сідає у {self.car.model}.")
        for _ in range(3):
            distance = random.randint(10, 50)
            self.car.drive(distance)
            if self.car.fuel < 5:
                self.car.refuel()
        print(f"Поїздка завершена! 🚘")


if __name__ == "__main__":
    my_car = Car("Toyota Corolla", 40)
    driver = Driver("Олександр", my_car)
    driver.take_trip()
