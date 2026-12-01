
# FOL to CNF Conversion

def eliminate_implication(expr):
    if expr[0] == '->':
        return ('OR', ('NOT', expr[1]), expr[2])
    return expr

def move_negation(expr):
    if expr[0] == 'NOT' and expr[1][0] == 'NOT':
        return expr[1][1]
    return expr

def distribute(expr):
    if expr[0] == 'OR':
        a, b = expr[1], expr[2]

        if a[0] == 'AND':
            return ('AND',
                    distribute(('OR', a[1], b)),
                    distribute(('OR', a[2], b)))

        if b[0] == 'AND':
            return ('AND',
                    distribute(('OR', a, b[1])),
                    distribute(('OR', a, b[2])))

    return expr

def to_cnf(expr):
    expr = eliminate_implication(expr)
    expr = move_negation(expr)
    expr = distribute(expr)
    return expr

# Example: P -> Q
fol = ('->', 'P', 'Q')

print("FOL:", fol)
print("CNF:", to_cnf(fol))
