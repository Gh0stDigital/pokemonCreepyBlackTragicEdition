# Creepy Black Mu v107 (on v106): TEAM ROCKET route, part 2 - the test on NUGGET BRIDGE.
#  The NUGGET BRIDGE Rocket (ROUTE 24, bank 14, text 1) normally gives the NUGGET, makes his "join TEAM ROCKET" speech (no real choice) and fights.
#  When the PEWTER contract was paid (v106 quest state D84A low nibble 2 or 3), the player is not BLACK and he is alive:
#   - instead of his speech he recognises the kid from PEWTER and asks "Do you want to join TEAM ROCKET?" with YES / NO;
#   - YES: no battle; "Welcome to TEAM ROCKET!", the player becomes a RECRUIT (D84A low nibble 4; jingle text) and is told to get fully
#     initiated at the GAME CORNER in CELADON CITY. Talking to him again: the recruit reminder.
#   - NO: "...OK, you need convincing!" and his usual battle; talking to him later (his after-battle talk) asks again.
#  Not invited: everything as before. Code: 14:7200 stubs (the join-speech call at 14:54CD and the after-battle-text call at 14:54FC),
#  bank 32:4100 ask107 / aft107 + texts.
from patchlib import *
from patchguard import fo
from sm83asm import asm
V106_SHA='f03c5a36d760bdf8413e2724b0c45e8cd4f42df5a064052059a4ae6286346cfc'
rom=Rom('Creepy_Black_Mu_v106.gb',V106_SHA)
R=bytes(rom.r)
STATE=0xd84a;TEMP=0xd457
PRINTTEXT,TEXTEND,BANKSW,YESNO=0x3c94,0x2504,0x3618,0x362e
def wrap(s,w=17):
    out=[];cur=''
    for word in s.split():
        if cur and len(cur.replace('#','POKe'))+1+len(word.replace('#','POKe'))>w:out.append(cur);cur=word
        else:cur=(cur+' '+word) if cur else word
    out.append(cur);return out
def speech(*ss,end=0x58):return bytes(txt([wrap(s) for s in ss],end,17))
T={
 'ask':speech("Hold on...","You're the kid from PEWTER, aren't you?","Our man at the MUSEUM told us all about you.",
              "The way you handled BROCK... Impressive.","So...","Do you want to join TEAM ROCKET?",end=0x57),
 'yes':speech("Hahaha! I knew it!","Welcome to TEAM ROCKET!"),
 'title':bytes(txt([["<PLAYER> became a","TEAM ROCKET","RECRUIT!"]],0x50))+bytes([0x0b,0x06,0x50]),
 'init':speech("From now on, you're a RECRUIT.","Go to the GAME CORNER in CELADON CITY.","You'll be fully initiated there.",
               "Don't keep the boss waiting, RECRUIT."),
 'no':speech("No?","...What a waste of talent.","OK, you need convincing!"),
 'after':speech("ROCKET: What are you still doing here, RECRUIT?","Get to the GAME CORNER in CELADON CITY!"),
}
C32=0x4100
assert not any(R[fo(0x32,C32):fo(0x32,0x4400)])
# texts after the code: assemble twice (first to size the code)
def build(tx):
    return asm(f"""
ask107:                          ; a join question for an invited kid. TEMP = 0: not invited (do the original), 1: YES (recruit, no battle), 2: NO
    xor a
    ld [{TEMP:#x}],a
    ld a,[$d46c]
    and a
    ret nz
    ld a,[{STATE:#x}]
    and $0f
    cp 4
    jr z,.rec
    cp 2
    ret c
    cp 4
    ret nc
    ld hl,{tx.get('t_ask',0):#x}
    call {PRINTTEXT:#x}
    call {YESNO:#x}
    ld a,[$cc26]
    and a
    jr nz,.no
    ld hl,{tx.get('t_yes',0):#x}
    call {PRINTTEXT:#x}
    ld hl,{STATE:#x}
    ld a,[hl]
    and $f0
    or 4
    ld [hl],a
    ld hl,{tx.get('t_title',0):#x}
    call {PRINTTEXT:#x}
    ld hl,{tx.get('t_init',0):#x}
    call {PRINTTEXT:#x}
    ld a,1
    ld [{TEMP:#x}],a
    ret
.no:ld hl,{tx.get('t_no',0):#x}
    call {PRINTTEXT:#x}
    ld a,2
    ld [{TEMP:#x}],a
    ret
.rec:                            ; already a RECRUIT: the reminder
    ld hl,{tx.get('t_after',0):#x}
    call {PRINTTEXT:#x}
    ld a,1
    ld [{TEMP:#x}],a
    ret
""",C32,{})
code,L=build({})
tx={};blob=bytearray();T0=C32+len(code)
for k,v in T.items():tx['t_'+k]=T0+len(blob);blob+=v
code,L=build(tx);assert C32+len(code)==T0 and T0+len(blob)<=0x4400,(hex(T0+len(blob)))
rom.put(fo(0x32,C32),code+bytes(blob),'Bank 32: v107 NUGGET BRIDGE join question (ask107) + texts')
# bank 14 stubs
o1=fo(0x14,0x54cd);o2=fo(0x14,0x54fc)
assert R[o1-3:o1+3].hex()=='212655cd943c' and R[o2-3:o2+6].hex()=='213055cd943cc30425'
S14=0x7200;assert not any(R[fo(0x14,S14):fo(0x14,S14)+0x40])
s14,L14=asm(f"""
join107:                         ; replaces "call PrintText" of his join speech (hl = the speech): invited -> the question
    push hl
    ld hl,${L['ask107']:04x}
    ld b,$32
    call ${BANKSW:04x}
    pop hl
    ld a,[{TEMP:#x}]
    and a
    jp z,${PRINTTEXT:04x}        ; not invited: his speech, then the battle as before
    dec a
    ret nz                       ; NO: "you need convincing" was said, the battle follows
    pop hl                       ; YES: no battle - drop the return into the battle setup and end the text
    jp ${TEXTEND:04x}
aft107:                          ; replaces "call PrintText" of his after-battle line: invited -> the question again
    push hl
    ld hl,${L['ask107']:04x}
    ld b,$32
    call ${BANKSW:04x}
    pop hl
    ld a,[{TEMP:#x}]
    and a
    ret nz
    jp ${PRINTTEXT:04x}
""",S14,{})
rom.put(fo(0x14,S14),s14,'Bank 14: v107 NUGGET BRIDGE Rocket stubs (join107 / aft107)')
rom.hook(o1,'cd'+le(L14['join107']),'NUGGET BRIDGE Rocket: join speech -> join107','cd943c',provides=('a','f','b','c','d','e','h','l'),
         reviewed='the call printed his join speech; the code after it only sets flags / loads hl,de again (21 2d d7 ...) and never reads registers from PrintText')
rom.hook(o2,'cd'+le(L14['aft107']),'NUGGET BRIDGE Rocket: after-battle line -> aft107','cd943c',provides=('a','f','b','c','d','e','h','l'),
         reviewed='followed by jp TextScriptEnd: nothing reads registers')
rom.finish('Creepy_Black_Mu_v107.gb','manifest_v107.json','CREEPY MU V107',extra=dict(labels={**{k:hex(v) for k,v in L.items()},**{k:hex(v) for k,v in L14.items()},**{k:hex(v) for k,v in tx.items()}}))
