class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 18
        self.travelled_distance = 26

    def accelerate(self, change):
        self.current_speed += change

        if self.current_speed > self.max_speed:
            self.current_speed = self.max_speed
        if self.current_speed < 0:
            self.current_speed = 0


# MAIN
car = Car("LONGDEPTRAI-123", 125)

car.accelerate(30)
car.accelerate(70)
car.accelerate(50)

print("Speed after acceleration:", car.current_speed)

car.accelerate(-200)
print("Speed after emergency brake:", car.current_speed)