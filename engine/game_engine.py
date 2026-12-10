"""Main navigation loop and integration for the adventure game."""

from content.npcs import talk_to_imani, talk_to_leo, talk_to_mara, talk_to_unit7
from content.story import ENDINGS, SCENES
from engine.state import GameState
from security.save_load import load_game, save_game
from security.security import ask_choice
from systems.challenges import solve_power_grid_challenge, solve_terminal_challenge
from systems.inventory import show_inventory, use_item


class GameEngine:
    """Connects the story, characters, inventory, puzzles, and security modules."""

    def __init__(self):
        self.state = GameState()
        self.last_scene = None

    def run(self):
        """Start the game loop and continue until the player reaches an ending."""
        print("\nYou are the station's emergency response officer.")
        print("Explore the station, help the crew, and decide what to do with the archive.")
        print("You can view your inventory, save, or load at any time.\n")

        while self.state.ending is None:
            self._show_scene_if_needed()
            actions = self._get_scene_actions()
            self._show_menu(actions)
            valid = set(actions.keys()) | {"i", "m", "s", "l", "q"}
            choice = ask_choice("Your choice: ", valid)

            if choice in actions:
                action_type, target = actions[choice][1], actions[choice][2]
                self._dispatch(action_type, target)
            elif choice == "i":
                show_inventory(self.state)
            elif choice == "m":
                self._show_map()
            elif choice == "s":
                if save_game(self.state.to_dict()):
                    print("Game saved successfully.")
            elif choice == "l":
                self._load()
            elif choice == "q":
                print("You leave the station before making a final decision. Game ended.")
                break

        if self.state.ending:
            print("\n" + "=" * 54)
            print("ENDING: " + self.state.ending.upper().replace("_", " "))
            print(ENDINGS[self.state.ending])
            print("First route taken: " + (self.state.flags["chosen_route"] or "Not selected"))
            print("=" * 54)

    def _show_scene_if_needed(self):
        """Print a location description once when the player enters it."""
        if self.state.current_scene != self.last_scene:
            scene = SCENES[self.state.current_scene]
            print("\n\n--- " + scene["title"].upper() + " ---")
            print(scene["description"])
            if self.state.current_scene not in self.state.visited_scenes:
                self.state.visited_scenes.append(self.state.current_scene)
            self.last_scene = self.state.current_scene

    def _get_scene_actions(self):
        """Return available scene choices as code, label, action, and target."""
        scene = self.state.current_scene
        if scene == "control_room":
            return {
                "1": ("Enter the Security Wing (security route)", "move", "security_wing"),
                "2": ("Enter the Maintenance Tunnel (maintenance route)", "move", "maintenance_tunnel"),
                "3": ("Enter the Research Laboratory (research route)", "move", "research_lab"),
                "4": ("Go to the Server Vault", "move", "server_vault"),
                "5": ("Go to the Rooftop Evacuation Point", "move", "rooftop"),
            }
        if scene == "security_wing":
            return {
                "1": ("Talk to Chief Mara", "npc", "mara"),
                "2": ("Solve the security terminal challenge", "challenge", "terminal"),
                "3": ("Use the Security Access Card", "use_item", "access_card"),
                "4": ("Return to the Control Room", "move", "control_room"),
                "5": ("Go to the Maintenance Tunnel", "move", "maintenance_tunnel"),
                "6": ("Go to the Research Laboratory", "move", "research_lab"),
                "7": ("Enter the Server Vault", "move", "server_vault"),
            }
        if scene == "maintenance_tunnel":
            return {
                "1": ("Talk to Leo", "npc", "leo"),
                "2": ("Attempt the power-routing challenge", "challenge", "power"),
                "3": ("Return to the Control Room", "move", "control_room"),
                "4": ("Go to the Security Wing", "move", "security_wing"),
                "5": ("Go to the Research Laboratory", "move", "research_lab"),
                "6": ("Go to the Server Vault", "move", "server_vault"),
            }
        if scene == "research_lab":
            return {
                "1": ("Talk to Dr. Imani", "npc", "imani"),
                "2": ("Use the Medical Kit on Dr. Imani", "use_item", "medkit"),
                "3": ("Return to the Control Room", "move", "control_room"),
                "4": ("Go to the Security Wing", "move", "security_wing"),
                "5": ("Go to the Maintenance Tunnel", "move", "maintenance_tunnel"),
                "6": ("Go to the Server Vault", "move", "server_vault"),
            }
        if scene == "server_vault":
            return {
                "1": ("Talk to Unit-7 and request the archive", "npc", "unit7"),
                "2": ("Recover the encrypted evidence drive", "recover_drive", "archive"),
                "3": ("Go to the Rooftop Evacuation Point", "move", "rooftop"),
                "4": ("Return to the Control Room", "move", "control_room"),
                "5": ("Go to the Research Laboratory", "move", "research_lab"),
            }
        if scene == "rooftop":
            return {
                "1": ("Broadcast the encrypted evidence", "ending", "broadcast"),
                "2": ("Escape quietly without broadcasting", "ending", "escape"),
                "3": ("Activate the emergency containment system", "ending", "contain"),
                "4": ("Return to the Server Vault", "move", "server_vault"),
            }
        return {}

    @staticmethod
    def _show_menu(actions):
        print("\nWhat would you like to do?")
        for code, details in actions.items():
            print(code + ". " + details[0])
        print("I. View inventory   M. View station map")
        print("S. Save game        L. Load game        Q. Quit")

    def _dispatch(self, action_type, target):
        """Run one selected action."""
        if action_type == "move":
            self._move(target)
        elif action_type == "npc":
            if target == "mara":
                talk_to_mara(self.state)
            elif target == "leo":
                talk_to_leo(self.state)
            elif target == "imani":
                talk_to_imani(self.state)
            elif target == "unit7":
                talk_to_unit7(self.state)
        elif action_type == "challenge":
            if target == "terminal":
                solve_terminal_challenge(self.state)
            elif target == "power":
                if solve_power_grid_challenge(self.state):
                    message = use_item(self.state, "fuse", "maintenance_tunnel")
                    if message:
                        print(message)
        elif action_type == "use_item":
            print(use_item(self.state, target, self.state.current_scene))
        elif action_type == "recover_drive":
            self._recover_drive()
        elif action_type == "ending":
            self._choose_ending(target)

    def _move(self, target):
        """Move to a valid scene, enforcing access to the Server Vault."""
        if target == "server_vault" and not self.state.flags["vault_unlocked"]:
            print("The Server Vault is locked. Solve the terminal, speak to Mara, and use the access card.")
            return

        if target in {"security_wing", "maintenance_tunnel", "research_lab"}:
            if not self.state.flags["chosen_route"]:
                route_names = {
                    "security_wing": "security",
                    "maintenance_tunnel": "maintenance",
                    "research_lab": "research",
                }
                self.state.flags["chosen_route"] = route_names[target]
                print("You have chosen the " + route_names[target] + " story path.")

        self.state.current_scene = target

    def _recover_drive(self):
        """Recover the archive if the vault is open and the grid is stable."""
        if not self.state.flags["vault_unlocked"]:
            print("The vault is still locked. Obtain and use the Security Access Card first.")
            return
        if not self.state.flags["power_restored"]:
            print("The archive terminal needs stable power. Restore the grid in Maintenance first.")
            return
        talk_to_unit7(self.state)

    def _choose_ending(self, choice):
        """Set an ending based on the player's final decision and progress."""
        route = self.state.flags["chosen_route"]
        if choice == "broadcast":
            if "encrypted_drive" not in self.state.inventory:
                print("You do not have the encrypted evidence drive. Return to the Server Vault first.")
                return
            message = use_item(self.state, "encrypted_drive", "rooftop")
            if message:
                print(message)
            if (route == "research" and self.state.flags["scientist_saved"]
                    and self.state.flags["power_restored"]):
                self.state.ending = "truth_released"
            else:
                self.state.ending = "evidence_only"
        elif choice == "escape":
            if route == "security" and self.state.flags["vault_unlocked"]:
                self.state.ending = "authorized_escape"
            else:
                self.state.ending = "silent_escape"
        elif choice == "contain":
            if route == "maintenance" and self.state.flags["power_restored"]:
                self.state.ending = "contained"
            else:
                self.state.ending = "failed_containment"

    def _load(self):
        data = load_game()
        if data is None:
            print("No valid save was found. Your current game has not been changed.")
            return
        try:
            self.state = GameState.from_dict(data)
            self.last_scene = None
            print("Game loaded successfully.")
        except ValueError as error:
            print("The saved game is not usable: " + str(error))

    def _show_map(self):
        print("\n--- STATION MAP ---")
        print("Control Room -> Security Wing -> Server Vault -> Rooftop")
        print("Control Room -> Maintenance Tunnel -> Server Vault")
        print("Control Room -> Research Laboratory -> Server Vault")
        print("You may revisit locations before making your final decision.")
