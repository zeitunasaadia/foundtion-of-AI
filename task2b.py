from constraint import Problem

subcounties = [
    "Westlands", "DagorettiNorth", "DagorettiSouth",
    "Langata", "Kibra",
    "EmbakasiCentral", "EmbakasiEast", "EmbakasiWest", "EmbakasiSouth",
    "Kasarani", "Roysambu", "Ruaraka",
    "Kamukunji", "Starehe", "Mathare", "Makadara"
]

# Simulated adjacency (important for CSP)
edges = [
    ("Westlands", "DagorettiNorth"),
    ("Westlands", "Starehe"),
    ("DagorettiNorth", "DagorettiSouth"),
    ("DagorettiSouth", "Langata"),
    ("Langata", "Kibra"),
    ("Kibra", "Westlands"),

    ("EmbakasiCentral", "EmbakasiEast"),
    ("EmbakasiCentral", "EmbakasiWest"),
    ("EmbakasiEast", "EmbakasiSouth"),
    ("EmbakasiWest", "EmbakasiSouth"),

    ("Kasarani", "Roysambu"),
    ("Roysambu", "Ruaraka"),

    ("Kamukunji", "Starehe"),
    ("Starehe", "Mathare"),
    ("Mathare", "Makadara"),
]

def solve_coloring(num_colors):
    problem = Problem()
    colors = ["Red", "Green", "Blue", "Yellow"][:num_colors]

    problem.addVariables(subcounties, colors)

    for a, b in edges:
        problem.addConstraint(lambda x, y: x != y, (a, b))

    return problem.getSolutions()

for c in range(2, 5):
    solutions = solve_coloring(c)
    if solutions:
        print(f"Minimum colors needed: {c}")
        print("Example solution:", solutions[0])
        break