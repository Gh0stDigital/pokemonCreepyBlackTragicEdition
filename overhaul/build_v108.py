# Creepy Black Mu v108 (on v107): TEAM ROCKET route, part 3 - the GAME CORNER guard lets the RECRUIT in.
#  CELADON GAME CORNER (map 87, bank 12), the Rocket guarding the poster (text 11): his first line stays ("I'm guarding this poster!...").
#  When the player is a RECRUIT (D84A low nibble 4) and not BLACK, he does not fight: "...Wait a sec. Oh, I see. You're that new RECRUIT.
#  Heard you're pretty dangerous. Well, hurry inside so the BOSS can really size you up. Don't start any trouble with the other members,
#  though... or there'll be trouble." Then he steps away from the poster (his usual after-battle walk, without the "tell the BOSS" line)
#  and is hidden like after a battle. D84A low nibble 5 = let in by the guard.
#  Code: gcj107 (12:7300) replaces the PrintText call of his first line (12:4EA1); recruit -> the map script goes to its after-battle
#  step 1 at once (D65F = 1) and the battle setup is skipped. gcs107 sits in front of v74's gc74 (call at 12:4C26): state 5 -> no
#  after-battle speech (his walk and hiding stay). Logic + text: bank 32:4D20.
from patchlib import *
from patchguard import fo
from sm83asm import asm
V107_SHA='0c444d8b19bfcfdddf77f70d62987c4eda431c8c36ad39984ea058bb3d90a1db'
rom=Rom('Creepy_Black_Mu_v107.gb',V107_SHA)
R=bytes(rom.r)
STATE=0xd84a;TEMP=0xd457;SCRIPT=0xd65f
PRINTTEXT,TEXTEND,BANKSW=0x3c94,0x2504,0x3618
def wrap(s,w=17):
    out=[];cur=''
    for word in s.split():
        if cur and len(cur.replace('#','POKe'))+1+len(word.replace('#','POKe'))>w:out.append(cur);cur=word
        else:cur=(cur+' '+word) if cur else word
    out.append(cur);return out
def speech(*ss,end=0x58):return bytes(txt([wrap(s) for s in ss],end,17))
T_REC=speech("...Wait a sec.","Oh, I see. You're that new RECRUIT.","Heard you're pretty dangerous.",
             "Well, hurry inside so the BOSS can really size you up.","Don't start any trouble with the other members, though...",
             "Or there'll be trouble.")
C32=0x4d20;assert not any(R[fo(0x32,C32):fo(0x32,C32)+0x200])
def build(t):
    return asm(f"""
gc108:                           ; after his first line: a RECRUIT is let in. TEMP = 1: handled (no battle)
    xor a
    ld [{TEMP:#x}],a
    ld a,[$d46c]
    and a
    ret nz
    ld a,[{STATE:#x}]
    and $0f
    cp 4
    ret nz
    ld hl,{t:#x}
    call {PRINTTEXT:#x}
    ld hl,{STATE:#x}
    ld a,[hl]
    and $f0
    or 5
    ld [hl],a
    ld a,1
    ld [{SCRIPT:#x}],a           ; the map script's after-battle step: he walks away and is hidden
    ld [{TEMP:#x}],a
    xor a
    ldh [$b4],a
    ldh [$b3],a
    ldh [$b2],a
    ret
""",C32,{})
code,L=build(0);t_rec=C32+len(code);code,L=build(t_rec);assert C32+len(code)==t_rec
rom.put(fo(0x32,C32),code+T_REC,'Bank 32: v108 GAME CORNER guard lets the RECRUIT in (gc108 + text)')
# bank 12 stubs
o1=fo(0x12,0x4ea1);assert R[o1-3:o1+3].hex()=='21ce4ecd943c'
o2=fo(0x12,0x4c26);assert R[o2:o2+7].hex()=='cd407100000000'
GC74=0x7140
S12=0x7300;assert not any(R[fo(0x12,S12):fo(0x12,S12)+0x30])
s12,L12=asm(f"""
gcj107:                          ; his first line (hl), then the RECRUIT check
    call {PRINTTEXT:#x}
    ld hl,${L['gc108']:04x}
    ld b,$32
    call {BANKSW:#x}
    ld a,[{TEMP:#x}]
    and a
    ret z                        ; not a RECRUIT: the battle setup follows as before
    pop hl                       ; RECRUIT: skip the battle setup, end the text
    jp {TEXTEND:#x}
gcs107:                          ; in front of v74's gc74: let in (state 5) -> no after-battle speech, the walk stays
    ld a,[{STATE:#x}]
    and $0f
    cp 5
    ret z
    jp ${GC74:04x}
""",S12,{})
rom.put(fo(0x12,S12),s12,'Bank 12: v108 GAME CORNER guard stubs (gcj107 / gcs107)')
rom.hook(o1,'cd'+le(L12['gcj107']),'GAME CORNER guard: first line -> gcj107','cd943c',provides=('a','f','b','c','d','e','h','l'),
         reviewed='the call printed his first line; the battle setup after it reloads every register it uses (21 2d d7 ...)')
rom.hook(o2,'cd'+le(L12['gcs107']),'GAME CORNER guard after battle: gc74 call -> gcs107 (then gc74)','cd4071',provides=('a','f'),
         reviewed='gcs107 only reads D84A and either returns (the walk code that follows reloads a) or tail-jumps to gc74 unchanged')
rom.finish('Creepy_Black_Mu_v108.gb','manifest_v108.json','CREEPY MU V108',extra=dict(labels={**{k:hex(v) for k,v in L.items()},**{k:hex(v) for k,v in L12.items()},'t_rec':hex(t_rec)}))
