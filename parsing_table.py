class ParsingTable:

    def __init__(self):
        self.action = {}
        self.goto = {}

    # ---------------- ADD ACTION ----------------
    def add_action(self, state, symbol, action):

        if state not in self.action:
            self.action[state] = {}

        self.action[state][symbol] = action

    # ---------------- ADD GOTO ----------------
    def add_goto(self, state, symbol, target):

        if state not in self.goto:
            self.goto[state] = {}

        self.goto[state][symbol] = target

    # ---------------- DISPLAY ACTION ----------------
    def display_action(self):

        print("\nACTION TABLE:\n")

        for state in self.action:

            print(f"State {state}:")

            for symbol in self.action[state]:

                action = self.action[state][symbol]

                print(f"   {symbol} : {action}")

    # ---------------- DISPLAY GOTO ----------------
    def display_goto(self):

        print("\nGOTO TABLE:\n")

        for state in self.goto:

            print(f"State {state}:")

            for symbol in self.goto[state]:

                target = self.goto[state][symbol]

                print(f"   {symbol} : {target}")


# ---------------- TEST ----------------

table = ParsingTable()

# Example ACTION entries
table.add_action(0, "i", "S5")
table.add_action(1, "+", "S6")
table.add_action(1, "$", "ACC")

# Example GOTO entries
table.add_goto(0, "E", 1)
table.add_goto(0, "T", 2)
table.add_goto(0, "F", 3)

# Display
table.display_action()
table.display_goto()