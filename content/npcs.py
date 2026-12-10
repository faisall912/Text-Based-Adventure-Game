"""Dialogue and meaningful interactions for the four game characters."""

from systems.inventory import add_item, has_item


def talk_to_mara(state):
    """Interact with Chief Mara in the Security Wing."""
    if not state.flags["met_mara"]:
        state.flags["met_mara"] = True
        state.flags["mara_clue"] = True
        print("\nMara: 'The terminal uses a simple sequence puzzle. Each number doubles.'")
        print("Mara: 'Solve it, and I can issue a card for the vault.'")
    elif state.flags["terminal_solved"] and not has_item(state, "access_card"):
        print("\nMara: 'You solved the terminal. Here is the Security Access Card.'")
    else:
        print("\nMara: 'Keep your head clear. The vault is the only place with the full archive.'")

    if state.flags["terminal_solved"] and add_item(state, "access_card"):
        print("You received the Security Access Card.")
    elif not state.flags["terminal_solved"]:
        print("Mara: 'The access terminal still needs to be solved.'")


def talk_to_leo(state):
    """Interact with Leo and receive the backup fuse."""
    if not state.flags["met_leo"]:
        state.flags["met_leo"] = True
        print("\nLeo: 'I can restore the grid, but the damaged line must be isolated first.'")
        if add_item(state, "fuse"):
            print("Leo gives you a Backup Fuse.")
    else:
        print("\nLeo: 'Use the fuse only after routing the power safely.'")


def talk_to_imani(state):
    """Interact with Dr. Imani and receive a medical kit."""
    if not state.flags["met_imani"]:
        state.flags["met_imani"] = True
        print("\nDr. Imani: 'The archive proves the shutdown was deliberate. Please help me get out.'")
        if add_item(state, "medkit"):
            print("Dr. Imani gives you a Medical Kit from the emergency cabinet.")
    elif state.flags["scientist_saved"]:
        print("\nDr. Imani: 'Thank you. I am ready to leave when you are.'")
    else:
        print("\nDr. Imani: 'Please use the medical kit before we reach the rooftop.'")


def talk_to_unit7(state):
    """Interact with Unit-7 and copy the encrypted archive when conditions allow."""
    if not state.flags["met_unit7"]:
        state.flags["met_unit7"] = True
        print("\nUnit-7: 'Archive access requires an unlocked vault and a stable power supply.'")
    else:
        print("\nUnit-7: 'I am monitoring the archive integrity and evacuation status.'")

    if state.flags["vault_unlocked"] and state.flags["power_restored"]:
        if add_item(state, "encrypted_drive"):
            state.flags["archive_copied"] = True
            print("Unit-7 copies the encrypted evidence onto a portable drive.")
        else:
            print("Unit-7: 'The evidence drive is already in your inventory.'")
    else:
        print("Unit-7: 'Unlock the vault and restore power before requesting the archive.'")
