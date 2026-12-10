"""Inventory operations and location-based item effects."""


ITEMS = {
    "access_card": {
        "name": "Security Access Card",
        "purpose": "Unlocks the door to the server vault.",
    },
    "fuse": {
        "name": "Backup Fuse",
        "purpose": "Allows the maintenance team to restore the power grid after the routing challenge.",
    },
    "medkit": {
        "name": "Medical Kit",
        "purpose": "Stabilizes Dr. Imani and makes the rescue ending possible.",
    },
    "encrypted_drive": {
        "name": "Encrypted Evidence Drive",
        "purpose": "Allows you to broadcast proof of what happened at Asterion.",
    },
}


def add_item(state, item_id):
    """Add an item once. Return True when a new item is added."""
    if item_id not in ITEMS or item_id in state.inventory:
        return False
    state.inventory.append(item_id)
    return True


def remove_item(state, item_id):
    """Remove an item if it is present."""
    if item_id not in state.inventory:
        return False
    state.inventory.remove(item_id)
    return True


def has_item(state, item_id):
    """Check whether the player owns an item."""
    return item_id in state.inventory


def show_inventory(state):
    """Print the player's current items and their purposes."""
    print("\n--- INVENTORY ---")
    if not state.inventory:
        print("Your inventory is empty.")
        return
    for item_id in state.inventory:
        item = ITEMS[item_id]
        print("- " + item["name"] + ": " + item["purpose"])


def use_item(state, item_id, location):
    """Use an item when the player is at a suitable location.

    Returns a message describing the result. The message is None when the
    item is missing or cannot be used at the current location.
    """
    if not has_item(state, item_id):
        return "You do not have that item."

    if item_id == "access_card":
        if location != "security_wing":
            return "Use the access card at the locked door in the Security Wing."
        state.flags["vault_unlocked"] = True
        return "The access card is accepted. The Server Vault door is now unlocked."

    if item_id == "fuse":
        if location != "maintenance_tunnel":
            return "The backup fuse can only be installed at the Maintenance Tunnel panel."
        if not state.flags["power_restored"]:
            return "Complete the power-routing challenge before installing the fuse."
        remove_item(state, "fuse")
        return "The backup fuse is installed and the power grid is stable."

    if item_id == "medkit":
        if location != "research_lab":
            return "Use the medical kit in the Research Laboratory."
        state.flags["scientist_saved"] = True
        remove_item(state, "medkit")
        return "You treat Dr. Imani. She is stable and can reach the evacuation point."

    if item_id == "encrypted_drive":
        if location != "rooftop":
            return "The encrypted drive is ready to be used at the Rooftop Evacuation Point."
        state.flags["archive_copied"] = True
        return "The evidence drive is ready for a secure broadcast."

    return None
