"""Entry point for Blackout Protocol: The Last Signal."""

from engine.game_engine import GameEngine


def main():
    print("-" * 62)
    print("BLACKOUT PROTOCOL: THE LAST SIGNAL")
    print("A Python text-based adventure game")
    print("-" * 62)
    game = GameEngine()
    game.run()


if __name__ == "__main__":
    main()
