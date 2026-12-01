
# First Order Logic Knowledge Base using Forward Chaining

# Knowledge Base: Facts
facts = [
    ("Human", "Socrates"),
    ("Human", "Plato"),
    ("Human", "Aristotle")
]

# Knowledge Base: Rules
# Rule format: (premises, conclusion)

rules = [
    ([("Human", "?x")], ("Mortal", "?x")),

    ([("Mortal", "?x")], ("WillDie", "?x")),

    ([("Human", "?x"), ("Mortal", "?x")],
     ("Wise", "?x"))
]


# Function to match a pattern with a fact
def unify(pattern, fact, substitution=None):
    if substitution is None:
        substitution = {}

    if pattern[0] != fact[0]:
        return None

    p_arg = pattern[1]
    f_arg = fact[1]

    if p_arg.startswith("?"):
        if p_arg in substitution:
            if substitution[p_arg] == f_arg:
                return substitution
            return None

        substitution[p_arg] = f_arg
        return substitution

    if p_arg == f_arg:
        return substitution

    return None


# Apply substitution to a predicate
def substitute(predicate, substitution):
    return (
        predicate[0],
        substitution.get(predicate[1], predicate[1])
    )


# Forward Chaining Algorithm
def forward_chaining(facts, rules, query):

    known_facts = list(facts)

    print("Initial Knowledge Base:")
    for fact in known_facts:
        print(fact)

    print("\nForward Reasoning Starts...\n")

    changed = True

    while changed:
        changed = False

        for premises, conclusion in rules:

            substitutions = [{}]

            # Match all premises with known facts
            for premise in premises:
                new_substitutions = []

                for sub in substitutions:
                    matched = False

                    for fact in known_facts:
                        temp_sub = unify(
                            premise,
                            fact,
                            sub.copy()
                        )

                        if temp_sub is not None:
                            new_substitutions.append(temp_sub)
                            matched = True

                substitutions = new_substitutions

                if not substitutions:
                    break

            # Generate new facts
            for sub in substitutions:
                new_fact = substitute(conclusion, sub)

                if new_fact not in known_facts:
                    known_facts.append(new_fact)
                    print("New Fact Derived:", new_fact)
                    changed = True

    print("\nFinal Knowledge Base:")
    for fact in known_facts:
        print(fact)

    print("\nQuery:", query)

    if query in known_facts:
        print("Result: Query Proved Successfully!")
        return True
    else:
        print("Result: Query Cannot Be Proved!")
        return False


# Main Program
print("FIRST ORDER LOGIC - FORWARD CHAINING\n")

query = ("WillDie", "Socrates")

forward_chaining(facts, rules, query)
