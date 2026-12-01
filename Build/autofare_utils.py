
import math

def calculate_fare(distance_km, waiting_minutes=0):
    if distance_km < 0 or waiting_minutes < 0:
        raise ValueError("Distance and waiting time cannot be negative")

    if distance_km <= 1.5:
        fare = 25
    else:
        fare = 25 + (distance_km - 1.5) * 13

    fare += waiting_minutes

    return math.ceil(fare)


def night_fare(distance_km, start_hour):
    fare = calculate_fare(distance_km)

    if start_hour < 5 or start_hour >= 22:
        fare = math.ceil(fare * 1.25)

    return fare
