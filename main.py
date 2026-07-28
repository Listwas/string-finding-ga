from random import choice, randrange

POPULATION_SIZE = int(input("population size: "))
BEST_CANDIDATES_SLICE = 10

allowed_chars = "abcdefghijklmnopqrstuvwxyz "


# outputs -> 'ecl'
def create_candidate(target: str) -> str:
    return "".join([choice(allowed_chars) for _ in range(len(target))])


# outputs -> ['ecl', ..., 'pgf']
def create_population(pop_size: int, target: str) -> list:
    print(list([create_candidate(target) for _ in range(pop_size)]))
    return list([create_candidate(target) for _ in range(pop_size)])


# outputs -> [('wzw', 2), ..., ('wdw', 0)]
def rate_population(pop: list, target: str) -> tuple:
    return list(zip(pop, [fitness(_, target) for _ in pop]))


# counts how many matching characters candidate == target
def fitness(candidate: str, target: str) -> int:
    res = 0
    for can_char, tar_char in zip(candidate, target):
        if can_char == tar_char:
            res += 1
    return res


def sort_population(unsorted_pop: list) -> list:
    unsorted_pop = list(unsorted_pop)[:]
    return sorted(unsorted_pop, key=lambda pair: pair[1], reverse=True)


def select_best_in_population(pop: list, best_slice: int) -> list:
    return pop[:best_slice]


def single_point_crossover(selected_best: list, target: str) -> str:
    random_point = randrange(1, len(target))
    gene0 = selected_best[randrange(0, len(selected_best))][0][:random_point]
    gene1 = selected_best[randrange(0, len(selected_best))][0][random_point:]
    return gene0 + gene1


def population_eval(target: str) -> list:
    best_candidate_so_far = None
    population = create_population(POPULATION_SIZE, target)

    while best_candidate_so_far != len(target):
        rated_population = rate_population(population, target)
        sorted_population = sort_population(rated_population)
        selected_best = select_best_in_population(sorted_population, BEST_CANDIDATES_SLICE)
        best_candidate_so_far = selected_best[0][1]

        new_generation = []
        for i in range(POPULATION_SIZE):
            new_generation.append(single_point_crossover(selected_best, target))

        population = new_generation
    return selected_best[0][0]


if __name__ == "__main__":
    target = input("target: ")
    print(population_eval(target))
