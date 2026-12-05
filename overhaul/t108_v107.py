# v107: TEAM ROCKET route part 2 - NUGGET BRIDGE. Modes:
#  yes    - invited (PEWTER paid, D84A = 2): NUGGET, then "Do you want to join TEAM ROCKET?" YES/NO; YES: no battle, RECRUIT (D84A = 4),
#           told to go to the CELADON GAME CORNER; talking again: the recruit reminder
#  no     - invited: NO -> "you need convincing!" and his battle
#  after  - invited later, NUGGET given and already beaten: his after-battle talk asks the question; YES -> RECRUIT
#  ctl    - control: not invited -> his usual speech and battle, no question
#  black  - control: invited but BLACK -> no question
import sys
MY=sys.argv[1]
sys.argv=['x','none'];exec(open('t28_v14.py').read().split("if MODE=='mirage_rate':")[0].replace("MODE=sys.argv[1]","MODE='x'"))
def ok(c,msg):print(('PASS ' if c else 'FAIL ')+msg,flush=True)
ST=0xd84a
def bridge(setup):
    warp_from_pallet(0x23,0);m[0xd887]=0;setup()
    return 1                                    # object 1 = the Rocket (text 1; sprite 07 as in the base game)
def talk(i,answer='yes',n=80):
    y,x=m[0xd361],m[0xd362];m[0xc204+16*i]=y-1+4;m[0xc205+16*i]=x+4;m[0xc206+16*i]=0xff
    T(10);p.button('up',8);T(20);seen.clear();asked=False
    for k in range(n):
        if m[0xd057]:break
        s=' '.join(txt())
        if 'YES' in s and 'NO' in s and not asked:
            asked=True
            if answer=='no':press_('down',20)
            press_('a',90);continue
        if not box() and k>12:break
        press_('a',70)
    return allt().replace("'","").replace('  ',' '),asked
def bag():return {m[0xd31e+2*k]:m[0xd31f+2*k] for k in range(m[0xd31d])}
NUGGET=0x31
if MY=='yes':
    i=bridge(lambda:m.__setitem__(ST,2));print('rocket object',i,flush=True)
    t,asked=talk(i,'yes');print('1:',t[-500:],flush=True)
    ok(asked and 'kid from PEWTER' in t and 'join TEAM ROCKET' in t,'invited: he knows the kid from PEWTER and asks YES/NO')
    ok(NUGGET in bag(),'the NUGGET was given first, as before')
    ok('Welcome to TEAM ROCKET' in t and 'RECRUIT' in t and 'GAME CORNER' in t and 'CELADON' in t,'YES: welcome, RECRUIT, initiation at the CELADON GAME CORNER')
    T(400);ok(m[0xd057]==0 and m[ST]&15==4,'no battle (also 400 frames later), state 4 (RECRUIT)')
    t,asked=talk(i,'yes');print('2:',t[-200:],flush=True)
    ok('still doing here' in t and not asked and m[0xd057]==0,'talking again: the recruit reminder, no question, no battle')
elif MY=='no':
    i=bridge(lambda:m.__setitem__(ST,2))
    t,asked=talk(i,'no');T(400);print(t[-300:],flush=True)
    ok(asked and 'convincing' in t and m[0xd057]==2 and m[ST]&15==2,'NO: "you need convincing!" and his battle (state stays 2)')
elif MY=='after':
    def s():m[ST]=3;m[0xd7ef]|=3
    i=bridge(s)
    t,asked=talk(i,'yes');print(t[-300:],flush=True)
    ok(asked and 'Welcome to TEAM ROCKET' in t and m[ST]&15==4 and m[0xd057]==0,'already beaten: his after-battle talk asks; YES -> RECRUIT')
elif MY=='ctl':
    i=bridge(lambda:None)
    t,asked=talk(i,'yes');T(400);print(t[-300:],flush=True)
    ok(not asked and 'kid from PEWTER' not in t and m[0xd057]==2,'not invited: no question, his usual speech and battle')
elif MY=='black':
    i=bridge(lambda:(m.__setitem__(ST,2),m.__setitem__(0xd46c,1)))
    t,asked=talk(i,'yes');print(t[-200:],flush=True)
    ok(not asked and 'kid from PEWTER' not in t,'as BLACK: no question')
print('t108 done',flush=True)
