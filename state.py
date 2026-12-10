"""Stores and validates the player's game state."""


SCENE_IDS = {
    "control_room",
    "security_wing",
    "maintenance_tunnel",
    "research_lab",
    "server_vault",
    "rooftop",
}

ITEM_IDS = {"access_card", "fuse", "medkit", "encrypted_drive"}

DEFAULT_FLAGS = {
    "chosen_route": "",
    "met_mara": False,
    "mara_clue": False,
    "terminal_solved": False,
    "vault_unlocked": False,
    "met_leo": False,
    "power_restored": False,
    "met_imani": False,
    "scientist_saved": False,
    "met_unit7": False,
    "archive_copied": False,
}

VALID_ROUTES = {"", "security", "maintenance", "research"}
VALID_ENDINGS = {
    "truth_released",
    "evidence_only",
    "silent_escape",
    "authorized_escape",
    "contained",
    "failed_containment",
}


class GameState:
    """Holds the information required to continue a game."""

    def __init__(self):
        self.current_scene = "control_room"
        self.inventory = []
        self.flags = DEFAULT_FLAGS.copy()
        self.visited_scenes = []
        self.ending = None

    def to_dict(self):
        """Convert the state into JSON-compatible values."""
        return {
            "current_scene": self.current_scene,
            "inventory": list(self.inventory),
            "flags": self.flags.copy(),
            "visited_scenes": list(self.visited_scenes),
            "ending": self.ending,
        }

    @classmethod
    def from_dict(cls, data):
        """Build a state from saved data after checking its structure."""
        if not isinstance(data, dict):
            raise ValueError("The saved game is not a valid dictionary.")

        scene = data.get("current_scene", "control_room")
        if not isinstance(scene, str) or scene not in SCENE_IDS:
            raise ValueError("The saved game contains an unknown location.")

        inventory = data.get("inventory", [])
        if (not isinstance(inventory, list)
                or any(not isinstance(item, str) or item not in ITEM_IDS for item in inventory)):
            raise ValueError("The saved inventory is not valid.")

        raw_flags = data.get("flags", {})
        if not isinstance(raw_flags, dict):
            raise ValueError("The saved game flags are not valid.")

        flags = DEFAULT_FLAGS.copy()
        for key, default_value in DEFAULT_FLAGS.items():
            value = raw_flags.get(key, default_value)
            if isinstance(default_value, bool) and not isinstance(value, bool):
                raise ValueError("A saved game flag has an invalid value.")
            if isinstance(default_value, str) and not isinstance(value, str):
                raise ValueError("A saved game route has an invalid value.")
            flags[key] = value

        if flags["chosen_route"] not in VALID_ROUTES:
            raise ValueError("The saved game contains an unknown story route.")

        visited = data.get("visited_scenes", [])
        if (not isinstance(visited, list)
                or any(not isinstance(scene_id, str) or scene_id not in SCENE_IDS for scene_id in visited)):
            raise ValueError("The saved visit history is not valid.")

        ending = data.get("ending")
        if ending is not None and (not isinstance(ending, str) or ending not in VALID_ENDINGS):
            raise ValueError("The saved ending is not valid.")

        state = cls()
        state.current_scene = scene
        state.inventory = list(dict.fromkeys(inventory))
        state.flags = flags
        state.visited_scenes = list(dict.fromkeys(visited))
        state.ending = ending
        return state
