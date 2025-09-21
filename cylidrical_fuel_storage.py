import math

def driver_function():
    print("Cylindrical fuel storage tank volume calculator")
    radius = float(input("Enter radius in meters of cylindrical fuel storage tank: "))
    height = float(input("Enter height in meters of cylindrical fuel storage tank: "))
    volume_result = calculate_volume_cylindrical_fuel_storage_tank(radius, height)
    print("Volume of cylindrical fuel storage tank is: ", volume_result)

def calculate_volume_cylindrical_fuel_storage_tank(radius, height):
    return math.pi * math.pow(radius, 2) * height
