import tkinter as tk
from tkinter import messagebox


# ---------------- PARSER CLASS ----------------
class ShiftReduceParser:

    def __init__(self):

        self.action = {
            0: {'i': 'S1'},
            1: {'+': 'S2', '$': 'ACC'},
            2: {'i': 'S3'},
            3: {'$': 'ACC'}
        }

    def parse(self, input_string):

        input_string += '$'

        stack = [0]

        pointer = 0

        output = ""

        while True:

            state = stack[-1]

            current_symbol = input_string[pointer]

            output += f"STACK: {stack}\n"
            output += f"INPUT: {input_string[pointer:]}\n"

            if current_symbol in self.action.get(state, {}):

                action = self.action[state][current_symbol]

                output += f"ACTION: {action}\n\n"

                # ACCEPT
                if action == 'ACC':

                    output += "STRING ACCEPTED\n"
                    break

                # SHIFT
                elif action.startswith('S'):

                    next_state = int(action[1:])

                    stack.append(current_symbol)
                    stack.append(next_state)

                    pointer += 1

            else:

                output += "SYNTAX ERROR\n"
                break

        return output


# ---------------- GUI FUNCTIONS ----------------
def parse_string():

    input_string = input_entry.get()

    if input_string == "":
        messagebox.showerror("Error", "Please enter input string")
        return

    parser = ShiftReduceParser()

    result = parser.parse(input_string)

    output_text.delete(1.0, tk.END)

    output_text.insert(tk.END, result)


def clear_all():

    input_entry.delete(0, tk.END)

    output_text.delete(1.0, tk.END)


# ---------------- MAIN WINDOW ----------------
root = tk.Tk()

root.title("LALR(1) Parser")

root.geometry("700x500")

# ---------------- TITLE ----------------
title_label = tk.Label(
    root,
    text="LALR(1) Parsing Technique",
    font=("Arial", 18, "bold")
)

title_label.pack(pady=10)

# ---------------- INPUT FRAME ----------------
input_frame = tk.Frame(root)

input_frame.pack(pady=10)

input_label = tk.Label(
    input_frame,
    text="Input String:"
)

input_label.grid(row=0, column=0, padx=5)

input_entry = tk.Entry(
    input_frame,
    width=40
)

input_entry.grid(row=0, column=1, padx=5)

# ---------------- BUTTONS ----------------
button_frame = tk.Frame(root)

button_frame.pack(pady=10)

parse_button = tk.Button(
    button_frame,
    text="Parse String",
    command=parse_string,
    width=15
)

parse_button.grid(row=0, column=0, padx=10)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear_all,
    width=15
)

clear_button.grid(row=0, column=1, padx=10)

# ---------------- OUTPUT AREA ----------------
output_label = tk.Label(
    root,
    text="Parser Output:"
)

output_label.pack()

output_text = tk.Text(
    root,
    width=80,
    height=20
)

output_text.pack(pady=10)

# ---------------- RUN GUI ----------------
root.mainloop()