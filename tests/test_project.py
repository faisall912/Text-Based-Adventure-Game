"""Small standard-library tests for the core project requirements."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from engine.game_engine import GameEngine
from engine.state import GameState
from security import save_load
from security.security import ask_choice, ask_int
from systems.inventory import add_item, has_item, use_item


class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_save_path = save_load.SAVE_PATH
        save_load.SAVE_PATH = Path(self.temp_dir.name) / "savegame.json"

    def tearDown(self):
        save_load.SAVE_PATH = self.original_save_path
        self.temp_dir.cleanup()

    def test_game_state_round_trip(self):
        state = GameState()
        state.current_scene = "research_lab"
        state.flags["chosen_route"] = "research"
        state.visited_scenes.append("research_lab")

        restored = GameState.from_dict(state.to_dict())

        self.assertEqual(restored.current_scene, "research_lab")
        self.assertEqual(restored.flags["chosen_route"], "research")
        self.assertIn("research_lab", restored.visited_scenes)

    def test_item_effects(self):
        state = GameState()
        self.assertTrue(add_item(state, "medkit"))
        self.assertTrue(has_item(state, "medkit"))

        message = use_item(state, "medkit", "research_lab")

        self.assertTrue(state.flags["scientist_saved"])
        self.assertFalse(has_item(state, "medkit"))
        self.assertIn("Dr. Imani", message)

    def test_save_and_load_valid_data(self):
        state = GameState()
        state.flags["chosen_route"] = "maintenance"
        self.assertTrue(save_load.save_game(state.to_dict()))

        restored = save_load.load_game()

        self.assertIsNotNone(restored)
        self.assertEqual(restored["flags"]["chosen_route"], "maintenance")

    def test_modified_save_is_rejected(self):
        state = GameState().to_dict()
        self.assertTrue(save_load.save_game(state))

        blob = json.loads(save_load.SAVE_PATH.read_text(encoding="utf-8"))
        blob["data"]["current_scene"] = "rooftop"
        save_load.SAVE_PATH.write_text(json.dumps(blob), encoding="utf-8")

        self.assertIsNone(save_load.load_game())

    def test_input_helpers_reprompt(self):
        with patch("builtins.input", side_effect=["wrong", "1"]):
            self.assertEqual(ask_choice("Choice: ", {"1", "2"}), "1")

        with patch("builtins.input", side_effect=["not-a-number", "100", "48"]):
            self.assertEqual(ask_int("Number: ", 0, 99), 48)

    def test_three_route_endings(self):
        game = GameEngine()
        game.state.flags["chosen_route"] = "research"
        game.state.flags["scientist_saved"] = True
        game.state.flags["power_restored"] = True
        game.state.inventory.append("encrypted_drive")
        game._choose_ending("broadcast")
        self.assertEqual(game.state.ending, "truth_released")

        game = GameEngine()
        game.state.flags["chosen_route"] = "security"
        game.state.flags["vault_unlocked"] = True
        game._choose_ending("escape")
        self.assertEqual(game.state.ending, "authorized_escape")

        game = GameEngine()
        game.state.flags["chosen_route"] = "maintenance"
        game.state.flags["power_restored"] = True
        game._choose_ending("contain")
        self.assertEqual(game.state.ending, "contained")


if __name__ == "__main__":
    unittest.main()
