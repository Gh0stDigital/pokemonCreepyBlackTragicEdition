Creepy Black Mu v107 (on v106): TEAM ROCKET route, part 2 - the test on NUGGET BRIDGE
SHA-256: 0c444d8b19bfcfdddf77f70d62987c4eda431c8c36ad39984ea058bb3d90a1db

The NUGGET BRIDGE Rocket (ROUTE 24, object 1) still gives the NUGGET first. When the PEWTER contract was paid (v106 state D84A = 2/3),
the player is not BLACK and the Rocket is alive, his "join TEAM ROCKET" speech is replaced by a real question:
  "Hold on... You're the kid from PEWTER, aren't you? Our man at the MUSEUM told us all about you. The way you handled BROCK...
   Impressive. So... Do you want to join TEAM ROCKET?"  YES / NO
- YES: no battle. "Hahaha! I knew it! Welcome to TEAM ROCKET!", "<PLAYER> became a TEAM ROCKET RECRUIT!" (item jingle), "From now on,
  you're a RECRUIT. Go to the GAME CORNER in CELADON CITY. You'll be fully initiated there. Don't keep the boss waiting, RECRUIT."
  D84A = 4 (RECRUIT). Talking to him again: "What are you still doing here, RECRUIT? Get to the GAME CORNER in CELADON CITY!"
- NO: "No? ...What a waste of talent. OK, you need convincing!" and his usual battle. Talking to him afterwards (his after-battle
  line) asks the question again.
- Not invited / BLACK: everything as before.

Code: bank 14:7200 join107 (replaces the PrintText call of his join speech at 14:54CD; YES drops the return into the battle setup and
ends the text) and aft107 (the after-battle line's PrintText call at 14:54FC); bank 32:4100 ask107 + texts.
Test: t108_v107.py yes / no / after / ctl / black; t78_v70.py route24 still passes.
