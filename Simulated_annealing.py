import Generate_cities as Gc
import Generate_routes as Gr
import math
import random
import time


def candidate_check(cities, current_route, temperature, generate_index):
    if generate_index == 0:
        index = random.randint(1, 3)
    else:
        index = generate_index
    new_route, change = [], []
    match index:
        case 1:
            new_route, change = Gr.candidate_create_swap(current_route)
        case 2:
            new_route, change = Gr.candidate_create_reverse(current_route)
        case 3:
            new_route, change = Gr.candidate_create_rotate(current_route)
    route = current_route
    delta = Gc.calculate_route(cities, new_route) - Gc.calculate_route(cities, current_route)
    if delta < 0:
        route = new_route
    else:
        p = math.e ** (-delta / temperature)
        r = random.random()
        if r < p:
            route = new_route
    return route


def simulated_annealing(cities, cooling_rate=0.99, values_array=None, generate_index=0, start_time=None):
    current_route = Gc.generate_route(cities)
    temperature = 1000.0
    if start_time is not None:
        start_time = time.time()
    if values_array is not None:
        values_array.append(Gc.calculate_route(cities, current_route))
    while temperature >= 0.01:
        current_route = candidate_check(cities, current_route, temperature, generate_index)
        temperature *= cooling_rate
        if values_array is not None:
            values_array.append(Gc.calculate_route(cities, current_route))
    if start_time is not None:
        end_time = time.time()
        print(f"Time: {end_time - start_time:.2f} seconds")
    return  current_route


new_city = Gc.generate_cities()
array_values = []
route_def = simulated_annealing(new_city)
Gc.draw_route(new_city, route_def)
#Gc.draw_bar(array_values)