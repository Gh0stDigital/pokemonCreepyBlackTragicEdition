# Creepy Black Mu v109 (on v108): TEAM ROCKET route, part 4 - the RECRUIT in the ROCKET HIDEOUT.
#  As a RECRUIT (D84A low nibble >= 4) inside the hideout (maps C7-CB), the grunts don't spot the player and don't walk up to him;
#  they fight only when talked to, and then, instead of their usual line, they test the newcomer (one of four lines, chosen by the
#  grunt's sprite slot so each grunt keeps his line):
#   "Hey, you're the new RECRUIT? Let's see if you're as dangerous as they say!" / "So the BOSS let a kid in? Prove you belong here,
#   newbie!" / "Every newcomer gets tested. Nothing personal, RECRUIT!" / "Heh. Fresh meat. Show me what you've got before the BOSS
#   sees you!"   - then their usual battle. GIOVANNI (sprite 17) and everything outside the hideout are untouched.
#  How: the sight-check home stub (0:167B, v28) read D46C (BLACK); it now reads D84D, which the new first link of the 2E:4000 map-load
#  chain (sgt109, 2E:7FD0) sets to "BLACK, or RECRUIT on a hideout map" at every map load. The pre-battle text dispatcher (home 0:00CE ->
#  bank 31) now enters rd109 (31:7400), which prints the newcomer line (carry = printed) or goes on to v84's rdisp84 as before.
from patchlib import *
from patchguard import fo
from sm83asm import asm
V108_SHA='3c261c8675e81317986747c65084e43811fb43f35baa85ed4f7f3c6cd854f49e'
rom=Rom('Creepy_Black_Mu_v108.gb',V108_SHA)
R=bytes(rom.r)
STATE=0xd84a;SIGHT=0xd84d;PRINTTEXT=0x3c94
HIDE0,HIDE1=0xc7,0xcc                        # ROCKET HIDEOUT B1F-B4F + elevator
def wrap(s,w=17):
    out=[];cur=''
    for word in s.split():
        if cur and len(cur)+1+len(word)>w:out.append(cur);cur=word
        else:cur=(cur+' '+word) if cur else word
    out.append(cur);return out
def speech(*ss,end=0x58):return bytes(txt([wrap(s) for s in ss],end,17))
LINES=[speech("Hey, you're the new RECRUIT?","Let's see if you're as dangerous as they say!"),
       speech("So the BOSS let a kid in?","Prove you belong here, newbie!"),
       speech("Every newcomer gets tested.","Nothing personal, RECRUIT!"),
       speech("Heh. Fresh meat.","Show me what you've got before the BOSS sees you!")]
# ---- 1. sight: the home stub reads D84D instead of D46C
assert R[0x167b:0x1688].hex()=='fa6cd4a7ca48333effea13cfc9'
rom.code(0x167b,bytes.fromhex('fa'+le(SIGHT)),'Sight-check home stub: reads D84D (BLACK, or RECRUIT in the hideout) instead of D46C','fa6cd4',
         reviewed='operand of the stub\'s first load; nothing jumps into 0x167C-0x167D')
old_ml=R[fo(0x2e,0x4000):fo(0x2e,0x4003)];assert old_ml[0]==0xc3;NEXT=old_ml[1]|old_ml[2]<<8
SG=0x7fd0;assert not any(R[fo(0x2e,SG):fo(0x2e,SG)+0x28])
sg,_=asm(f"""
sgt109:                          ; map load: D84D = BLACK, or a RECRUIT on a hideout map
    ld a,[$d46c]
    and a
    jr nz,.set
    ld a,[$d35e]
    cp ${HIDE0:02x}
    jr c,.set0
    cp ${HIDE1:02x}
    jr nc,.set0
    ld a,[{STATE:#x}]
    and $0f
    cp 4
    jr c,.set0
    ld a,1
    jr .set
.set0:
    xor a
.set:
    ld [{SIGHT:#x}],a
    jp ${NEXT:04x}
""",SG,{})
assert SG+len(sg)<=0x8000
rom.put(fo(0x2e,SG),sg,'Bank 2E: sgt109 (map load: who is not spotted - BLACK, or a RECRUIT in the hideout)')
rom.code(fo(0x2e,0x4000),bytes.fromhex('c3'+le(SG)),'Map-load chain: sgt109 first',old_ml)
# ---- 2. the newcomer lines (bank 31, in front of rdisp84)
assert R[0xd1:0xd4].hex()=='21805a';RD84=0x5a80
C31=0x7400
def build(t):
    return asm(f"""
rd109:                           ; d = 0 before the battle. A RECRUIT talking to a grunt in the hideout: the newcomer line (carry = printed)
    ld a,d
    and a
    jp nz,${RD84:04x}
    ld a,[{SIGHT:#x}]
    and a
    jp z,${RD84:04x}
    ld a,[$d46c]
    and a
    jp nz,${RD84:04x}
    ld a,[$cf13]                 ; the sprite talked to: only the grunts (picture 18), not GIOVANNI
    swap a
    ld l,a
    ld h,$c1
    ld a,[hl]
    cp $18
    jp nz,${RD84:04x}
    ld a,[$cf13]
    and 3
    add a
    ld e,a
    ld d,0
    ld hl,tab
    add hl,de
    ld a,[hl+]
    ld h,[hl]
    ld l,a
    call {PRINTTEXT:#x}
    scf
    ret
tab:
    dw ${t[0]:04x},${t[1]:04x},${t[2]:04x},${t[3]:04x}
""",C31,{})
code,L=build([0,0,0,0]);ta=[];a=C31+len(code)
for b in LINES:ta.append(a);a+=len(b)
code,L=build(ta);assert C31+len(code)==ta[0] and a<=0x7600
assert not any(R[fo(0x31,C31):fo(0x31,a)])
rom.put(fo(0x31,C31),code+b''.join(LINES),'Bank 31: v109 rd109 (RECRUIT in the hideout: the grunts test the newcomer) + lines')
rom.data(0xd2,bytes.fromhex(le(L['rd109'])),'Home stub 0:00CE -> rd109 (then rdisp84)',le(RD84))
rom.finish('Creepy_Black_Mu_v109.gb','manifest_v109.json','CREEPY MU V109',extra=dict(labels={**{k:hex(v) for k,v in L.items()},'sgt109':hex(SG)}))
