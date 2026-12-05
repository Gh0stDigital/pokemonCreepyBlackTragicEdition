Creepy Black Mu v108 (on v107): TEAM ROCKET route, part 3 - the GAME CORNER guard lets the RECRUIT in
SHA-256: 3c261c8675e81317986747c65084e43811fb43f35baa85ed4f7f3c6cd854f49e

CELADON GAME CORNER: the Rocket guarding the poster (object 11, y5 x9) still opens with "I'm guarding this poster! Go away, or else!".
When the player is a RECRUIT (D84A = 4, from v107) and not BLACK, he does not fight:
  "...Wait a sec. Oh, I see. You're that new RECRUIT. Heard you're pretty dangerous. Well, hurry inside so the BOSS can really size
   you up. Don't start any trouble with the other members, though... Or there'll be trouble."
He then steps away from the poster (his usual after-battle walk, without his "better tell the BOSS" line) and is hidden as after a
battle (toggle 70), so the poster's switch to the hideout can be found. D84A = 5 (let in by the guard).
Not a RECRUIT / BLACK: everything as before (his battle; v74's dead-Rocket handling unchanged).

Code: gcj107 (12:7300) replaces the PrintText call of his first line (12:4EA1): a RECRUIT gets the new lines, the map script is set
to its after-battle step (D65F = 1) and the battle setup is skipped; gcs107 (12:7300+) sits in front of v74's gc74 (call at 12:4C26)
and skips the after-battle speech for state 5. Logic + text: bank 32:4D20.
Test: t109_v108.py recruit / ctl / black; t82_v74.py gamecorner still passes.
The "don't start any trouble with the other members" warning is only words for now (the hideout part comes next).
