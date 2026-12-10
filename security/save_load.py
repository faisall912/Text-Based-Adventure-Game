"""JSON save/load functions with SHA-256 tamper detection."""

import hashlib
import hmac
import json
from pathlib import Path


SAVE_PATH = Path(__file__).resolve().parents[1] / "savegame.json"


def save_game(state):
    """Save a game-state dictionary and its SHA-256 digest.

    Returns True on success and False when the file cannot be written.
    """
    try:
        payload = json.dumps(state, indent=2, sort_keys=True)
        digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        blob = {"data": state, "hash": digest}
        SAVE_PATH.write_text(json.dumps(blob, indent=2), encoding="utf-8")
        return True
    except (OSError, TypeError, ValueError) as error:
        print("Could not save the game: " + str(error))
        return False


def load_game():
    """Load and verify the save. Return None if missing, invalid, or modified."""
    if not SAVE_PATH.exists():
        return None

    try:
        blob = json.loads(SAVE_PATH.read_text(encoding="utf-8"))
        if not isinstance(blob, dict) or "data" not in blob or "hash" not in blob:
            raise ValueError("Save file structure is invalid.")

        expected = blob["hash"]
        if not isinstance(expected, str):
            raise ValueError("Save hash is invalid.")

        payload = json.dumps(blob["data"], indent=2, sort_keys=True)
        actual = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        if not hmac.compare_digest(actual, expected):
            print("WARNING: Save file looks tampered with. Starting a fresh game.")
            return None

        if not isinstance(blob["data"], dict):
            raise ValueError("Saved game data is invalid.")
        return blob["data"]
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        print("WARNING: Save file could not be verified (" + str(error) + "). Starting fresh.")
        return None
