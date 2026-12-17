import math


def calculate_distance(position1, position2):
    return math.dist(position1, position2)


def calculate_flight_time(distance, speed):
    if speed <= 0:
        raise ValueError("Speed must be positive.")

    return distance / speed


def calculate_search_area(radius):
    if radius <= 0:
        raise ValueError("Radius must be positive.")

    return math.pi * math.pow(radius, 2)


def calculate_velocity(speed, angle):
    radians = math.radians(angle)

    vx = speed * math.cos(radians)
    vy = speed * math.sin(radians)

    return vx, vy


drone_position = [2, 3]
target_position = [8, 7]

speed = 2.5
search_radius = 3
flight_angle = 30

try:
    distance = calculate_distance(
        drone_position, target_position
    )

    flight_time = calculate_flight_time(distance, speed)

    search_area = calculate_search_area(search_radius)

    vx, vy = calculate_velocity(speed, flight_angle)

    angle_radians = math.radians(flight_angle)

    print("Distance:", distance)
    print("Flight time:", flight_time)
    print("Search area:", search_area)
    print("Angle in radians:", angle_radians)
    print("Horizontal velocity:", vx)
    print("Vertical velocity:", vy)

except ValueError as error:
    print("Error:", error)
