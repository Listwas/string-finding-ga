# GA String Matcher

A terminal program that evolves a population of random strings toward a target phrase. It scores candidates by how many characters match in the same position.

```text
$ python main.py
target: hi
…
elites: ['hi', 'hn', 'hv', 'hn', 'hb']
done
```

This is an excerpt from one run. Populations vary between runs.

## Features

- Prints candidate scores, selected parents, and each new generation.
- Keeps the top five candidates and fills the remaining slots using single-point crossover and mutation.

## Tech stack

Python 3 standard library.

## Run locally

```sh
python main.py
```

Enter at least two characters using lowercase ASCII letters or spaces. See [algorithm settings](docs/DEVELOPMENT.md) for the population and mutation defaults.
