import re
from collections import defaultdict

ATOMIC_MASS = {
    "H": 1.008,
    "C": 12.011,
    "N": 14.007,
    "O": 15.999,
    "S": 32.06,
    "P": 30.974,
    "Cl": 35.45,
    "Ca": 40.078,
    "Mg": 24.305,
    "Na": 22.990,
    "K": 39.098,
    "Al": 26.982
}

def parse_formula(formula):
    tokens = re.findall(r'[A-Z][a-z]?|\d+|\(|\)', formula)
    stack = [defaultdict(int)]

    i = 0
    while i < len(tokens):
        token = tokens[i]

        if token == "(":
            stack.append(defaultdict(int))

        elif token == ")":
            group = stack.pop()
            multiplier = 1

            if i + 1 < len(tokens) and tokens[i+1].isdigit():
                multiplier = int(tokens[i+1])
                i += 1

            for elem, count in group.items():
                stack[-1][elem] += count * multiplier

        elif re.match(r'[A-Z][a-z]?', token):
            elem = token
            count = 1

            if i + 1 < len(tokens) and tokens[i+1].isdigit():
                count = int(tokens[i+1])
                i += 1

            stack[-1][elem] += count

        i += 1

    return stack[0]

def molar_mass(formula):
    composition = parse_formula(formula)
    total = 0.0

    for elem, count in composition.items():
        if elem not in ATOMIC_MASS:
            raise ValueError(f"Unknown element: {elem}")
        total += ATOMIC_MASS[elem] * count

    return total

formula = input("Enter formula: ").strip()

try:
    mass = molar_mass(formula)
    print(f"Molar mass of {formula}: {mass:.3f} g/mol")
except ValueError as e:
    print("Error:", e)