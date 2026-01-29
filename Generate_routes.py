import random


def candidate_generate(length):
    return random.sample(range(length), 2)


def candidate_create_swap(route):
    new_swap = candidate_generate(len(route))
    new_route = route.copy()
    ind_0 = route.index(new_swap[0])
    ind_1 = route.index(new_swap[1])
    new_swap = sorted(new_swap)
    new_swap.append("swap")
    new_route[ind_0], new_route[ind_1] = new_route[ind_1], new_route[ind_0]
    return new_route, tuple(new_swap)


def candidate_create_reverse(route):
    new_swap = candidate_generate(len(route))
    new_route = route.copy()
    new_swap = sorted(new_swap)
    new_route[new_swap[0]:new_swap[1]+1] = reversed(new_route[new_swap[0]:new_swap[1]+1])
    new_swap.append("reverse")
    return new_route, tuple(new_swap)


def candidate_create_rotate(route):
    new_swap = sorted(candidate_generate(len(route)))
    new_route = route.copy()
    segment = new_route[new_swap[0]:new_swap[1]+1]
    segment = segment[1:] + segment[:1]
    new_route[new_swap[0]:new_swap[1] + 1] = segment
    new_swap.append("rotate")
    return new_route, tuple(new_route)