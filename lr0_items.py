class LR0Parser:

    def __init__(self, grammar):
        self.grammar = grammar
        self.states = []
        self.transitions = []

    # ---------------- CLOSURE ----------------
    def closure(self, items):

        closure_set = items.copy()

        changed = True

        while changed:
            changed = False

            new_items = []

            for item in closure_set:

                lhs, rhs = item.split("->")

                dot_position = rhs.find('.')

                # Symbol after dot
                if dot_position + 1 < len(rhs):

                    next_symbol = rhs[dot_position + 1]

                    # If non-terminal
                    if next_symbol.isupper():

                        for production in self.grammar[next_symbol]:

                            new_item = f"{next_symbol}->.{production}"

                            if new_item not in closure_set:
                                new_items.append(new_item)
                                changed = True

            closure_set.extend(new_items)

        return sorted(closure_set)

    # ---------------- GOTO ----------------
    def goto(self, items, symbol):

        moved_items = []

        for item in items:

            lhs, rhs = item.split("->")

            dot_position = rhs.find('.')

            if dot_position + 1 < len(rhs):

                next_symbol = rhs[dot_position + 1]

                if next_symbol == symbol:

                    # Move dot
                    rhs_list = list(rhs)

                    rhs_list[dot_position], rhs_list[dot_position + 1] = (
                        rhs_list[dot_position + 1],
                        rhs_list[dot_position]
                    )

                    new_rhs = "".join(rhs_list)

                    moved_items.append(f"{lhs}->{new_rhs}")

        return self.closure(moved_items)

    # ---------------- GET SYMBOLS ----------------
    def get_symbols(self):

        symbols = set()

        for lhs in self.grammar:

            symbols.add(lhs)

            for production in self.grammar[lhs]:

                for char in production:
                    symbols.add(char)

        return symbols

    # ---------------- BUILD STATES ----------------
    def build_states(self):

        # Initial state
        start_item = ["E->.E+T"]

        initial_state = self.closure(start_item)

        self.states.append(initial_state)

        changed = True

        while changed:
            changed = False

            current_states = self.states.copy()

            for i, state in enumerate(current_states):

                for symbol in self.get_symbols():

                    goto_state = self.goto(state, symbol)

                    if goto_state:

                        if goto_state not in self.states:
                            self.states.append(goto_state)
                            changed = True

                        target_index = self.states.index(goto_state)

                        transition = (i, symbol, target_index)

                        if transition not in self.transitions:
                            self.transitions.append(transition)

    # ---------------- DISPLAY STATES ----------------
    def display_states(self):

        print("\nCANONICAL LR(0) STATES:\n")

        for i, state in enumerate(self.states):

            print(f"I{i}:")

            for item in state:
                print("   ", item)

            print()

    # ---------------- DISPLAY TRANSITIONS ----------------
    def display_transitions(self):

        print("\nTRANSITIONS:\n")

        for source, symbol, target in self.transitions:

            print(f"I{source} --{symbol}--> I{target}")


# ---------------- TEST GRAMMAR ----------------

grammar = {
    "E": ["E+T", "T"],
    "T": ["T*F", "F"],
    "F": ["(E)", "i"]
}

parser = LR0Parser(grammar)

parser.build_states()

parser.display_states()

parser.display_transitions()