# Text-Based-Adventure-Game


**Course:** CYSE/SYST 130  
**Project:** Final Group Project — Text-Based Adventure Game (Python)  


## Project overview

Asterion Research Station has suffered a deliberate system shutdown. The player explores the station, works with its crew, solves two security-related challenges, recovers an encrypted archive, and chooses how to end the emergency.

The game uses only the Python standard library. No third-party packages are required.


## How to run

1. Install Python 3.9 or later.
2. Download or clone the team repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python main.py
```

The game uses only standard-library modules, so `pip install` is not needed.

## Required content checklist

### Three story paths

1. **Security path:** Visit the Security Wing, speak with Chief Mara, solve the security terminal puzzle, and obtain the access card.
2. **Maintenance path:** Visit the Maintenance Tunnel, speak with Leo, solve the power-routing challenge, and restore the station grid.
3. **Research path:** Visit the Research Laboratory, speak with Dr. Imani, and use the medical kit to help her reach the evacuation point.

The player chooses an initial route from the Control Room and can revisit other locations before the final decision. The first route has a real effect on the outcome: research can produce the full truth-release ending, security can unlock an authorized escape, and maintenance can enable successful containment.

### Three or more endings

1. **Truth Released:** Choose the research path, help Dr. Imani, restore power, recover the drive, and broadcast the evidence.
2. **Evidence Only:** Broadcast the drive without completing all research-path, rescue, and power conditions.
3. **Authorized Escape:** Choose the security path, unlock the Server Vault, and escape without broadcasting.
4. **Silent Escape:** Escape without the security-route authorization or broadcasting evidence.
5. **Contained / Failed Containment:** Choose the maintenance path, restore power, and activate containment; otherwise the containment attempt fails.

### Four locations or major events

- Central Control Room — opening scene and route selection.
- Security Wing — Mara, the terminal challenge, and access to the vault.
- Maintenance Tunnel — Leo and the power-routing challenge.
- Research Laboratory — Dr. Imani and the rescue decision.
- Server Vault — Unit-7 and the encrypted archive.
- Rooftop Evacuation Point — final decision and endings.

### Four NPCs

- **Chief Mara:** Gives a clue for the security terminal and issues the access card after the puzzle is solved.
- **Leo:** Explains the safe repair procedure and provides a backup fuse.
- **Dr. Imani:** Explains the importance of the archive and provides a medical kit.
- **Unit-7:** Explains archive requirements and copies the evidence drive when the vault is unlocked and power is restored.

### Four inventory items

- **Security Access Card:** Unlocks the Server Vault.
- **Backup Fuse:** Used in the Maintenance Tunnel after the power-routing challenge.
- **Medical Kit:** Stabilizes Dr. Imani and enables the best rescue ending.
- **Encrypted Evidence Drive:** Allows the player to broadcast proof from the rooftop.

The player can view the inventory at any time by entering `I`.

### Two challenges

- **Security terminal:** Complete the doubling sequence `3, 6, 12, 24, __` by entering `48`.
- **Power-routing panel:** Select the safe procedure: isolate the damaged line, connect the backup fuse, and restart the grid.

Both challenges allow another attempt after an incorrect answer.

### Mini Cyber Pack

- **Input validation:** All game choices use `ask_choice()` or `ask_int()` from `security/security.py`. Invalid text and out-of-range numbers are rejected and the player is prompted again.
- **Save/load with tamper check:** `security/save_load.py` saves the state as JSON with a SHA-256 digest. Loading recomputes the digest and rejects a missing, malformed, or modified save.

**Security note:** The SHA-256 digest detects accidental or unauthorised edits when the digest is not also replaced. It is a tamper check for this class project, not encryption or a production-grade signed save system.

## Project folder structure

```text
Text-Based-Adventure-Game/
├── main.py
├── engine/
│   ├── __init__.py
│   ├── game_engine.py
│   └── state.py
├── content/
│   ├── __init__.py
│   ├── story.py
│   └── npcs.py
├── systems/
│   ├── __init__.py
│   ├── inventory.py
│   └── challenges.py
├── security/
│   ├── __init__.py
│   ├── security.py
│   └── save_load.py
├── tests/
│   └── test_project.py
├── README.md
├── STORY_OUTLINE.md



```

## Automated tests

Run the included standard-library test suite from the project folder:

```bash
python -m unittest discover -s tests -v
```

The tests cover state restoration, inventory effects, valid and modified save files, safe input re-prompting, and the three route-specific endings.

## Manual test checklist

- [ ] Start the game and choose each of the three initial routes.
- [ ] Enter invalid letters and numbers at menus; confirm the game does not crash.
- [ ] Solve the terminal challenge and obtain the access card from Mara.
- [ ] Use the access card and enter the Server Vault.
- [ ] Talk to Leo, solve the power-routing challenge, and restore power.
- [ ] Talk to Dr. Imani and use the medical kit.
- [ ] Talk to Unit-7 after unlocking the vault and restoring power; obtain the drive.
- [ ] Broadcast evidence and confirm the **Truth Released** ending.
- [ ] Save, quit, restart, and load a valid save.
- [ ] Edit `savegame.json` manually and confirm that loading rejects the modified save.
- [ ] Try the quiet escape and containment endings.
- [ ] Confirm that inventory, visited locations, and story flags are retained after loading.


