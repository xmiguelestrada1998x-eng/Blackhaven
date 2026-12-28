import mido,random,subprocess,sys,os,math,wave,numpy as np
random.seed(7); PPQ=480; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def p(s):
    if isinstance(s,int): return s
    a=1; k=N[s[0]]
    if s[1]=='#': k+=1; a=2
    elif s[1]=='b': k-=1; a=2
    return 12*(int(s[a:])+1)+k
class Pieza:
    def __init__(s,nom): s.nom=nom; s.t=[]; s.ch={}; s.n=0; s.yun=[]; s.tempos=[]; s.fin=0
    def inst(s,k,prog,vol=100,pan=64,rev=60,cho=0,bat=False):
        c=9 if bat else [i for i in range(16) if i!=9][s.n]; s.n+=0 if bat else 1; s.ch[k]=c
        s.t.append((0,0,mido.Message('program_change',channel=c,program=prog)))
        for cc,v in((7,vol),(10,pan),(91,rev),(93,cho),(11,110)): s.t.append((0,1,mido.Message('control_change',channel=c,control=cc,value=v)))
    def nota(s,k,b,d,n,v=80,hum=.012,leg=.96):
        n=p(n); v=max(1,min(127,int(v+random.uniform(-5,5)))); b=max(0,b+random.uniform(-hum,hum)); c=s.ch[k]
        s.t.append((b,3,mido.Message('note_on',channel=c,note=n,velocity=v))); s.t.append((b+d*leg,2,mido.Message('note_off',channel=c,note=n))); s.fin=max(s.fin,b+d)
    def cc(s,k,b,c,v): s.t.append((max(0,b),1,mido.Message('control_change',channel=s.ch[k],control=c,value=int(max(0,min(127,v))))))
    def onda(s,k,b0,b1,a,z):
        m=max(2,int((b1-b0)*4))
        for i in range(m+1): s.cc(k,b0+(b1-b0)*i/m,11,a+(z-a)*i/m)
    def tempo(s,b,bpm): s.tempos.append((b,bpm))
    def seg(s,b):
        t=0; L=sorted(s.tempos)
        for i,(x,q) in enumerate(L):
            y=L[i+1][0] if i+1<len(L) else 1e9
            if b>x: t+=(min(b,y)-x)*60/q
        return t
    def yunque(s,b,v=1,f=1): s.yun.append((b,v,f))
    def mide(s,cortes):
        out={}
        for k,c in s.ch.items():
            t=s.t; s.t=[x for x in t if x[2].is_meta or x[2].channel==c]; m=mido.MidiFile(ticks_per_beat=PPQ); tr=mido.MidiTrack(); m.tracks.append(tr); u=0
            for b,_,g in sorted(s.t,key=lambda x:(round(x[0]*PPQ),x[1])): q=round(b*PPQ); tr.append(g.copy(time=q-u)); u=q
            s.t=t; m.save('/tmp/st.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','.5','-r','22050','-O','float','-T','wav','-F','/tmp/st.wav',SF,'/tmp/st.mid'],check=True)
            r=subprocess.run(['ffmpeg','-v','error','-i','/tmp/st.wav','-af','highpass=f=90','-f','f32le','-ac','1','-'],capture_output=True).stdout; x=np.frombuffer(r,np.float32); L=[]
            for a,b in cortes: q=x[int(s.seg(a)*22050):int(s.seg(b)*22050)]; L.append('%5.0f'%(20*np.log10(np.sqrt((q**2).mean())+1e-9)) if len(q) else '-')
            out[k]=' '.join(L)
        print(s.nom,cortes); [print('   ',k,v) for k,v in out.items()]
    def hace(s,gan=.55,cola=3.2,room=.75,lev=.55):
        for b,q in s.tempos: s.t.append((b,0,mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(q))))
        if os.environ.get('MIDE'): b=s.tempos[-1][0]; c=(s.fin-b)/3; return s.mide([(0,b*.6),(b*.6,b)]+[(b+i*c,b+(i+1)*c) for i in range(3)])
        s.t.sort(key=lambda x:(round(x[0]*PPQ),x[1])); m=mido.MidiFile(ticks_per_beat=PPQ); tr=mido.MidiTrack(); m.tracks.append(tr); u=0
        for b,_,g in s.t: k=round(b*PPQ); tr.append(g.copy(time=k-u)); u=k
        m.save(s.nom+'.mid')
        subprocess.run(['fluidsynth','-ni','-q','-g',str(gan),'-r','44100','-o','synth.reverb.active=1','-o',f'synth.reverb.room-size={room}','-o',f'synth.reverb.level={lev}','-o','synth.reverb.damp=0.35','-o','synth.reverb.width=0.9','-o','synth.polyphony=512','-O','float','-T','wav','-F',s.nom+'_a.wav',SF,s.nom+'.mid'],check=True)
        r=subprocess.run(['ffmpeg','-v','error','-i',s.nom+'_a.wav','-f','f32le','-ac','2','-'],capture_output=True).stdout; x=np.frombuffer(r,np.float32).reshape(-1,2).copy(); D=int((s.seg(s.fin)+cola)*44100)
        if len(x)<D: x=np.vstack([x,np.zeros((D-len(x),2),np.float32)])
        x=x[:D]
        if s.yun:
            y=np.zeros_like(x)
            for b,v,f in s.yun:
                L=int(1.6*44100); t=np.arange(L)/44100; w=sum(a*np.exp(-t*q)*np.sin(2*math.pi*h*f*t+i) for i,(h,a,q) in enumerate([(742,.5,5),(1187,.8,4),(1963,.6,6),(2741,.5,8),(3877,.35,11),(5210,.2,16)])); w+=np.random.randn(L)*np.exp(-t*160)*.8; w+=np.exp(-t*26)*np.sin(2*math.pi*150*t)*.9
                i=int(s.seg(b)*44100); e=min(len(y),i+L); q=.5+.12*(1 if f>1 else -1); y[i:e,0]+=w[:e-i]*v*.13*(1-q)*2; y[i:e,1]+=w[:e-i]*v*.13*q*2
            for dl,g in((1801,.32),(3307,.25),(5903,.2),(9001,.14),(14033,.09)): z=np.zeros_like(y); z[dl:]=y[:-dl]*g; x+=z[:,::-1]
            x+=y
        k=int(cola*.8*44100); x[-k:]*=np.linspace(1,0,k)[:,None]**1.5
        pk=np.abs(x).max(); print(s.nom,round(len(x)/44100,1),'s pico',round(float(pk),2)); x*=.8/pk
        x.astype(np.float32).tofile(s.nom+'.raw')
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','2','-i',s.nom+'.raw','-af',filtro(s.nom+'.raw'),'-ar','44100','-b:a','192k',s.nom+'.mp3'],check=True); os.remove(s.nom+'.raw'); os.remove(s.nom+'_a.wav')
def filtro(f):
    b='highpass=f=28,acompressor=threshold=-14dB:ratio=1.6:attack=30:release=260'
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','44100','-ac','2','-i',f,'-af',b+',ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
    I=float(r.split('I:')[-1].split('LUFS')[0]); return b+f',volume={-15.5-I}dB,alimiter=limit=0.84:attack=4:release=80:level=false'
