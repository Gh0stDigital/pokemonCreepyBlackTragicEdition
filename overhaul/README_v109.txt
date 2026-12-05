Creepy Black Mu v109 (on v108): TEAM ROCKET route, part 4 - the RECRUIT in the ROCKET HIDEOUT
SHA-256: cf9cc12a13a038bc8b0aeb8c56bec7b7b97f06b22dc2fc62827b142beb93be3f

As a RECRUIT (D84A >= 4) inside the ROCKET HIDEOUT (maps C7-CA, + elevator CB), not BLACK:
- the grunts don't spot the player and don't walk up to him (he can walk right through their lines of sight);
- they fight only when talked to, and then, instead of their usual line, test the newcomer (one of four lines, fixed per grunt):
  "Hey, you're the new RECRUIT? Let's see if you're as dangerous as they say!" / "So the BOSS let a kid in? Prove you belong here,
  newbie!" / "Every newcomer gets tested. Nothing personal, RECRUIT!" / "Heh. Fresh meat. Show me what you've got before the BOSS
  sees you!" - then their usual battle.
GIOVANNI (sprite 17) and every map outside the hideout are untouched; not a RECRUIT = everything as before; BLACK is still never spotted.

How: the sight-check home stub (0:167B, v28) read D46C (BLACK); it now reads D84D, set at every map load by sgt109 (2E:7FD0, new first
link of the 2E:4000 chain) to "BLACK, or a RECRUIT on a hideout map". The pre-battle text dispatcher (home 0:00CE) now enters rd109
(31:7400, lines after it), which prints the newcomer line (carry = printed) or continues to v84's rdisp84 as before.
Note: D84D is computed when a map loads (also when a saved game is continued): code that makes the player BLACK in the middle of a map
takes effect for the sight check at the next map load (the climax happens in the trainerless chamber).
Tests: t110_v109.py flag / sight (a RECRUIT steps into grunt 2's view on B1F: not spotted on v109, spotted on v108; control: not a
RECRUIT is spotted) / talk; t36_v28.py sight (BLACK still unspotted) passes.
