class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 18
        self.travelled_distance = 36


# phần main
car = Car("LONGDEPTRAI-123", 142)

print("Registration number:", car.registration_number)
print("Maximum speed:", car.max_speed)
print("Current speed:", car.current_speed)
print("Travelled distance:", car.travelled_distance)