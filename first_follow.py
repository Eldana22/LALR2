class FirstFollow:
    def __init__(self, grammar, start_symbol):
        self.grammar = grammar
        self.start_symbol = start_symbol

        self.first = {}
        self.follow = {}

    # ---------------- FIRST SET ----------------
    def compute_first(self):

        for non_terminal in self.grammar:
            self.first[non_terminal] = set()

        changed = True

        while changed:
            changed = False

            for non_terminal in self.grammar:

                for production in self.grammar[non_terminal]:

                    first_symbol = production[0]

                    # Terminal or epsilon
                    if not first_symbol.isupper() or first_symbol == "e":

                        if first_symbol not in self.first[non_terminal]:
                            self.first[non_terminal].add(first_symbol)
                            changed = True

                    # Non-terminal
                    else:

                        for symbol in self.first[first_symbol]:

                            if symbol not in self.first[non_terminal]:
                                self.first[non_terminal].add(symbol)
                                changed = True

    # ---------------- FOLLOW SET ----------------
    def compute_follow(self):

        # Initialize FOLLOW sets
        for non_terminal in self.grammar:
            self.follow[non_terminal] = set()

        # Add $ to start symbol
        self.follow[self.start_symbol].add('$')

        changed = True

        while changed:
            changed = False

            for lhs in self.grammar:

                for production in self.grammar[lhs]:

                    for i in range(len(production)):

                        symbol = production[i]

                        # Only for non-terminals
                        if symbol.isupper():

                            # If not last symbol
                            if i + 1 < len(production):

                                next_symbol = production[i + 1]

                                # Next is terminal
                                if not next_symbol.isupper():

                                    if next_symbol not in self.follow[symbol]:
                                        self.follow[symbol].add(next_symbol)
                                        changed = True

                                # Next is non-terminal
                                else:

                                    for item in self.first[next_symbol]:

                                        if item != 'e' and item not in self.follow[symbol]:
                                            self.follow[symbol].add(item)
                                            changed = True

                            # Last symbol
                            else:

                                for item in self.follow[lhs]:

                                    if item not in self.follow[symbol]:
                                        self.follow[symbol].add(item)
                                        changed = True

    # ---------------- DISPLAY ----------------
    def display_first(self):

        print("\nFIRST Sets:")

        for non_terminal in self.first:
            print(f"FIRST({non_terminal}) = {self.first[non_terminal]}")

    def display_follow(self):

        print("\nFOLLOW Sets:")

        for non_terminal in self.follow:
            print(f"FOLLOW({non_terminal}) = {self.follow[non_terminal]}")


# ---------------- TEST GRAMMAR ----------------

grammar = {
    "E": ["TR"],
    "R": ["+TR", "e"],
    "T": ["FY"],
    "Y": ["*FY", "e"],
    "F": ["(E)", "i"]
}

ff = FirstFollow(grammar, "E")

ff.compute_first()
ff.compute_follow()

ff.display_first()
ff.display_follow()