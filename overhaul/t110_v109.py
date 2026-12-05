# v109: TEAM ROCKET route part 4 - the RECRUIT in the ROCKET HIDEOUT (maps C7-CA). Modes:
#  flag   - D84D after a map load: RECRUIT in the hideout = 1, RECRUIT elsewhere = 0, not a RECRUIT in the hideout = 0, BLACK anywhere = 1
#  sight  - a grunt facing the player two tiles away: a RECRUIT is not spotted (no battle); control: not a RECRUIT -> he spots him
#  talk   - talking to a grunt: a RECRUIT hears a newcomer line, then the battle; control: not a RECRUIT -> his usual line and battle
import sys
MY=sys.argv[1]
sys.argv=['x','none'];exec(open('t28_v14.py').read().split("if MODE=='mirage_rate':")[0].replace("MODE=sys.argv[1]","MODE='x'"))
def ok(c,msg):print(('PASS ' if c else 'FAIL ')+msg,flush=True)
ST=0xd84a;NEW=['new RECRUIT','let a kid in','newcomer gets tested','Fresh meat']
def go(mp,setup):                                # the state is set BEFORE the map loads (D84D is computed at map load)
    load('pallet_with_ghost');lead(0x1f);m[0xd16b+29]=0x3f;m[0xd455]=255;setup()
    for i in range(m[0xd3ae]):m[0xd3af+4*i+2]=0;m[0xd3af+4*i+3]=mp
    for i in range(6):
        if m[0xd35e]==mp:break
        walk('up',1)
    T(120);m[0xd887]=0
def rec():m[ST]=4
if MY=='flag':
    for name,mp,setup,want in (('RECRUIT in the hideout',0xc7,rec,1),('RECRUIT outside',0x87,rec,0),('not a RECRUIT in the hideout',0xc7,lambda:None,0),
                               ('BLACK outside',0x87,lambda:m.__setitem__(0xd46c,1),1)):
        load('pallet_with_ghost');lead(0x1f);m[0xd455]=255;setup()
        for i in range(m[0xd3ae]):m[0xd3af+4*i+2]=0;m[0xd3af+4*i+3]=mp
        for i in range(6):
            if m[0xd35e]==mp:break
            walk('up',1)
        T(120)
        ok(m[0xd35e]==mp and m[0xd84d]==want,'%s: D84D = %d'%(name,m[0xd84d]))
elif MY=='sight':                                # grunt 2 stands at (6,12) facing right: stepping down from (5,14) to (6,14) enters his view
    for recruit in (True,False):
        go(0xc7,rec if recruit else (lambda:None))
        bfs_to(5,14);print('at',m[0xd361],m[0xd362],'grunt2',m[0xc224]-4,m[0xc225]-4,hex(m[0xc129]),flush=True)
        seen.clear()
        p.button('down',8);T(40)
        for k in range(60):
            T(10)
            if m[0xd057]:break
            if box():press_('a',40)
        k='RECRUIT' if recruit else 'not a RECRUIT'
        print(k,'battle',m[0xd057],'pos',m[0xd361],m[0xd362],'D84D',m[0xd84d],allt()[-100:],flush=True)
        if recruit:ok(m[0xd057]==0 and (m[0xd361],m[0xd362])==(6,14),'RECRUIT: steps into grunt 2\'s line of sight, not spotted (no battle)')
        else:ok(m[0xd057]==2,'not a RECRUIT: grunt 2 spots him and fights (control)')
elif MY=='talk':
    for recruit in (True,False):
        go(0xc7,rec if recruit else (lambda:None))
        res=[]
        for g in (1,2,3,4):
            if recruit:m[ST]=4
            y,x=m[0xd361],m[0xd362];m[0xc204+16*g]=y-1+4;m[0xc205+16*g]=x+4;m[0xc206+16*g]=0xff
            T(10);p.button('up',8);T(20);seen.clear()
            for k in range(30):
                if m[0xd057]:break
                press_('a',70)
            T(300);t=allt().replace("'","")
            hit=[n for n in NEW if n in t];res.append((g,hit,m[0xd057]))
            print('RECRUIT' if recruit else 'not', g,hit,'battle',m[0xd057],t[-120:],flush=True)
            break
        k='RECRUIT' if recruit else 'not a RECRUIT'
        if recruit:ok(res[0][1] and res[0][2]==2,'RECRUIT: a newcomer line, then his battle')
        else:ok(not res[0][1] and res[0][2]==2,'not a RECRUIT: his usual line and battle (control)')
print('t110 done',flush=True)