# el mismo tema en todos: (inicio, duración, nota) por compás
T4=[[(0,1.5,'D5'),(1.5,.5,'E5'),(2,1,'F5'),(3,1,'A5')],[(0,1.5,'G5'),(1.5,.5,'F5'),(2,2,'D5')],[(0,1.5,'C5'),(1.5,.5,'D5'),(2,1,'F5'),(3,1,'C5')],[(0,3.6,'E5')],[(0,1.5,'D5'),(1.5,.5,'E5'),(2,1,'F5'),(3,1,'Bb5')],[(0,1.5,'A5'),(1.5,.5,'G5'),(2,2,'F5')],[(0,1,'E5'),(1,.5,'F5'),(1.5,.5,'E5'),(2,1,'C#5'),(3,1,'A4')],[(0,3.7,'D5')]]
T3=[[(0,1,'D5'),(1,1,'F5'),(2,1,'A5')],[(0,1.5,'G5'),(1.5,.5,'F5'),(2,1,'D5')],[(0,1,'C5'),(1,1,'F5'),(2,1,'C5')],[(0,2.8,'E5')],[(0,1,'D5'),(1,1,'F5'),(2,1,'Bb5')],[(0,1.5,'A5'),(1.5,.5,'G5'),(2,1,'F5')],[(0,1,'E5'),(1,.5,'F5'),(1.5,.5,'E5'),(2,1,'C#5')],[(0,2.8,'D5')]]
# 7/8 en corcheas (3+2+2)
T7=[[(0,3,'D5'),(3,2,'F5'),(5,2,'A5')],[(0,2,'G5'),(2,1,'A5'),(3,2,'F5'),(5,2,'D5')],[(0,3,'C5'),(3,2,'F5'),(5,2,'C5')],[(0,2,'E5'),(2,1,'F5'),(3,4,'E5')],[(0,3,'D5'),(3,2,'F5'),(5,2,'Bb5')],[(0,2,'A5'),(2,1,'Bb5'),(3,2,'A5'),(5,2,'F5')],[(0,2,'E5'),(2,1,'F5'),(3,2,'E5'),(5,2,'C5')],[(0,3,'D5'),(3,4,'D5')]]
def tema(P,k,T,b0,comp,v=85,tr=0,esc=1,leg=.97,orn=0,des=0):
    for i,B in enumerate(T):
        for (o,d,n) in B:
            q=p(n)+tr; b=b0+i*comp+o*esc
            if orn and d*esc>=1 and random.random()<orn: P.nota(k,b-.09,.09,q+(1 if (q%12) in(4,9,2) else 2),v-14,0)
            P.nota(k,b+des,d*esc,q,v+(6 if o==0 else 0),leg=leg)
