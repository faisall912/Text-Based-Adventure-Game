"""Two short puzzles used by the story."""

from security.security import ask_choice, ask_int
from systems.inventory import has_item


def solve_terminal_challenge(state):
    """Solve the doubling-sequence puzzle in the Security Wing."""
    if state.flags["terminal_solved"]:
        print("The terminal is already unlocked.")
        return True

    print("\nCHALLENGE 1: SECURITY TERMINAL")
    if state.flags["mara_clue"]:
        print("Mara's clue: each number doubles.")
    print("Complete the sequence: 3, 6, 12, 24, __")

    for attempt in range(2):
        answer = ask_int("Enter the next number: ", 0, 99)
        if answer == 48:
            state.flags["terminal_solved"] = True
            print("Correct. The security terminal accepts your answer.")
            return True
        if attempt == 0:
            print("That is not correct. You have one more attempt.")

    print("The terminal remains locked. You can try again after reviewing the clue.")
    return False


def solve_power_grid_challenge(state):
    """Choose the safe sequence for restoring power in the Maintenance Tunnel."""
    if state.flags["power_restored"]:
        print("The station's power grid is already restored.")
        return True

    if not has_item(state, "fuse"):
        print("You need a Backup Fuse. Talk to Leo in the Maintenance Tunnel first.")
        return False

    print("\nCHALLENGE 2: POWER-ROUTING PANEL")
    print("Which sequence safely restores the damaged grid?")
    print("1. Reconnect the damaged line, energize it, then inspect it.")
    print("2. Isolate the damaged line, connect the backup fuse, then restart.")
    print("3. Restart the grid repeatedly until it works.")

    for attempt in range(2):
        answer = ask_choice("Choose 1, 2, or 3: ", {"1", "2", "3"})
        if answer == "2":
            state.flags["power_restored"] = True
            print("Correct. The grid is stable and the station has power again.")
            return True
        if attempt == 0:
            print("That sequence is unsafe. Try once more.")

    print("The panel remains offline. You can attempt the routing challenge again.")
    return False
