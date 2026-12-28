# Banda sonora de Blackhaven: folk eslavo. Cada tema es un lazo sin costura.
import sys,os; exec(open('/home/claude/musica/base.py').read())
OUT='/home/claude/blackhaven/mus'; os.makedirs(OUT,exist_ok=True); E=.5; PRE=.3
def raiz(c): # cuerdas del laúd: raíz, quinta, octava, tercera, quinta
    r=N[c[0]]+(1 if '#' in c else -1 if 'b' in c else 0); r+=36
    while r<41: r+=12
    while r>52: r-=12
    return (r,r+7,r+12,r+(15 if c.endswith('m') else 16),r+19)
def mel(t): # "D5:3 F5:2 | ..." en corcheas; r = silencio
    R=[]
    for B in t.split('|'):
        o=0; L=[]
        for x in B.split():
            n,d=x.split(':'); d=float(d)
            if n!='r': L.append((o,d,n))
            o+=d
        R.append(L)
    return R
def pasos(t,n): # formato antiguo del juego: una nota o punto por corchea
    q=[x for x in t.replace('|',' ').split()]; R=[]
    for i in range(0,len(q),n):
        L=[]
        for j,x in enumerate(q[i:i+n]):
            if x!='.': L.append([j,1,x])
            elif L: L[-1][1]+=1
        R.append([tuple(x) for x in L])
    return R