def tuti(P,ks,b0,b1,f):
    for k in ks: f(P,k,b0,b1)
AC=['Dm','Bb','F','C','Gm','Dm/F','A','Dm']
CH={'Dm':['D2','A2','D3','F3','A3','E4'],'Bb':['Bb1','F2','D3','F3','A3','D4'],'F':['F2','C3','F3','A3','C4','G4'],'C':['E2','C3','G3','C4','D4','G4'],'Gm':['G1','D2','Bb2','D3','F3','Bb3'],'Dm/F':['F1','D2','A2','D3','F3','A3'],'A':['A1','E2','A2','C#3','G3','A3'],'A7':['A1','E2','A2','C#3','G3','C#4'],'Eb':['Eb2','Bb2','Eb3','G3','Bb3','D4']}

def teatro():
    P=Pieza('1_teatro_melancolico'); P.inst('pi',0,112,60,75); P.inst('ce',42,104,76,80); P.inst('vz',53,98,58,100); P.inst('st',48,78,64,90); P.inst('ba',33,96,64,18); P.inst('vi',40,122,42,60); P.inst('v2',48,118,86,50); P.inst('b',0,96,64,35,bat=True); P.inst('ch',52,84,64,95)
    P.tempo(0,69); b=0
    for i,c in enumerate(['Dm','Bb']+AC): # dos compases de piano solo y el tema
        C=CH[c]
        for j,q in enumerate([0,1,2,3,4,5,4,3]): P.nota('pi',i*4+j*.5,3.2 if j==0 else 1.4,p(C[q])+(12 if j else 0),62-(j%2)*8+(8 if j==0 else 0),.02,1)
        P.nota('pi',i*4,3.8,C[0],56)
        if i>1:
            for q in (2,3,4): P.nota('st',i*4,4,p(C[q])+12,40,.03,1.02)
    for x,y in ((3.2,'A5'),(7,'F5'),(7.5,'E5')): P.nota('pi',x,1,y,58)
    tema(P,'ce',T4,8,4,88,-12)
    for i in range(8): P.onda('ce',8+i*4,10+i*4,84,118); P.onda('ce',10+i*4,12+i*4,118,86)
    tema(P,'vz',T4[4:],24,4,78,0); P.nota('vz',20,3.8,'G4',64)
    P.tempo(36,60); P.tempo(39,48); b=40; P.tempo(b,146)
    # la pelea
    for r in range(3):
        for i,c in enumerate(AC):
            C=CH[c]; B=b+r*32+i*4; R=p(C[0]); R+=12 if R<30 else 0; tr=[p(x)%12 for x in C[2:5]]
            for j in range(8): P.nota('ba',B+j*.5,.44,R+(12 if j in(3,6) else 7 if j==7 else 0),100 if j%4==0 else 84,.006)
            if r:
                esc=[p(C[2])+24,p(C[3])+24,p(C[4])+24,p(C[3])+24]
                for j in range(16): P.nota('v2' if r==1 else 'vi',B+j*.25,.22,esc[[0,1,2,1,0,2,1,2][j%8]]+(12 if r==2 and j%8==5 else 0),84 if j%4==0 else 66,.004); 
                if r==2:
                    for j in range(16): P.nota('v2',B+j*.25,.22,esc[[2,1,0,1][j%4]]-12,72,.004)
            for q in ([0,1.5,3] if r<2 else [0,.75,1.5,2.5,3]): 
                for n in C[2:5]: P.nota('pi',B+q,.6,p(n)+12,92 if q==0 else 78,.006)
                P.nota('pi',B+q,.6,R,90)
            for n in C[2:5]: P.nota('st',B,4,p(n)+12,58,.02,1.02)
            for q in ([0,1.5,2.5] if i%2==0 else [0,.75,2.25,2.5]): P.nota('b',B+q,.2,36,104)
            for q in (1,3): P.nota('b',B+q,.2,38,100)
            for j in range(8): P.nota('b',B+j*.5,.2,42 if r<2 else 51,70 if j%2==0 else 48)
            if i==0: P.nota('b',B,2,49,98)
            if i==7:
                for j in range(6): P.nota('b',B+2.5+j*.25,.2,[38,38,48,47,45,43][j],84+j*5)
            if r==2:
                for n in C[2:5]: P.nota('ch',B,4,p(n)+12,84,.02,1.02)
        if r==0: tema(P,'pi',T4,b,4,88,12)
        else: tema(P,'vz',T4,b+r*32,4,104,0 if r==1 else 0); tema(P,'ce',T4,b+r*32,4,92,-12)
        if r==2: tema(P,'st',T4,b+64,4,104,12)
    e=b+96; P.nota('ba',e,3,'D2',110); [P.nota('pi',e,5,n,100) for n in('D2','D3','A3','D4','F4')]; P.nota('b',e,3,49,110); P.nota('b',e,.3,36,115); P.nota('vz',e,4.5,'D5',88); P.hace()

