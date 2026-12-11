## github account and name
Faisal Alazemi and karla - frq8
Yousef alanezi and salem alanezi - Germanium08
Faisal alblooshi and arica - faisall912

## Team role allocation

| Student | Project role | Primary files |

Faisal R Sh R Alazemi | Role 1 — Core Engine + Integration | `main.py`, startup/integration changes in `engine/game_engine.py` 
 Karla Fonseca | Role 1 — Core Engine + Integration | `engine/state.py`, scene navigation/integration in `engine/game_engine.py` 
Yousef A F H Alenezi| Role 2 — Story + Gameplay Systems | `content/story.py` 
 Salem F S Dh Alenezi | Role 2 — Story + Gameplay Systems | `content/npcs.py`, `systems/inventory.py` 
 Faisal Khaled Ali Ebrahim Alblooshi | Role 3 — Challenges + Cybersecurity | `systems/challenges.py` 
Arica McClamy | Role 3 — Challenges + Cybersecurity | `security/security.py`, `security/save_load.py` 


### Faisal R Sh R Alazemi — startup and integration

1. `Create the main Python entry point`
2. `Connect the entry point to the game engine`
3. `Add the game title and opening instructions`
4. `Handle clean game shutdown from the entry point`
5. `Integrate startup behaviour with the final game loop`
6. `Fix startup and integration issues found during team testing`

### Karla Fonseca — game state and navigation

1. `Create the GameState class and default scene`
2. `Add inventory and story flags to saved game state`
3. `Validate scene and item data when restoring a state`
4. `Implement scene-specific navigation choices`
5. `Connect save and load actions to the game loop`
6. `Fix navigation and state-restoration edge cases`

### Yousef A F H Alenezi — story and branching content

1. `Write the opening Control Room scene`
2. `Add the Security Wing story scene and route details`
3. `Add the Maintenance Tunnel story scene and route details`
4. `Add the Research Laboratory scene and rescue details`
5. `Write the Server Vault and Rooftop scenes`
6. `Refine the route descriptions and ending conditions in the story outline`

### Salem F S Dh Alenezi — NPCs and inventory

1. `Define the four inventory items and their purposes`
2. `Implement inventory add remove and lookup functions`
3. `Add location-based item use effects`
4. `Implement Chief Mara and Leo interactions`
5. `Implement Dr Imani and Unit-7 interactions`
6. `Test item rewards and NPC interactions across all routes`

### Faisal Khaled Ali Ebrahim Alblooshi  — challenge logic

1. `Implement the security terminal sequence challenge`
2. `Add bounded numeric input to the terminal puzzle`
3. `Implement the power-routing challenge`
4. `Require the backup fuse before the power challenge`
5. `Connect successful challenges to story flags and item effects`
6. `Test incorrect answers retries and challenge completion`

### Arica McClamy — input validation and save security

1. `Implement the ask_choice input validation helper`
2. `Implement the ask_int range validation helper`
3. `Save the game state as structured JSON`
4. `Add SHA-256 digest generation to saved data`
5. `Verify the digest and reject altered save files`
6. `Handle missing malformed and unreadable save files safely`

