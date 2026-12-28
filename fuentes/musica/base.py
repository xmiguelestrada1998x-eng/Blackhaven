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
