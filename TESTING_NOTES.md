# Testing Notes

The project does not require an external test framework. Use the following checks before submission.

## Quick run

```bash
python main.py
```

## Required functional checks

1. Check all three starting routes.
2. Enter invalid text at a menu and confirm the program displays an error and asks again.
3. Enter a non-number at the terminal puzzle and confirm `ask_int()` asks again.
4. Complete the terminal puzzle with `48`, speak to Mara, and use the access card.
5. Speak to Leo, complete power challenge option `2`, and confirm power is restored.
6. Speak to Dr. Imani and use the medical kit.
7. Enter the vault after access and power are ready; speak to Unit-7 and confirm the encrypted drive is awarded.
8. Reach the rooftop and test each ending.
9. Save, restart the program, load the save, and confirm the scene and inventory are restored.
10. Change a value under `data` in `savegame.json` without updating its hash. Load again and confirm the save is rejected.

## Example successful route

- Control Room → Research Laboratory (select the research path first)
- Talk to Dr. Imani → Use Medical Kit
- Security Wing → Talk to Mara → Solve terminal (`48`) → Talk to Mara again → Use access card
- Maintenance Tunnel → Talk to Leo → Power challenge (`2`)
- Server Vault → Talk to Unit-7 → Rooftop → Broadcast evidence

Expected result: **Truth Released** ending.