VOZ=dict(vi=(110,122,54,55),v2=(110,114,84,55),la=(24,86,40,40),du=(15,126,90,50),dr=(21,46,64,60),cb=(43,88,64,45),vo=(52,100,64,80),ta=(116,110,64,45),fl=(75,98,74,80),ce=(42,112,60,60),ac=(21,124,76,45),oh=(53,90,60,95),ob=(69,120,58,80),sh=(111,112,70,55),st=(48,104,64,75),ga=(109,44,80,50),fa=(70,108,76,55))
class Tema(Pieza):
    def __init__(s,nom,bpm,met,voces,lufs=-19,tono=0):
        super().__init__(nom); s.met=met; s.u=sum(met); s.C=s.u*E; s.lufs=lufs; s.b=0; s.k=0; s.tono=tono
        for v in voces.split():
            a=VOZ[v]; s.inst(v,*a)
        s.inst('b',0,98,64,40,bat=True); s.tempo(0,bpm); s.gs=[sum(met[:i]) for i in range(len(met))]
    def sec(s,ac,m=None,lead=(),g=1.,**L):
        """una vuelta: acordes, melodía, quién canta y qué capas suenan"""
        ac=ac.split(); n=len(ac); b0=s.b; C=s.C; gs=s.gs; u=s.u
        for i,c in enumerate(ac):
            B=b0+i*C; H=raiz(c); bajo=H[0]-(12 if H[0]>45 else 0)
            if 'la' in L: # arpegio
                pat=[0,3,4,2,3,4,1,3,4,2]
                for j in range(u): a=j in gs; P=H[0] if j==0 else H[1] if (a and j==gs[len(gs)//2]) else H[pat[j%10] or 2]; s.nota('la',B+j*E,1.1,P,(88 if a else 60)*g*L['la'],.012,1)
            if 'ras' in L: # rasgueo de pelea
                for j in range(u): a=j in gs; s.nota('la',B+j*E,.45,H[[0,2,3,1,3,2,4,3,2,4][j]],(100 if a else 70)*g*L['ras']); s.nota('la',B+j*E,.3,H[4 if a else 3],(88 if a else 48)*g*L['ras'])
            if 'du' in L:
                for j in range(u): a=j in gs; s.nota('du',B+j*E,.4,H[[4,3,2,4,3,4,2,3,4,3][j]]+12,(84 if a else 60)*g*L['du']); s.nota('du',B+j*E+.25,.2,H[[3,2,4,2,4,3,3,2,3,4][j]]+12,50*g*L['du'])
            if 'gota' in L: # salterio suelto, noche
                for j in range(0,u,1): s.nota('du',B+j*E,2.2,H[[0,2,4,3,2,4,3,2,4,3][j]]+(12 if j else 0),(66 if j==0 else 46+6*(j%3==0))*g*L['gota'],.03,1)
            if 'cb' in L:
                for q,o in enumerate(gs): d=(s.met[q])*E*.93; s.nota('cb',B+o*E,d,bajo+(7 if q==1 and len(gs)>2 else 0),(100 if q==0 else 84)*g*L['cb'])
            if 'cbl' in L: s.nota('cb',B,C*.97,bajo,78*g*L['cbl'],.01,1)
            if 'ce' in L:
                for q,o in enumerate(gs): s.nota('ce',B+o*E,s.met[q]*E*.7,bajo+12,(92 if q==0 else 74)*g*L['ce'])
            if 'cel' in L: s.nota('ce',B,C,H[3] if i%2 else H[2],72*g*L['cel'],.02,1.02); s.onda('ce',B,B+C/2,80,112); s.onda('ce',B+C/2,B+C,112,82)
            if 'st' in L: [s.nota('st',B,C,x,66*g*L['st'],.02,1.02) for x in H[1:4]]
            if 'dr' in L and i%4==0: s.nota('dr',B,C*min(4,n-i),50+s.tono,56*L['dr'],0,1.01); s.nota('dr',B,C*min(4,n-i),57+s.tono,50*L['dr'],0,1.01)
            if 'ga' in L and i%4==0: s.nota('ga',B,C*min(4,n-i),50+s.tono,60*L['ga'],0,1.0)
            if 'ta' in L:
                for q,o in enumerate(gs): s.nota('ta',B+o*E,.5,36 if q==0 else 43 if q%2 else 40,(118 if q==0 else 88 if q==1 else 98)*g*L['ta'])
                if L['ta']>.85 and i%2: s.nota('ta',B+C-.25,.2,50,92*g)
            if 'tas' in L: s.nota('ta',B,.6,38,66*g*L['tas']); [s.nota('ta',B+o*E,.4,45,46*g*L['tas']) for o in gs[1:]]
            if 'pan' in L:
                for j in range(u): s.nota('b',B+j*E,.2,54,(84 if j in gs else 46)*g*L['pan'])
            if 'con' in L:
                for j,k,v in((2,64,80),(4,63,70),(6,64,84),(6.5,63,64)):
                    if j<u: s.nota('b',B+j*E,.2,k,v*g*L['con'])
            if 'palmas' in L: [s.nota('b',B+o*E,.2,39,(74 if q else 50)*g*L['palmas']) for q,o in enumerate(gs)]
            if 'vo' in L: # gritos del coro
                X=(H[1],H[2],H[1]+12)
                if i%2==0: [s.nota('vo',B,C*.26,x,104*g*L['vo']) for x in X]; s.nota('vo',B+gs[1]*E,C*.5,H[2],88*g*L['vo'])
                else: [s.nota('vo',B,C*.94,x,104*g*L['vo']) for x in X]
            if 'vol' in L: [s.nota('vo',B,C,x,86*g*L['vol'],.03,1.02) for x in (H[0] if H[0]>44 else H[0]+12,H[1],H[2])]
            if 'oh' in L: [s.nota('oh',B,C,x,78*g*L['oh'],.03,1.02) for x in (H[2],H[3],H[4])]
            if 'rem' in L: [s.nota('v2',B+j*.25,.22,H[[4,3,2,3][j%4]]+12,(82 if j*.25/E in gs else 64)*g*L['rem'],.004) for j in range(u*2)]
            if 'fin' in L and i==n-1: [s.nota('ta',B+C-1+j*.25,.2,(50,47,43,38)[j],(84+j*9)*g*L['fin'],.003) for j in range(4)]
            if 'golpe' in L and i==0: s.nota('b',B,2,49,80*g*L['golpe']); s.nota('ta',B,1,33,122*g*L['golpe'])
        if m:
            for l in lead: # (instrumento, transporte, fuerza[, adornos])
                k,tr,v=l[:3]; orn=l[3] if len(l)>3 else (.45 if k in('vi','v2','fl') else 0)
                if tr=='abajo':
                    for i,Bm in enumerate(m):
                        H=[x%12 for x in raiz(ac[i])]
                        for o,d,nn in Bm:
                            q=p(nn)-3
                            while q%12 not in H: q-=1
                            s.nota(k,b0+i*C+o*E,d*E,q,v*g)
                else: tema(s,k,m,b0,C,v*g,tr,E,.93 if k in('vi','v2','ac') else .98,orn)
        s.b+=len(ac)*C; s.fin=s.b; return s
    def lazo(s,kbps=112):
        s.b0=0
        if os.environ.get('MIDE'): return s.mide([(s.b*i/6,s.b*(i+1)/6) for i in range(6)])
        L=int(round(s.seg(s.b)*44100))
        for b,q in s.tempos: s.t.append((b,0,mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(q))))
        s.t.sort(key=lambda x:(round(x[0]*PPQ),x[1])); m=mido.MidiFile(ticks_per_beat=PPQ); tr=mido.MidiTrack(); m.tracks.append(tr); u=0
        for b,_,g in s.t: k=round(b*PPQ); tr.append(g.copy(time=k-u)); u=k
        f='/tmp/'+s.nom; m.save(f+'.mid')
        subprocess.run(['fluidsynth','-ni','-q','-g','.5','-r','44100','-o','synth.reverb.active=1','-o','synth.reverb.room-size=.62','-o','synth.reverb.level=.48','-o','synth.reverb.damp=0.35','-o','synth.reverb.width=0.9','-o','synth.polyphony=512','-O','float','-T','wav','-F',f+'.wav',SF,f+'.mid'],check=True)
        r=subprocess.run(['ffmpeg','-v','error','-i',f+'.wav','-f','f32le','-ac','2','-'],capture_output=True).stdout; x=np.frombuffer(r,np.float32).reshape(-1,2)
        y=np.zeros((L,2),np.float32); y+=np.pad(x[:L],((0,max(0,L-len(x))),(0,0))); c=x[L:L+int(5*44100)]; y[:len(c)]+=c[:L] # la cola se suma al comienzo
        def ff(z,af):
            q=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','44100','-ac','2','-i','-','-af',af,'-f','f32le','-'],input=z.astype(np.float32).tobytes(),capture_output=True); return np.frombuffer(q.stdout,np.float32).reshape(-1,2),q.stderr.decode()
        z=np.vstack([y,y,y]); z=z*(.5/np.abs(z).max()); b='highpass=f=28,acompressor=threshold=-14dB:ratio=1.6:attack=30:release=260'
        _,e=ff(z,b+',ebur128=framelog=quiet'); I=float(e.split('I:')[-1].split('LUFS')[0]); w,_=ff(z,b+f',volume={s.lufs-I}dB,alimiter=limit=0.8:attack=4:release=80:level=false')
        k=int(PRE*44100); w=w[L-k:2*L+k]; w.astype(np.float32).tofile(f+'.raw')
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','2','-i',f+'.raw','-b:a',f'{kbps}k',f'{OUT}/{s.nom}.mp3'],check=True); os.remove(f+'.raw'); os.remove(f+'.wav')
        J=np.abs(np.diff(np.vstack([w[k+L-2:k+L],w[k:k+2]]),axis=0)).max(); print(f"{s.nom:9} {L/44100:7.4f}s  {os.path.getsize(f'{OUT}/{s.nom}.mp3')//1024}KB  pico {np.abs(w).max():.2f} costura {J:.4f}"); s.dur=L/44100
# ---------- melodías ----------
A7='Dm Gm F C Bb Dm C Dm'; B7='Bb F C Dm Bb Gm A A'
MB7=mel('D5:3 F5:2 Bb5:2 | A5:3 G5:2 F5:2 | E5:2 F5:1 G5:2 C5:2 | D5:3 A4:4 | D5:3 F5:2 Bb5:2 | Bb5:2 A5:1 G5:2 D5:2 | E5:2 F5:1 G5:2 E5:2 | C#5:3 A4:4')
CA='Am G Am Em F C E Am'; MCA=mel('A4:2 C5:1 B4:1 A4:2 E5:2 | D5:2 B4:1 C5:1 D5:2 G4:2 | C5:2 B4:1 A4:1 E5:2 A5:2 | G5:1 F#5:1 E5:2 B4:4 | A5:2 G5:1 F5:1 C5:2 F5:2 | E5:2 D5:1 C5:1 G4:2 C5:2 | D5:1 C5:1 B4:1 G#4:1 B4:2 E5:2 | A4:6 r:2')
CB='C G Am Em F C Dm E'; MCB=mel('E5:3 D5:1 C5:2 G5:2 | D5:3 E5:1 D5:2 B4:2 | C5:3 D5:1 E5:2 A5:2 | B5:2 A5:1 G5:1 E5:4 | A5:3 G5:1 F5:2 C5:2 | G5:3 F5:1 E5:2 C5:2 | F5:2 E5:1 D5:1 A4:2 D5:2 | E5:2 B4:1 C5:1 B4:2 G#4:2')
MVA=pasos('A4 . C5 F5 . E5 | G5 . E5 C5 . . | F5 . E5 D5 . A4 | Bb4 . D5 F5 . . | A5 . G5 F5 . C5 | E5 . D5 C5 . G4 | Bb4 . D5 F5 E5 D5 | C5 . . . . .',6)
MVB=pasos('D5 . F5 A5 . G5 | E5 . C5 A4 . . | D5 . F5 Bb5 . A5 | A5 . F5 C5 . . | Bb4 . D5 G5 . F5 | F5 . D5 A4 . . | G4 . C5 E5 . D5 | C5 . . G5 . E5',6)
MLA=pasos('A4 . . E4 . A4 | B4 . . G4 . . | C5 . . B4 . A4 | G4 . . E4 . . | A4 . . C5 . D5 | D5 . B4 G4 . . | A4 . C5 F5 . E5 | E5 . . . . .',6)
MLB=pasos('E5 . . G5 . E5 | D5 . . B4 . . | C5 . . E5 . C5 | A4 . . F4 . . | E5 . . G5 . A5 | G5 . D5 B4 . . | B4 . E5 G#5 . B4 | A4 . . . . .',6)
NA='Dm Eb Dm A Gm Dm Eb A'; MN=mel('A4:6 D5:2 | Eb5:5 D5:1 Bb4:2 | A4:3 F4:1 D4:4 | E4:4 C#4:4 | G4:4 Bb4:2 D5:2 | F5:3 E5:1 D5:4 | Eb5:4 G5:2 Eb5:2 | C#5:4 A4:4')
EA='Em Em D Em C G Am B'; MEA=mel('E5:1 F#5:1 G5:1 B5:3 A5:2 | G5:1 F#5:1 E5:1 B4:3 E5:2 | F#5:1 E5:1 D5:1 A5:3 F#5:2 | G5:1 F#5:1 D5:1 E5:5 | E5:1 G5:1 C6:1 B5:3 G5:2 | D5:1 G5:1 B5:1 A5:3 G5:2 | C5:1 E5:1 A5:1 G5:3 E5:2 | F#5:2 G5:1 F#5:3 D#5:1 B4:1')
EB='Am Em B Em C G Am B'; MEB=mel('A5:3 G5:3 E5:2 | G5:3 F#5:3 E5:2 | F#5:3 A5:3 F#5:2 | G5:3 E5:5 | C6:3 B5:3 G5:2 | B5:3 A5:3 G5:2 | E5:3 G5:3 A5:2 | B5:3 A5:3 F#5:2')
JA='Dm Dm Eb Dm Gm Bb Eb A'; MJ=mel('D5:3 Eb5:3 D5:2 A4:2 | D5:3 F5:3 Eb5:2 D5:2 | G5:3 F5:3 Eb5:2 Bb4:2 | A5:3 F5:3 D5:4 | Bb5:3 A5:3 G5:2 D5:2 | F5:3 D5:3 Bb4:2 F5:2 | G5:3 Bb5:3 G5:2 Eb5:2 | E5:3 C#5:3 A4:4')
JB='Bb C Dm Dm Gm Eb A A'; MJB=mel('F5:3 D5:3 Bb4:2 D5:2 | G5:3 E5:3 C5:2 E5:2 | A5:3 F5:3 D5:2 F5:2 | A5:6 F5:4 | Bb5:3 G5:3 D5:2 G5:2 | Bb5:3 G5:3 Eb5:2 G5:2 | A5:3 E5:3 C#5:2 E5:2 | A5:3 G5:3 E5:2 C#5:2')
SA='Am E Am Am Dm Am E Am'; MSA=mel('E5:3 D#5:1 E5:2 | F5:1 E5:3 G#4:2 | A4:2 C5:2 E5:2 | A5:6 | F5:3 E5:1 D5:2 | E5:2 C5:2 A4:2 | B4:2 G#4:1 B4:1 D5:2 | C5:2 A4:4')
SB='F C Dm Am F E Am E'; MSB=mel('A5:4 G5:2 | G5:3 E5:1 C5:2 | F5:4 E5:2 | E5:3 C5:1 A4:2 | C5:2 F5:2 A5:2 | G#5:3 F5:1 E5:2 | A5:2 E5:2 C5:2 | B4:2 G#4:2 E4:2')
WA='Dm Dm C Dm Dm F C Dm'; MW=mel('D5:1 D5:1 F5:1 E5:1 D5:1 C5:1 | D5:3 A4:3 | C5:1 C5:1 E5:1 D5:1 C5:1 G4:1 | A4:3 D5:3 | D5:1 D5:1 F5:1 E5:1 D5:1 F5:1 | A5:3 F5:3 | G5:1 F5:1 E5:1 C5:1 D5:1 E5:1 | D5:6')
def nums(L):
    R=[]; nn='C C# D Eb E F F# G G# A Bb B'.split()
    for i in range(0,len(L),8):
        B=[]
        for j,x in enumerate(L[i:i+8]):
            if x: B.append([j,1,nn[x%12]+str(x//12-1)])
            elif B: B[-1][1]+=1
        R.append([tuple(x) for x in B])
    return R
LA='Dm Bb F C Gm Bb A A'; MAL=nums([69,0,74,0,0,76,77,0,77,0,74,0,0,0,70,0,72,0,77,0,0,79,81,0,79,0,76,0,0,0,72,0,82,0,81,0,79,0,77,0,77,0,74,0,70,0,74,0,76,0,0,0,74,0,0,0,73,0,0,0,69,0,0,0])
LB='Dm C Bb F Gm Dm A Dm'; MAB=mel('D5:3 E5:1 F5:2 A5:2 | G5:3 F5:1 E5:2 C5:2 | D5:3 F5:1 Bb5:4 | A5:4 F5:2 C5:2 | Bb5:3 A5:1 G5:2 D5:2 | A5:3 G5:1 F5:2 D5:2 | E5:2 F5:1 E5:1 C#5:2 A4:2 | D5:8')
# ---------- temas ----------
def menu():
    P=Tema('menu',124,(3,2,2),'vi v2 la du dr cb vo ta fl ce oh',-18.5)
    P.sec('Dm Dm C Dm',la=1,dr=1)
    P.sec(A7,T7,[('fl',0,84)],la=1,dr=1,cel=.8,tas=.8)
    P.sec(A7,T7,[('vi',0,92)],la=1,dr=1,cb=.8,cel=.9,tas=1,pan=.45)
    P.sec(B7,MB7,[('vi',0,98),('v2','abajo',74),('fl',0,70)],la=1,du=.75,cb=.9,cel=1,ta=.6,pan=.6,oh=.7)
    P.sec(A7,T7,[('vi',0,106),('v2',-12,84),('oh',0,92)],la=1,du=.9,dr=1,cb=1,ce=.9,ta=.8,pan=.8,vol=.85,golpe=.7)
    P.sec('Bb C Dm Dm',mel('D5:3 F5:2 D5:2 | E5:3 C5:4 | D5:7 | r:7'),[('fl',0,78)],la=1,dr=1,cel=.8)
    P.lazo()
def city():
    P=Tema('city',116,(2,2,2,2),'vi v2 la du cb ta fl ce ac fa',-21)
    P.cc('la',0,7,70)
    P.sec('Am G Am Em',la=1,cbl=.7,tas=.6)
    P.sec(CA,MCA,[('ac',0,96)],la=1,cb=.6,tas=.8,pan=.35)
    P.sec(CA,MCA,[('vi',0,86),('fa',-24,58)],la=1,cb=.75,tas=.9,pan=.5,con=.6)
    P.sec(CB,MCB,[('fl',0,86),('ac','abajo',60)],la=1,cb=.75,cel=.8,tas=.9,pan=.5,con=.6)
    P.sec(CA,MCA,[('vi',0,92),('ac','abajo',66)],la=1,du=.6,cb=.8,ce=.6,tas=1,pan=.6,con=.7,palmas=.5)
    P.sec(CB,MCB,[('ac',0,94)],la=1,cbl=.8,tas=.7)
    P.lazo()
def aldea():
    P=Tema('aldea',104,(2,2,2),'vi la du cb ta fl ce ac oh fa',-21.5)
    P.cc('la',0,7,72)
    P.sec('F Bb F C',la=1,cbl=.6)
    P.sec('F C Dm Bb F C Bb C',MVA,[('fl',0,80)],la=1,cbl=.7,tas=.5)
    P.sec('F C Dm Bb F C Bb C',MVA,[('vi',-12,84,.3),('fl',0,50,.2)],la=1,cbl=.8,cel=.7,tas=.6)
    P.sec('Dm Am Bb F Gm Dm C C',MVB,[('vi',0,82),('fa',-12,62)],la=1,du=.45,cb=.6,cel=.8,tas=.7,pan=.3)
    P.sec('F C Dm Bb F C Bb C',MVA,[('ac',0,92),('fl',12,54,.3)],la=1,cb=.6,cel=.7,tas=.7,pan=.35,oh=.5)
    P.lazo()
def campo():
    P=Tema('campo',112,(3,2,2),'vi la du dr cb ta fl ce ob',-21)
    P.sec('Dm Dm',la=1,dr=1)
    P.sec(A7,T7[:4]+T7[4:],[('fl',0,82)],la=1,dr=1,tas=.9)
    P.sec(A7,T7,[('vi',-12,88)],la=1,dr=1,tas=1,cel=.7)
    P.sec(B7,MB7,[('ob',0,80)],la=1,cbl=.7,cel=.8,tas=.9,du=.4)
    P.sec(A7,T7,[('vi',0,82),('fl','abajo',58)],la=1,dr=1,cbl=.7,tas=1,pan=.3)
    P.sec('Dm C Dm Dm',la=1,dr=1,tas=.6)
    P.lazo()
def clan():
    P=Tema('clan',148,(3,3),'vi la dr cb vo ta fl ce ga',-20,tono=7)
    a='Am G Am Em Am G F E'; b='C G Am F C G E Am'
    for v in('dr','ga'): P.cc(v,0,7,54)
    P.sec('Am Am Am Am',ta=.65,dr=1,ga=.8,vol=.6)
    P.sec(a,MLA,[('vo',-12,104)],ta=.7,dr=1,ga=.8,la=.8,con=.6)
    P.sec(a,MLA,[('vo',-12,108),('vi',0,84)],ta=.8,dr=1,ga=.8,la=.9,cb=.7,con=.7)
    P.sec(b,MLB,[('vi',0,92),('ce',-12,86)],ta=.8,dr=1,la=1,cb=.8,vol=.75,con=.8,palmas=.6)
    P.sec('Am Am Am Am',ta=.8,dr=1,ga=.9,con=.8,vo=.7)
    P.sec(b,MLB,[('fl',0,84),('vo',-12,96)],ta=.7,dr=1,la=.9,cb=.7,con=.6)
    P.sec(a,MLA,[('vo',-12,110),('vi','abajo',76)],ta=.85,dr=1,ga=.8,la=1,cb=.8,con=.8,palmas=.6)
    P.lazo()
def night():
    P=Tema('night',66,(2,2,2,2),'vi la du dr cb ob ce oh ta',-24)
    P.sec('Dm Dm',gota=.8,dr=.8)
    P.sec(NA,MN,[('ob',0,74)],gota=.85,dr=.7,cbl=.5)
    P.sec(NA,MN,[('ce',-12,88)],gota=.85,cbl=.6,oh=.55)
    P.lazo()
def fight():
    P=Tema('fight',186,(3,2,2),'vi v2 la du dr cb vo ta ce oh',-17.5)
    P.sec(A7,T7,[('vi',0,104)],ras=1,cb=1,ce=1,ta=1,dr=1,golpe=.9)
    P.sec(A7,T7,[('vi',0,104),('v2','abajo',84)],ras=1,du=1,cb=1,ce=1,ta=1,pan=1,con=1,dr=1)
    P.sec(B7,MB7,[('vi',0,106),('v2',-12,88)],ras=.9,du=.9,cb=1,ce=1,ta=1,pan=1,con=1,vol=1,fin=1)
    P.sec(A7,T7,[('vi',0,106),('v2','abajo',84)],ras=1,du=1,cb=1,ce=1,ta=1,pan=1,con=1,vo=1,dr=1,golpe=.8)
    P.sec('Dm Dm C Dm',ta=1,con=1,pan=.9,cb=.8,ras=.7,dr=1)
    P.sec(B7,MB7,[('v2',0,98)],ras=.9,cb=1,ce=.9,ta=.9,pan=.9,oh=.9,fin=1)
    P.sec(A7,T7,[('vi',0,110),('vi',-12,80,0)],ras=1,du=.9,cb=1,ce=1,ta=1,pan=1,con=1,vo=1,rem=1,dr=1,golpe=.9)
    P.lazo(128)
def fight2():
    P=Tema('fight2',172,(3,3,2),'vi v2 la du dr cb vo ta ce fl',-17.5,tono=2)
    P.sec(EA,MEA,[('vi',0,102)],ras=1,cb=1,ce=1,ta=1,palmas=.7,golpe=.9)
    P.sec(EA,MEA,[('vi',0,104),('fl',0,86)],ras=1,du=.9,cb=1,ce=1,ta=1,pan=1,con=1,palmas=.7)
    P.sec(EB,MEB,[('vi',0,106),('v2','abajo',88)],ras=.9,cb=1,ce=1,ta=1,pan=.9,con=1,vol=1,fin=1)
    P.sec('Em Em D Em',ta=1,con=1,pan=1,palmas=.9,vo=.9,cb=.9,dr=1)
    P.sec(EA,MEA,[('v2',-12,104),('fl',0,82)],ras=1,du=.8,cb=1,ta=.95,pan=.9,con=1)
    P.sec(EB,MEB,[('vi',0,108),('v2','abajo',88)],ras=1,du=.9,cb=1,ce=1,ta=1,pan=1,con=1,vo=1,fin=1)
    P.lazo(128)
def boss():
    P=Tema('boss',176,(3,3,2,2),'vi v2 la du dr cb vo ta ce st oh',-17)
    P.sec('Dm Dm Eb Dm',ta=1,cb=1,ce=1,vo=1,dr=1,golpe=1)
    P.sec(JA,MJ,[('vi',0,104)],ras=1,cb=1,ce=1,ta=1,con=1,vol=.8,dr=1)
    P.sec(JA,MJ,[('vi',0,106),('vo',-12,108)],ras=1,du=1,cb=1,ce=1,ta=1,pan=1,con=1,st=.9)
    P.sec(JB,MJB,[('vi',0,108),('v2',-12,92),('oh',0,96)],ras=1,cb=1,ce=1,ta=1,pan=1,con=1,st=1,vol=.9,fin=1)
    P.sec('Dm Eb Dm A',ta=1,cb=1,vo=1,rem=1,pan=.8,dr=1,golpe=.9)
    P.sec(JA,MJ,[('vi',0,110),('vo',-12,110),('ce',-12,96)],ras=1,du=1,cb=1,rem=.9,ta=1,pan=1,con=1,st=1,fin=1)
    P.lazo(128)
def sangre():
    P=Tema('sangre',196,(2,2,2),'vi v2 la du cb vo ta ce oh sh st',-17.5)
    P.sec('Am E Am E',du=1,cb=.9,oh=.9,golpe=.8)
    P.sec(SA,MSA,[('vi',0,102)],ras=.9,du=.9,cb=1,ce=.9,ta=.75,golpe=.6)
    P.sec(SA,MSA,[('vi',0,102),('oh',0,104)],ras=1,du=1,cb=1,ce=1,ta=.85,pan=.8)
    P.sec(SB,MSB,[('sh',0,84),('v2','abajo',92)],ras=.9,cb=1,ce=1,ta=.9,pan=.9,st=1,oh=.8,fin=1)
    P.sec(SA,MSA,[('v2',-12,104),('vi',0,96)],ras=1,du=1,cb=1,ce=1,ta=1,pan=1,con=.8,vol=.9)
    P.sec('Am E Am E',du=1,cb=1,ce=1,ta=.9,vo=.9)
    P.sec(SB,MSB,[('vi',0,108),('oh',0,104)],ras=1,du=.9,cb=1,ce=1,ta=1,pan=1,st=1,rem=.8)
    P.sec(SA,MSA,[('vi',0,110),('v2','abajo',92),('oh',0,100)],ras=1,du=1,cb=1,ce=1,ta=1,pan=1,con=.8,vol=.9,fin=1)
    P.lazo(128)
def lobo():
    P=Tema('lobo',222,(3,3),'vi v2 la dr cb vo ta ce ga',-17)
    P.sec('Dm Dm Dm Dm',ta=1.05,con=1,vo=1,dr=1,ga=1,golpe=1)
    P.sec(WA,MW,[('vi',-12,108),('ce',-24,104)],ta=1.05,con=1,cb=1,dr=1,ga=1)
    P.sec(WA,MW,[('vi',0,106),('vo',-12,112)],ta=1.05,con=1,cb=1,ras=1,dr=1,ga=1,pan=.8,fin=1)
    P.sec('Bb C Dm Dm Bb C A A',ta=1.05,vol=1.1,cb=1,ce=1,rem=1,con=1,pan=.9)
    P.sec(WA,MW,[('vi',0,110),('v2',-12,100),('vo',-12,112)],ta=1.05,con=1,cb=1,ras=1,dr=1,ga=1,pan=1,rem=.7,fin=1)
    P.sec('Dm Dm Dm Dm',ta=1.05,con=1,palmas=1,dr=1,ga=1)
    P.sec(WA,MW,[('vo',-12,114),('ce',-24,108)],ta=1.05,con=1,cb=1,dr=1,palmas=.9,fin=1)
    P.lazo(128)
def alarion():
    P=Tema('alarion',138,(3,3,2),'vi v2 la du dr cb vo ta ce oh st',-17)
    P.sec('Dm Dm C Dm',ta=.95,cb=1,ce=1,vol=1,dr=1,golpe=1)
    P.sec(LA,MAL,[('ce',-12,108),('vo',-12,96)],ras=.8,cb=1,ta=.95,dr=.8)
    P.sec(LA,MAL,[('vi',0,106),('ce',-12,96)],ras=1,du=.8,cb=1,ta=1,pan=.8,vol=.9,st=.9)
    P.sec(LB,MAB,[('vi',0,108),('v2','abajo',90),('oh',0,96)],ras=1,cb=1,ce=1,ta=1,pan=.9,con=.9,st=1,vol=.9,fin=1)
    P.sec(LA,MAL,[('vi',0,110),('vo',-12,112),('ce',-12,98)],ras=1,du=.9,cb=1,ta=1,pan=1,con=1,st=1,rem=.7,golpe=1,fin=1)
    P.lazo(128)
T=['menu','city','aldea','campo','clan','night','fight','fight2','boss','sangre','lobo','alarion']
def choques(): # notas largas de la melodía que raspan con el acorde
    for nom,ac,m in(('A7',A7,T7),('B7',B7,MB7),('CA',CA,MCA),('CB',CB,MCB),('VA','F C Dm Bb F C Bb C',MVA),('VB','Dm Am Bb F Gm Dm C C',MVB),('LA','Am G Am Em Am G F E',MLA),('LB','C G Am F C G E Am',MLB),('N',NA,MN),('EA',EA,MEA),('EB',EB,MEB),('J',JA,MJ),('JB',JB,MJB),('SA',SA,MSA),('SB',SB,MSB),('W',WA,MW),('AL',LA,MAL),('AB',LB,MAB)):
        assert len(ac.split())==len(m),(nom,len(m)); tot={sum(1 for _ in b) and max(o+d for o,d,_ in b) for b in m}
        print(nom,tot,[(i+1,c,n) for i,(c,b) in enumerate(zip(ac.split(),m)) for o,d,n in b if d>=2 and p(n)%12 not in [x%12 for x in raiz(c)] and any((p(n)-x)%12 in(1,11) for x in raiz(c))])
if __name__=='__main__':
    if sys.argv[1:]==['choques']: choques()
    else:
        for f in sys.argv[1:] or T: globals()[f]()