def folk():
    P=Pieza('2_folk_eslavo'); P.inst('vi',110,122,54,55); P.inst('v2',110,116,84,55); P.inst('la',24,82,40,40); P.inst('du',15,112,90,50); P.inst('dr',21,46,64,60); P.inst('cb',43,86,64,50); P.inst('vo',52,100,64,80); P.inst('ta',116,112,64,45); P.inst('b',0,100,64,40,bat=True); P.inst('fl',75,96,74,80); P.inst('ce',42,100,60,60)
    AK=['Dm','Gm','F','C','Bb','Dm','C','Dm']; C7=3.5; E=.5
    R={'Dm':('D3','A3','D4','F4','A4'),'Gm':('G2','D3','G3','Bb3','D4'),'F':('F2','C3','F3','A3','C4'),'C':('C3','G3','C4','E4','G4'),'Bb':('Bb2','F3','Bb3','D4','F4')}
    P.tempo(0,112); P.nota('dr',0,C7*10,'D3',56,0,1); P.nota('dr',0,C7*10,'A3',50,0,1)
    for i,c in enumerate(['Dm','Dm']+AK):
        for j,q in enumerate([0,2,3,1,4,2,3]): P.nota('la',i*C7+j*E,1.1,p(R[c][q]),90 if j in(0,3,5) else 62,.012,1)
        P.nota('la',i*C7,1.6,p(R[c][0])-12 if p(R[c][0])>45 else R[c][0],86)
        if i>1: P.nota('ta',i*C7,.6,38,66); P.nota('ta',i*C7+1.5,.4,45,44); P.nota('ta',i*C7+2.5,.4,45,50)
    tema(P,'fl',T7[:4],2*C7,C7,82,0,E); tema(P,'vi',T7[4:],6*C7,C7,84,-12,E,1,.6); tema(P,'fl',T7[4:],6*C7,C7,74,0,E)
    b=10*C7; P.tempo(b,186)
    for r in range(4):
        for i,c in enumerate(AK):
            B=b+(r*8+i)*C7; H=R[c]; bajo=p(H[0])-(12 if p(H[0])>45 else 0)
            for o,d in((0,1.4),(1.5,.9),(2.5,.9)): P.nota('cb',B+o,d,bajo if o!=1.5 else bajo+7,100 if o==0 else 84); P.nota('ce',B+o,d*.7,bajo+12,92 if o==0 else 74)
            for j in range(7):
                ac=j in(0,3,5); P.nota('la',B+j*E,.45,p(H[[0,2,3,1,3,2,4][j]]),100 if ac else 70)
                P.nota('la',B+j*E,.3,p(H[4 if ac else 3]),88 if ac else 48)
                if r: P.nota('du',B+j*E,.4,p(H[[4,3,2,4,3,4,2][j]])+12,84 if ac else 60); P.nota('du',B+j*E+.25,.2,p(H[[3,2,4,2,4,3,3][j]])+12,50)
            for o,v in((0,120),(1.5,92),(2.5,100)): P.nota('ta',B+o,.5,36 if o==0 else 43,v)
            if r:
                for j in range(7): P.nota('b',B+j*E,.2,54,84 if j in(0,3,5) else 46)
                P.nota('b',B+1,.2,64,80); P.nota('b',B+2,.2,63,70); P.nota('b',B+3,.2,64,84); P.nota('b',B+3.25,.2,63,64)
            if r>1:
                for n in (H[1],H[2],p(H[1])+12): P.nota('vo',B,.9 if i%2==0 else 3.3,p(n),104)
                if i%2==0: P.nota('vo',B+1.5,1.8,p(H[2])+(0),88)
                P.nota('ta',B+3.25,.2,50,96)
        for k,tr,v in(('vi',0,104),('v2',-12 if r%2==0 else -5,84)):
            if k=='v2' and r==0: continue
            if k=='v2' and tr==-5: # segunda voz, por debajo
                for i in range(8):
                    for (o,d,n) in T7[i]:
                        H=[p(x)%12 for x in R[AK[i]]]; q=p(n)-3
                        while q%12 not in H: q-=1
                        P.nota('v2',b+(r*8+i)*C7+o*E,d*E,q,84)
                continue
            tema(P,k,T7,b+r*8*C7,C7,v,tr,E,.92,.5)
        P.nota('dr',b+r*8*C7,8*C7,'D3',62,0,1); P.nota('dr',b+r*8*C7,8*C7,'A3',56,0,1)
        if r==3:
            for i in range(8): # el violín de remate en semicorcheas
                H=R[AK[i]]
                for j in range(14): P.nota('v2',b+(24+i)*C7+j*.25,.22,p(H[[4,3,2,3][j%4]])+12,70,.004)
    e=b+32*C7; [P.nota('la',e,2.5,n,108) for n in('D3','A3','D4','A4')]; P.nota('ta',e,1,36,124); P.nota('vi',e,2.5,'D5',108); P.nota('v2',e,2.5,'A4',100); P.nota('cb',e,2.5,'D2',108); [P.nota('vo',e,1.2,n,112) for n in('D3','A3','D4','A4')]; P.hace(cola=2.6,room=.6,lev=.45)

