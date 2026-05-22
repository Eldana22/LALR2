class ShiftReduceParser:

    def __init__(self):

        # ACTION TABLE
        self.action = {
            0: {'i': 'S1'},
            1: {'+': 'S2', '$': 'ACC'},
            2: {'i': 'S3'},
            3: {'$': 'ACC'}
        }

    # ---------------- PARSE FUNCTION ----------------
    def parse(self, input_string):

        # Add end marker
        input_string += '$'

        # Initial stack
        stack = [0]

        # Input pointer
        pointer = 0

        print("\nSHIFT-REDUCE PARSING\n")

        while True:

            state = stack[-1]

            current_symbol = input_string[pointer]

            print(f"STACK: {stack}")
            print(f"INPUT: {input_string[pointer:]}")

            # Check action
            if current_symbol in self.action.get(state, {}):

                action = self.action[state][current_symbol]

                print(f"ACTION: {action}")

                # ACCEPT
                if action == 'ACC':

                    print("\nSTRING ACCEPTED")
                    break

                # SHIFT
                elif action.startswith('S'):

                    next_state = int(action[1:])

                    stack.append(current_symbol)
                    stack.append(next_state)

                    pointer += 1

            else:

                print("\nSYNTAX ERROR")
                break

            print()


# ---------------- TEST ----------------

parser = ShiftReduceParser()

input_string = "i+i"

parser.parse(input_string)