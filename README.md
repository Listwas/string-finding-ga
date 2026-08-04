# GA String Matcher

A genetic algorithm that evolves random strings toward a target phrase.

Algorithm uses:
- single point crossover
- elitism
- mutation

## Usage

Enter target phrase when prompted (lowercase letters + spaces only).

```bash
python ga.py
```

## Config

| Param | Default | Meaning |
|---|---|---|
| `POPULATION_SIZE` | 20 | candidates per generation |
| `BEST_CANDIDATES_SLICE` | 5 | elites kept + crossover parent pool |
| `MUTATION_RATE` | 0.02 | per-character mutation chance |

## Flow

random population -> fitness (char matches) -> sort -> keep elites -> crossover fills rest -> mutate -> repeat until exact match