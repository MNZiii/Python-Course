import math


def calculate_distance(position1, position2):
    """Calculate distance using math.dist."""
    return math.dist(position1, position2)


def calculate_distance_pythagoras(position1, position2):
    """Calculate distance using Pythagoras formula."""
    x = math.pow(position2[0] - position1[0], 2)
    y = math.pow(position2[1] - position1[1], 2)

    return math.sqrt(x + y)


def calculate_flight_time(distance, speed):
    """Calculate flight time."""
    if speed <= 0:
        raise ValueError("Speed must be positive.")

    return distance / speed


def calculate_minutes(flight_time):
    """Calculate required and completed full minutes."""
    return math.ceil(flight_time), math.floor(flight_time)


def calculate_search_area(radius):
    """Calculate search area."""
    if radius <= 0:
        raise ValueError("Radius must be positive.")

    return math.pi * math.pow(radius, 2)


def calculate_angle(angle):
    """Convert degrees to radians."""
    return math.radians(angle)


def calculate_velocity(speed, angle):
    """Calculate horizontal and vertical speed."""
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
    distance = calculate_distance(drone_position, target_position)
    distance2 = calculate_distance_pythagoras(
        drone_position, target_position
    )

    flight_time = calculate_flight_time(distance, speed)

    required_minutes, completed_minutes = calculate_minutes(
        flight_time
    )

    search_area = calculate_search_area(search_radius)

    angle_radians = calculate_angle(flight_angle)

    vx, vy = calculate_velocity(speed, flight_angle)

    print("===== Drone Navigation System =====")
    print("Distance to target:", round(distance, 2), "km")
    print("Distance using Pythagoras:", round(distance2, 2), "km")
    print("Estimated flight time:", round(flight_time, 2), "minutes")
    print("Required full minutes:", required_minutes)
    print("Completed full minutes:", completed_minutes)
    print("Search area:", round(search_area, 2), "km2")
    print("Flight angle:", round(angle_radians, 2), "radians")
    print("Horizontal speed:", round(vx, 2), "km/min")
    print("Vertical speed:", round(vy, 2), "km/min")

except ValueError as error:
    print("Error:", error)
