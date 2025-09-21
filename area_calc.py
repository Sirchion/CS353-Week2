

def driver_function():
    print("Room wallpaper calculator")
    height = float(input("Height: "))
    length = float(input("Length: "))
    width = float(input("Width: "))

    wall_area = 2 * (height * length + height * width)

    wall_area_remove_window = wall_area - window_function()
    room_area_final = wall_area_remove_window - doors_function()
    print(room_area_final)

def window_function():
    windows = int(input("Number of Windows: "))
    windows_area = 0
    for x in range(windows):
        windows_height = float(input("Height: "))
        windows_length = float(input("Length: "))
        windows_area += (windows_height * windows_length)
    return windows_area

def doors_function():
    doors = int(input("Number of Doors: "))
    doors_area = 0
    for x in range(doors):
        doors_height = float(input("Height: "))
        doors_length = float(input("Length: "))
        doors_area += (doors_height * doors_length)
    return doors_area