def cuento():
    P=Pieza('3_cuento_de_juguete'); P.inst('fl',73,104,52,60); P.inst('cl',71,100,78,55); P.inst('fg',70,96,72,50); P.inst('ce',8,100,40,70); P.inst('pz',45,78,64,55); P.inst('gl',9,84,88,70); P.inst('st',48,90,64,70); P.inst('tp',56,92,86,60); P.inst('ti',47,96,64,60); P.inst('b',0,84,64,45,bat=True); P.inst('co',60,74,46,70); P.inst('mb',10,82,60,80); P.inst('ob',68,94,70,60)
    MA={'D':('D3','A3','D4','F#4','A4'),'G':('G2','D3','G3','B3','D4'),'A':('A2','E3','A3','C#4','E4'),'Bm':('B2','F#3','B3','D4','F#4'),'Em':('E3','B3','E4','G4','B4'),'F#m':('F#2','C#3','F#3','A3','C#4')}
    AM=['D','Bm','G','A','Em','F#m','A','D']; TM=[[(0,1.5,'D5'),(1.5,.5,'E5'),(2,1,'F#5'),(3,1,'A5')],[(0,1.5,'G5'),(1.5,.5,'F#5'),(2,2,'D5')],[(0,1.5,'B4'),(1.5,.5,'D5'),(2,1,'G5'),(3,1,'D5')],[(0,3,'E5')],[(0,1.5,'D5'),(1.5,.5,'E5'),(2,1,'G5'),(3,1,'B5')],[(0,1.5,'A5'),(1.5,.5,'G5'),(2,2,'F#5')],[(0,1,'E5'),(1,.5,'F#5'),(1.5,.5,'E5'),(2,1,'C#5'),(3,1,'A4')],[(0,3,'D5')]]
    P.tempo(0,112)
    for i,c in enumerate(['D','D']+AM+AM):
        H=MA[c]; B=i*4
        P.nota('pz',B,.5,H[0],96); P.nota('pz',B+2,.5,H[1],84)
        for o in(1,3): [P.nota('pz',B+o,.4,p(n),66) for n in H[2:4]]
        if i>1:
            for j in range(8): P.nota('ce',B+j*.5,.5,p(H[[2,4,3,4,2,3,4,3][j]])+12,56 if j%2 else 68)
        if i>9: P.nota('fg',B,.45,H[0],84); P.nota('fg',B+1,.4,H[1],70); P.nota('fg',B+2,.45,p(H[0])+12,80); P.nota('fg',B+3,.4,H[1],70); P.nota('b',B+1,.2,81,60); P.nota('b',B+3,.2,81,46); P.nota('b',B+3.5,.2,54,40)
    for x,n in((4,'A5'),(4.5,'F#5'),(5,'D5'),(5.5,'F#5'),(6,'A5'),(7,'D6')): P.nota('mb',x,1,n,84)
    tema(P,'cl',TM,8,4,84,-12,1,.8); tema(P,'fl',TM,40,4,90,12,1,.82,.5); 
    for i in range(8): # el clarinete le contesta a la flauta
        H=MA[AM[i]]; B=40+i*4
        for o,q in((1,3),(1.5,4),(2,3),(3,2),(3.5,3)): P.nota('cl',B+o,.35,H[q],66)
    b=72; P.tempo(b,152); AN=['Dm','Bb','F','C','Gm','Dm','A','Dm']; MI={'Dm':('D3','A3','D4','F4','A4'),'Bb':('Bb2','F3','Bb3','D4','F4'),'F':('F2','C3','F3','A3','C4'),'C':('C3','G3','C4','E4','G4'),'Gm':('G2','D3','G3','Bb3','D4'),'A':('A2','E3','A3','C#4','E4')}
    for r in range(2):
        for i,c in enumerate(AN):
            H=MI[c]; B=b+(r*8+i)*4
            for o in range(4): P.nota('pz',B+o,.4,p(H[0 if o%2==0 else 1]),108); [P.nota('pz',B+o+.5,.3,n,82) for n in H[2:5]]; P.nota('fg',B+o,.4,p(H[0 if o%2==0 else 1]),96)
            P.nota('ti',B,.5,p(H[0]) if p(H[0])<48 else p(H[0])-12,104); P.nota('ti',B+2.5,.4,p(H[0]) if p(H[0])<48 else p(H[0])-12,84); P.nota('ti',B+3,.4,p(H[1])-12,92)
            for o,v in((0,96),(.5,50),(.75,50),(1,84),(1.5,52),(2,92),(2.5,50),(2.75,50),(3,86),(3.25,54),(3.5,60),(3.75,54)): P.nota('b',B+o,.15,38,v*.78)
            for j in range(8): P.nota('gl' if r else 'ce',B+j*.5,.4,p(H[[4,3,2,3][j%4]])+(12 if r else 24),72)
            if r: [P.nota('st',B,3.9,p(n)+12,84) for n in H[2:4]]; [P.nota('co',B+o,.45,p(n),96) for o in(0,.75,1.5,3) for n in(H[2],H[3])]
            if i in(3,7): [P.nota('fl',B+2+j*.125,.12,p('A5')+[0,2,4,5,7,8,10,12][j],90,.002) for j in range(8)]
        tema(P,'tp' if r else 'ob',T4,b+r*32,4,104,0,1,.7); tema(P,'fl',T4,b+r*32,4,92,12,1,.7,.3); 
        if r: tema(P,'cl',T4,b+32,4,96,0,1,.75); P.nota('b',b+32,1,49,96)
    e=b+64
    for o,n in((0,'D'),(.5,'A'),(1,'D')): [P.nota(k,e+o,.4,p(n+q),104) for k,q in(('pz','3'),('tp','4'),('fl','5'),('fg','2'),('co','4'))]
    P.nota('ti',e+1,1,'D3',116); P.nota('gl',e+1,2,'D6',96); P.nota('b',e+1,1,49,90); P.hace(cola=2.4,room=.6,lev=.45)

