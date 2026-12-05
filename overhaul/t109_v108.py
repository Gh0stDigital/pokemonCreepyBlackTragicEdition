# v108: TEAM ROCKET route part 3 - the CELADON GAME CORNER guard (object 11, in front of the poster at y4 x9). Modes:
#  recruit - RECRUIT (D84A = 4): his usual first line, then "that new RECRUIT ... hurry inside ... don't start any trouble", no battle,
#            D84A = 5; he walks away and is hidden (toggle 70 = D5AE bit 6); the poster's switch can then be found
#  ctl     - control: not a RECRUIT -> his usual battle
#  black   - control: RECRUIT state but BLACK -> no recruit lines
import sys
MY=sys.argv[1]
sys.argv=['x','none'];exec(open('t28_v14.py').read().split("if MODE=='mirage_rate':")[0].replace("MODE=sys.argv[1]","MODE='x'"))
def ok(c,msg):print(('PASS ' if c else 'FAIL ')+msg,flush=True)
ST=0xd84a
def corner(setup):
    warp_from_pallet(0x87,0);m[0xd887]=0;setup()
    for i in range(1,11):m[0xc204+16*i]=4+1;m[0xc205+16*i]=4+1+i;m[0xc206+16*i]=0xff   # the other people out of the walkways (row 1)
    T(20)
    bfs_to(6,9);print('player at',m[0xd361],m[0xd362],flush=True)
def talk(n=80):
    press_('up',20);seen.clear()
    for k in range(n):
        if m[0xd057]:break
        if not box() and k>10:break
        press_('a',70)
    return allt().replace("'","").replace('  ',' ')
if MY=='recruit':
    corner(lambda:m.__setitem__(ST,4))
    t=talk();print(t[-500:],flush=True)
    ok('guarding' in t and 'new RECRUIT' in t and 'pretty dangerous' in t and 'size you up' in t and 'other members' in t,'his first line, then the RECRUIT lines')
    for i in range(150):
        T(10)
        if m[0xd65f]==0 and not box():break
        if box():press_('a',40)
    print('d057',m[0xd057],'state',m[ST],'script',m[0xd65f],'toggle D5AE',hex(m[0xd5ae]),'obj11 pic',hex(m[0xc1b0]),flush=True)
    ok(m[0xd057]==0 and m[ST]&15==5,'no battle, state 5 (let in)')
    ok(m[0xd65f]==0 and m[0xd5ae]&0x40,'he walked away and is hidden (script done, toggle 70 set)')
    ok('tell the BOSS' not in allt() and 'hideout' not in allt().lower(),'no "better tell BOSS" line')
    bfs_to(5,9);press_('up',20);seen.clear()
    for k in range(20):
        if not box() and k>6:break
        press_('a',70)
    print('poster:',allt()[-200:],'pos',m[0xd361],m[0xd362],flush=True)
    ok(m[0xd361]==5 and m[0xd362]==9 and 'switch' in allt(),'the way to the poster is free: its switch is found')
elif MY=='ctl':
    corner(lambda:None)
    t=talk();T(400);print(t[-200:],'d057',m[0xd057],flush=True)
    ok('guarding' in t and 'RECRUIT' not in t and m[0xd057]==2,'not a RECRUIT: his usual line and battle')
elif MY=='black':
    corner(lambda:(m.__setitem__(ST,4),m.__setitem__(0xd46c,1)))
    t=talk();T(400);print(t[-200:],flush=True)
    ok('RECRUIT' not in t and m[ST]&15==4,'as BLACK: no RECRUIT lines')
print('t109 done',flush=True)
