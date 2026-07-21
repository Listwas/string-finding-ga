from random import choice, randrange

POPULATION_SIZE = 1000000
BEST_CANDIDATES_SLICE = 10

allowed_chars = [
    "a", "b", "c", "d",
    "e", "f", "g", "h",
    "i", "j", "k", "l",
    "m", "n", "o", "p",
    "q", "r", "s", "t",
    "u", "v", "w", "x",
    "y", "z", " ",
]


def random_string(string_len: int) -> str:
    temp = []

    for _ in range(string_len):
        temp.append(choice(allowed_chars))

    return "".join(temp)


def create_candidate(target: str) -> str:
    return random_string(len(target))


def create_population(pop_size: int, target: str) -> list:
    new_pop = []
    for candidate in range(pop_size):
        new_pop.append(create_candidate(target))

    return new_pop


def rate_population(pop: list, target: str) -> tuple:
    scored_pop = []
    for _ in pop:
        scored_pop.append(fitness(_, target))

    rated_pop = []
    for candidate, score in zip(pop, scored_pop):
        rated_pop.append(tuple([candidate, score]))
    
    return rated_pop


def sort_population(unsorted_pop: list) -> list:
    return sorted(unsorted_pop, key=lambda pair: pair[1], reverse=True)


def select_best_in_population(pop: list, best_slice: int) -> list:
    return pop[:best_slice]


def single_point_crossover(selected_best: list, target: str) -> str:
    random_point = randrange(1, len(target))
    gene0 = selected_best[randrange(0, len(selected_best))][0][:random_point]
    gene1 = selected_best[randrange(0, len(selected_best))][0][random_point:]
    return gene0 + gene1


def population_eval(target: str) -> list:
    match = None
    population = create_population(POPULATION_SIZE, target)

    while match != len(target):
        rated_population = rate_population(population, target)
        sorted_population = sort_population(rated_population)
        selected_best = select_best_in_population(sorted_population, BEST_CANDIDATES_SLICE)
        match = selected_best[0][1]

        new_generation = []
        for i in range(POPULATION_SIZE):
            new_generation.append(single_point_crossover(selected_best, target))

        population = new_generation
    return selected_best[0][0]


# counts how many matching characters candidate == target
def fitness(candidate: str, target: str) -> int:
    res = 0
    for can_char, tar_char in zip(candidate, target):
        if can_char == tar_char:
            res += 1
    return res


target = input("target: ")
# target = "pimpompam"
candidate = create_candidate(target)
print(population_eval(target))
