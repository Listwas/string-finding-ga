from random import choice, randrange, random
import time

POPULATION_SIZE = 20
BEST_CANDIDATES_SLICE = 5
MUTATION_RATE = 0.02

allowed_chars = "abcdefghijklmnopqrstuvwxyz "


# outputs -> 'ecl'
def create_candidate(target: str) -> str:
    return "".join([choice(allowed_chars) for _ in range(len(target))])


# outputs -> ['ecl', ..., 'pgf']
def create_population(pop_size: int, target: str) -> list:
    return [create_candidate(target) for _ in range(pop_size)]


# counts how many matching characters candidate == target
def fitness(candidate: str, target: str) -> int:
    res = 0
    for can_char, tar_char in zip(candidate, target):
        if can_char == tar_char:
            res += 1
    return res


# outputs -> [('wzw', 2), ..., ('wdw', 0)]
def rate_population(pop: list, target: str) -> list:
    return [(candidate, fitness(candidate, target)) for candidate in pop]


# sorts rated_population list
def sort_population(rated_pop: list) -> list:
    return sorted(rated_pop, key=lambda pair: pair[1], reverse=True)


# selects given number of best candidates
def elitism(pop: list, best_slice: int) -> list:
    return [pair[0] for pair in pop[:best_slice]]


# randomly mutates characters
def mutate(pop: list) -> list:
    mutated = []

    for candidate in pop:
        chars = list(candidate)

        for i in range(len(chars)):
            if random() < MUTATION_RATE:
                chars[i] = choice(allowed_chars)

        mutated.append("".join(chars))

    return mutated


# outputs -> ['child0', ..., 'childN']
def single_point_crossover(sorted_pop: list, target: str) -> list:
    genes = []

    children = POPULATION_SIZE - BEST_CANDIDATES_SLICE
    parent_pool = sorted_pop[:BEST_CANDIDATES_SLICE]

    for _ in range(children):
        random_point = randrange(1, len(target))

        parent0 = choice(parent_pool)[0]
        parent1 = choice(parent_pool)[0]

        gene0 = parent0[:random_point]
        gene1 = parent1[random_point:]

        genes.append(gene0 + gene1)

    return genes


def new_generation(target: str, generation: list):
    print(f"\ncurrent_population: {generation}")

    rated_population = rate_population(generation, target)
    print("rated_population:", rated_population)

    sorted_population = sort_population(rated_population)
    print("sorted_population:", sorted_population)

    best_candidate = sorted_population[0][0]
    best_score = sorted_population[0][1]

    elites = elitism(sorted_population, BEST_CANDIDATES_SLICE)
    print("elites:", elites)

    if best_score == len(target):
        return target

    sp_crossover = single_point_crossover(sorted_population, target)
    print("sp_crossover:", sp_crossover)

    new_gen = elites + mutate(sp_crossover)
    print("new_generation:", new_gen)

    return new_gen


def population_eval(target: str, generation: list):
    while True:
        # time.sleep(1)

        generation = new_generation(target, generation)

        if generation == target:
            return "done"


if __name__ == "__main__":
    target = input("target: ")

    generation = create_population(POPULATION_SIZE, target)

    print(population_eval(target, generation))