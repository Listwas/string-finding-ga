# Developing GA String Matcher

| Constant | Default | Purpose |
| --- | --- | --- |
| `POPULATION_SIZE` | 20 | Number of candidates per generation |
| `BEST_CANDIDATES_SLICE` | 5 | Surviving elites and parent pool |
| `MUTATION_RATE` | 0.02 | Chance of mutating each character in a child |

The program seeds a random population, scores it by positional character matches, sorts it, and returns when a candidate matches the target. Otherwise it keeps the elites and adds mutated crossover children. It has no generation limit or input validation. The target must use the configured alphabet, and single-point crossover requires at least two characters.
