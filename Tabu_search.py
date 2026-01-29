import Generate_cities as Gc
import Generate_routes as Gr
import random
import  time

def search_best_candidate(cities, current_route, tabu_list, generate_index, num_candidates=20):
    candidates, changes = [], []
    current_score = Gc.calculate_route(cities, current_route)

    for _ in range(num_candidates):
        if generate_index == 0:
            index = random.randint(1, 3)
        else:
            index = generate_index
        cand, change = [], []
        match index:
            case 1:
                cand, change = Gr.candidate_create_swap(current_route)
            case 2:
                cand, change = Gr.candidate_create_reverse(current_route)
            case 3:
                cand, change = Gr.candidate_create_rotate(current_route)
        candidates.append(cand)
        changes.append(change)

    scored_candidates = [(Gc.calculate_route(cities, cand), index) for index, cand in enumerate(candidates)]
    scored_candidates.sort(key=lambda x: x[0])

    for length, index in scored_candidates:
        change = changes[index]
        candidate_score = length

        if change not in tabu_list or candidate_score < current_score:
            tabu_list.insert(0, change)
            return candidates[index]

    return candidates[scored_candidates[0][1]]


def tabu_search(cities, iterations=1000, tabu_size=10, values_array=None, generate_index=0, start_time=None):
    route = Gc.generate_route(cities)
    best_route = route
    best_score = Gc.calculate_route(cities, route)
    tabu_list = []

    if values_array is not None:
        values_array.append(Gc.calculate_route(cities, route))
    if start_time is not None:
        start_time = time.time()

    for _ in range(iterations):
        current_route = search_best_candidate(cities, route, tabu_list, generate_index)
        current_score = Gc.calculate_route(cities, current_route)

        if current_score < best_score:
            best_score = current_score
            best_route = current_route

        route = current_route
        if values_array is not None:
            values_array.append(Gc.calculate_route(cities, route))
        if len(tabu_list) > tabu_size:
            tabu_list.pop(-1)

    if start_time is not None:
        end_time = time.time()
        print(f"Time: {end_time - start_time:.2f} seconds")
    return best_route

new_city = Gc.generate_cities()
#array_values = []
new_route = tabu_search(new_city)
Gc.draw_route(new_city, new_route)
#Gc.draw_bar(array_values)