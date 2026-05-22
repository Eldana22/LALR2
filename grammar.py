class Grammar:
    def __init__(self):
        self.productions = {}

    def add_production(self, non_terminal, rules):
        self.productions[non_terminal] = rules

    def display(self):
        for non_terminal, rules in self.productions.items():
            print(f"{non_terminal} -> {' | '.join(rules)}")


# Test
grammar = Grammar()

grammar.add_production("E", ["E+T", "T"])
grammar.add_production("T", ["T*F", "F"])
grammar.add_production("F", ["(E)", "id"])

grammar.display()