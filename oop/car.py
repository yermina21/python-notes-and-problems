class Car:
    def __init__(self, brand, model, speed):
        if not brand:
            raise ValueError("empty brands")
        if not model:
            raise ValueError("emty models")
        self.brand = brand
        self.model = model
        self.speed = speed

    def __str__(self):
        return f"{self.model} {self.model} - {self.speed} Km/h"

    @property
    def speed(self):
        return self._speed
    @speed.setter
    def speed(self, speed):
        if speed < 0:
            raise ValueError("Invalid speed")
        self._speed = speed

    def accelerate(self, amount):
        if amount < 0:
            raise ValueError("amount can not be negative")
        self.speed += amount
    def brake(self, amount):
        if amount < 0:
            raise ValueError("amount can not be negative")
        self.speed -= amount

def main():
    try:
        brand = input("Brand: ")
        model = input("Model: ")
        speed = int(input("Speed: "))
        c = Car(brand, model, speed)
        while True:
            try:
                print("\n1. Accelerate")
                print("2. Brake")
                print("3. Show Car")
                print("4. Exit")

                choose = input("choose: ")
                if choose == "1":
                    amount = int(input("Amount: "))
                    c.accelerate(amount)
                    print("Speed increased")
                elif choose == "2":
                    amount = int(input("Amount: "))
                    c.brake(amount)
                    print("Speed decreased")
                elif choose == "3":
                    print(c)
                elif choose == "4":
                    break
                else:
                    print("invalid choice")
            except ValueError as e:
                print(e)
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
