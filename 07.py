from sympy import Eq, linsolve, symbols

with open("07.in", "r") as f:
    lines = [line.split() for line in f if line.strip()]

names = sorted({word for parts in lines for word in parts if word.isupper()})


def parse(pair):
    x, y = pair.split(",")
    return int(x), int(y)


def equations(unknowns, axis):
    for parts in lines:
        name = unknowns[parts[0]]
        if parts[2] == "at":
            yield Eq(name, parse(parts[3])[axis])
        elif parts[2] == "between":
            yield Eq(2 * name, unknowns[parts[3]] + unknowns[parts[5]])
        else:
            yield Eq(name, unknowns[parts[4]] + parse(parts[2])[axis])

solutions = []
for axis in (0, 1):
    unknowns = dict(zip(names, symbols([f"{name}_{axis}" for name in names])))
    (solution,) = linsolve(list(equations(unknowns, axis)), list(unknowns.values()))
    solutions.append(solution)

for target in ["SHOVEL", "X"]:
    index = names.index(target)
    print(f"{solutions[0][index]},{solutions[1][index]}")