import random
import math
import matplotlib.pyplot as plt


class City:
    def __init__(self, x, y):
        self.x = x
        self.y = y


def generate_cities(number=None, seed=None):
    if seed:
        random.seed(seed)
    if number is None:
        number = random.randint(20, 40)
    cities_array = []
    for i in range(number):
        while True:
            new_city = City(random.randint(0, 500), random.randint(0, 500))
            if not any(j.x == new_city.x and j.y == new_city.y for j in cities_array):
                cities_array.append(new_city)
                break
    return cities_array


def generate_route(array):
    return list(range(len(array)))


def calculate_distance(city1, city2):
    return math.sqrt((city1.x - city2.x) ** 2 + (city1.y - city2.y) ** 2)


def calculate_route(array, route=None):
    length = 0
    if route is None:
        route = generate_route(array)

    for i in range(len(route) - 1):
        length += calculate_distance(array[route[i]], array[route[i + 1]])
    length += calculate_distance(array[route[-1]], array[route[0]])

    return length


def draw_route(cities, route=None):
    if route is None:
        route = generate_route(cities)

    x = [cities[i].x for i in route] + [cities[route[0]].x]
    y = [cities[i].y for i in route] + [cities[route[0]].y]

    plt.figure(figsize=(6, 6))
    plt.plot(x, y, 'b-', linewidth=1)
    plt.scatter(x, y, c='red', s=40)

    plt.title("Route length: {:.3f} ({:.3f})".format(calculate_route(cities, route), calculate_route(cities)))
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)

    plt.tight_layout()
    plt.show()


def draw_bar(array):
    x_values = range(1, len(array) + 1)

    plt.figure(figsize=(12, 6))
    plt.bar(x_values, array)

    plt.xlabel('Index')
    plt.ylabel('Value')
    plt.title('Values Change')
    plt.grid(True, axis='y')

    step = len(array) // 20
    reduced_ticks = list(range(1, len(array) + 1, step))
    plt.xticks(ticks=reduced_ticks, labels=reduced_ticks, rotation=45)

    plt.tight_layout()
    plt.show()