def fragua():
    P=Pieza('4_fragua_y_coro'); P.inst('ch',52,104,60,85); P.inst('c2',52,96,72,85); P.inst('tb',57,80,80,65); P.inst('co',60,124,46,75); P.inst('tu',58,96,64,55); P.inst('st',48,106,64,80); P.inst('ti',47,112,64,70); P.inst('ta',116,106,64,55); P.inst('cb',43,96,64,60); P.inst('ce',48,122,72,55); P.inst('tp',56,116,86,70); P.inst('ca',14,70,50,95); P.inst('b',0,96,64,60,bat=True)
    AF=['Dm','Bb','F','C','Gm','Dm','A','Dm']; H={'Dm':('D2','A2','D3','F3','A3'),'Bb':('Bb1','F2','Bb2','D3','F3'),'F':('F1','C2','F2','A2','C3'),'C':('C2','G2','C3','E3','G3'),'Gm':('G1','D2','G2','Bb2','D3'),'A':('A1','E2','A2','C#3','E3')}
    P.tempo(0,76)
    for i,c in enumerate(['Dm','Dm']+AF):
        B=i*4; h=H[c]; P.nota('cb',B,3.9,h[0] if p(h[0])>35 else p(h[0])+12,78,.02,1.02); P.yunque(B,.9); P.yunque(B+2,.5,1.12); P.yunque(B+3.5,.35,1.12) if i>1 else 0; P.nota('ta',B,1,33,86); P.nota('ta',B+2.5,.5,36,50); P.nota('ta',B+3,.5,36,60)
        for n in (h[0],h[1],h[2]): P.nota('ch',B,3.95,p(n)+(12 if p(n)<38 else 0),74 if i>1 else 58,.03,1.02)
        if i>5: [P.nota('st',B,4,p(n)+12,60,.02,1.02) for n in h[2:]]
    tema(P,'co',T4,8,4,84,-12); tema(P,'c2',T4[4:],24,4,88,-12); P.nota('ca',0,4,'D4',70); P.nota('ca',24,4,'D4',78)
    for j in range(16): P.nota('ti',36+j*.25,.25,'D2' if j%2==0 else 'D2',40+j*5,.004)
    b=40; P.tempo(b,120)
    for r in range(3):
        for i,c in enumerate(AF):
            h=H[c]; B=b+(r*8+i)*4; g=[p(x) for x in h]; lo=g[0]+(12 if g[0]<33 else 0)
            for o,v,f in((0,1,1),(1.5,.6,1.12),(2,.85,1),(3,.6,1.12),(3.5,.75,1.12)): P.yunque(B+o,v,f)
            for o,v in((0,124),(.75,84),(1.5,100),(2,116),(2.75,84),(3,100),(3.5,96)): P.nota('ta',B+o,.4,33 if o in(0,2) else 40,v)
            P.nota('ti',B,.6,lo,110); P.nota('ti',B+2.5,.4,lo,84); P.nota('ti',B+3,.6,lo+7 if lo<43 else lo-5,96)
            for j in range(16): P.nota('ce',B+j*.25,.22,(g[2],g[2],g[3],g[2],g[4],g[2],g[3],g[2])[j%8]+(12 if r else 0),92 if j%4==0 else 68,.004)
            for j in range(8): P.nota('cb',B+j*.5,.4,lo,96 if j%2==0 else 76)
            P.nota('tu',B,1.4,lo,100); P.nota('tu',B+1.5,.45,lo,92); P.nota('tu',B+2,1.9,lo,98)
            for o,d in((0,1.3),(1.5,.4),(2,1.9)): [P.nota('tb',B+o,d,n+(12 if n<45 else 0),92) for n in g[2:5]]
            for o,d in(((0,.7),(1,.7),(2,1.8)) if i%2==0 else ((0,3.8),)): [P.nota('ch',B+o,d,n+(12 if n<45 else 0),112,.01) for n in g[1:5]]
            if r==2: P.nota('c2',B,3.9,g[4]+12,104); P.nota('tp',B+3,.24,g[4]+12,90); P.nota('tp',B+3.25,.24,g[4]+12,84); P.nota('tp',B+3.5,.5,g[4]+12,96)
        P.nota('b',b+r*32,2,49,104); P.nota('ca',b+r*32,4,'D4',96)
        tema(P,'co',T4,b+r*32,4,110,-12 if r==0 else 0); 
        if r: tema(P,'c2',T4,b+r*32,4,106,0); tema(P,'st',T4,b+r*32,4,104,12 if r==2 else 0)
    e=b+96; [P.nota('ch',e,4,n,116) for n in('D3','A3','D4','F4')]; [P.nota('tb',e,4,n,108) for n in('D3','A3','D4')]; P.nota('co',e,4,'D5',104); P.nota('tu',e,4,'D2',110); P.nota('ti',e,1,'D2',122); P.nota('ta',e,1,33,126); P.yunque(e,1.3); P.nota('b',e,3,49,112); P.nota('ca',e,4,'D4',104); P.hace(gan=.45,cola=3.6,room=.85,lev=.6)

