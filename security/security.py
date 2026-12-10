"""Safe input helpers used by every game prompt."""


def _handle_closed_input():
    print("\nInput was closed. The game is exiting safely.")
    raise SystemExit(0)


def ask_choice(prompt, valid):
    """Repeat until the player enters one of the permitted text choices."""
    valid_choices = {str(choice).strip().lower() for choice in valid}
    if not valid_choices:
        raise ValueError("ask_choice requires at least one valid choice.")

    while True:
        try:
            answer = input(prompt).strip().lower()
        except EOFError:
            _handle_closed_input()
        if answer in valid_choices:
            return answer
        print("Invalid choice. Try one of: " + ", ".join(sorted(valid_choices)))


def ask_int(prompt, lo, hi):
    """Repeat until the player enters a whole number in the given range."""
    if lo > hi:
        raise ValueError("The lower limit cannot be greater than the upper limit.")

    while True:
        try:
            value = int(input(prompt).strip())
            if lo <= value <= hi:
                return value
            print("Number must be between " + str(lo) + " and " + str(hi) + ".")
        except ValueError:
            print("Please type a whole number.")
        except EOFError:
            _handle_closed_input()
