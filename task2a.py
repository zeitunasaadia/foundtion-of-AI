from constraint import Problem

problem = Problem()

colors = ["Red", "Green", "Blue"]

regions = ["WA", "NT", "SA", "Q", "NSW"]

problem.addVariables(regions, colors)

problem.addConstraint(lambda wa, nt: wa != nt, ("WA", "NT"))
problem.addConstraint(lambda wa, sa: wa != sa, ("WA", "SA"))
problem.addConstraint(lambda nt, sa: nt != sa, ("NT", "SA"))
problem.addConstraint(lambda nt, q: nt != q, ("NT", "Q"))
problem.addConstraint(lambda sa, q: sa != q, ("SA", "Q"))
problem.addConstraint(lambda sa, nsw: sa != nsw, ("SA", "NSW"))
problem.addConstraint(lambda q, nsw: q != nsw, ("Q", "NSW"))

solutions = problem.getSolutions()

print("Number of solutions:", len(solutions))
print("One solution:", solutions[0])