def vals():
    P=Pieza('5_vals_gotico'); P.inst('cv',6,96,46,65); P.inst('or',19,54,64,90); P.inst('vi',40,124,56,75); P.inst('st',48,94,72,75); P.inst('pz',45,96,64,60); P.inst('ca',14,76,50,100); P.inst('ti',47,104,64,70); P.inst('tr',44,112,80,70); P.inst('cb',43,96,64,60); P.inst('ch',52,92,64,90); P.inst('ce',42,118,74,70); P.inst('b',0,80,64,60,bat=True)
    AV=['Dm','Gm','F','C','Bb','Dm','A','Dm']; H={'Dm':('D2','D3','F3','A3','D4'),'Bb':('Bb1','D3','F3','Bb3','D4'),'F':('F2','C3','F3','A3','C4'),'C':('C2','C3','E3','G3','C4'),'Gm':('G2','D3','G3','Bb3','D4'),'A':('A1','C#3','E3','G3','A3'),'Eb':('Eb2','Eb3','G3','Bb3','Eb4')}
    P.tempo(0,126); P.nota('ca',0,6,'D4',84); P.nota('ca',6,6,'A3',70)
    for i,c in enumerate(['Dm','Eb','Dm','A']+AV+AV):
        h=H[c]; B=i*3; lo=p(h[0])+(12 if p(h[0])<38 else 0)
        P.nota('cv',B,.9,lo,88); P.nota('pz',B,.7,lo,92)
        for o in(1,2): [P.nota('cv',B+o,.55,n,66) for n in h[1:4]]; [P.nota('pz',B+o,.4,n,58) for n in h[2:4]]
        if i<4: [P.nota('cv',B+j*.5,.6,p(h[[4,3,2,3,4,3][j]])+12,72,.01) for j in range(6)]
        if i>11: [P.nota('or',B,2.95,p(n)+12,62,.01,1.01) for n in h[1:4]]; P.nota('cb',B,2.6,lo,74)
    tema(P,'cv',T3,12,3,92,0,1,.9,.7); tema(P,'vi',T3,36,3,92,0,1,1,.35)
    for i in range(8): P.onda('vi',36+i*3,37.5+i*3,90,120); P.onda('vi',37.5+i*3,39+i*3,120,92)
    for i in range(8): P.nota('ce',36+i*3,2.9,p(H[AV[i]][2]),76,.02,1.02)
    b=60; P.tempo(b,188); AX=['Dm','Eb','Dm','A','Bb','Gm','A','Dm']
    for r in range(3):
        for i,c in enumerate(AX if r==1 else AV):
            h=H[c]; B=b+(r*8+i)*3; lo=p(h[0])+(12 if p(h[0])<38 else 0)
            P.nota('cb',B,.9,lo,110); P.nota('ti',B,.8,lo if lo<50 else lo-12,112); P.nota('ti',B+2,.4,lo if lo<50 else lo-12,70); P.nota('ti',B+2.5,.4,lo if lo<50 else lo-12,84)
            [P.nota('or',B,2.9,p(n)+12,92,.005,1.01) for n in h[1:5]]; P.nota('or',B,2.9,lo,96,.005,1.01)
            for o in(1,2): [P.nota('st',B+o,.4,p(n)+12,92) for n in h[1:4]]; P.nota('b',B+o,.2,38,44)
            for j in range(6): P.nota('cv',B+j*.5,.45,p(h[[4,3,2,3,4,2][j]])+12,92 if j%2==0 else 76,.004)
            if r!=1:
                for j in range(12): P.nota('tr' if j<0 else 'ce',B+j*.25,.23,p(h[[4,3,2,3][j%4]]),70,.004)
            if r==2: [P.nota('ch',B,2.9,p(n)+12,100) for n in h[1:4]]
        P.nota('ca',b+r*24,4,'D4',100); P.nota('b',b+r*24,2,49,92)
        if r==1: # respuesta: el violín baja en escalera
            E=[('F5','E5','D5'),('Eb5','D5','C5'),('D5','C5','A4'),('C#5','B4','A4'),('D5','F5','Bb5'),('Bb5','A5','G5'),('G5','E5','C#5'),('D5','A5','D6')]
            for i,x in enumerate(E):
                for j,n in enumerate(x): P.nota('vi',b+24+i*3+j,.95,n,108); P.nota('st',b+24+i*3+j,.95,p(n)-12,92)
                [P.nota('tr',b+24+i*3,2.9,p(n)+12,72) for n in H[AX[i]][2:4]]
        else: tema(P,'vi',T3,b+r*24,3,110,0 if r==0 else 12,1,.95,.4); tema(P,'st',T3,b+r*24,3,104,0)
    e=b+72; [P.nota('or',e,5,n,108,.005) for n in('D2','D3','A3','D4','F4','A4')]; P.nota('ti',e,1,'D2',122); P.nota('ca',e,5,'D4',108); [P.nota('st',e,5,n,104) for n in('D4','A4','D5')]; P.nota('cb',e,5,'D2',108); P.nota('b',e,3,49,100); P.hace(gan=.45,cola=3.8,room=.88,lev=.65)
for f in sys.argv[1:] or ['teatro','folk','cuento','fragua','vals']: globals()[f]()
