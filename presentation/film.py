"""Build the English graphic master for the two synchronized voiceovers.
Francisco Angulo de Lafuente / Agnuxo1Lab · original code MIT.
"""
from pathlib import Path
import json,shutil,html,os,math,csv,hashlib
from PIL import ImageFont
W=Path(__file__).resolve().parents[1]
F=W/'film'
RES=Path(os.environ.get('ATOM_STUDY_RESULTS',W/'results'))
E=Path(os.environ.get('ATOM_STUDY_EXTRA',W/'extra'))
D=F/'assets'
D.mkdir(exist_ok=True,parents=True)
(D/'fonts').mkdir(exist_ok=True)
(F/'compositions').mkdir(exist_ok=True)
T=json.loads((F/'timing.json').read_text(encoding='utf-8-sig'))
MEDIA=W/'media';PLATES=MEDIA/'plates';TYPE=MEDIA/'fonts'
def obj(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
a=obj(RES/'test/analysis.json')
s=obj(RES/'pairs/summary.json')
diag=obj(E/'test/diagnostics.json')
state=obj(PLATES/'sources.json')
wei=obj(RES/'wei/analysis.json') if (RES/'wei/analysis.json').exists() else None
for name in ['IBMPlexMono-Medium.ttf','SourceSerif4-600.ttf','SourceSans3-400.ttf','SourceSans3-600.ttf','SourceSans3-700.ttf']:
    shutil.copyfile(TYPE/name,D/'fonts'/name)
assert hashlib.sha256((D/'gsap.min.js').read_bytes()).hexdigest()=='92bb9a96476f983d212a2bc4f54c889039c1696dd4461d40a736860938570fbb'
dark='#08232c';ink='#102e38';cream='#f8f7f1';light='#5de9d2';teal='#006e66'
rust='#b94124';coral='#ff8065';gold='#ffd170';faint='#c2d5d9';gray='#47626a'
ff={'sans':('LabSans','SourceSans3-400.ttf',400),'medium':('LabSans','SourceSans3-600.ttf',600),
    'bold':('LabSans','SourceSans3-700.ttf',700),'serif':('LabRoman','SourceSerif4-600.ttf',600),
    'mono':('IBM','IBMPlexMono-Medium.ttf',500)}
fonts=''.join(f'@font-face{{font-family:{family};src:url("assets/fonts/{name}") format("truetype");font-weight:{wt};font-style:normal;font-display:block}}' for family,name,wt in ff.values())
basecss='html,body{margin:0;padding:0;width:1920px;height:1080px;overflow:hidden;background:#08232c}#root{position:absolute;inset:0;box-sizing:border-box} .clip{position:absolute;inset:0}'
hosts=[];report=[]
def xx(v):return f'{v:.8f}'.rstrip('0').rstrip('.')
def check(v):
    if len(v)>58:raise ValueError(v)
    return v
class Scene:
    def __init__(self,index,section,night=False):
        self.t=T['scenes'][index]
        self.tag=self.t['tag']
        self.d=self.t['duration']
        self.index=index
        self.fg=cream if night else ink; self.accent=light if night else teal
        self.bg=dark if night else cream;self.line='#385762' if night else '#bbc9c6'
        self.soft=faint if night else gray;self.red=coral if night else rust
        self.vars=[];self.el=[];self.tweens=[]
        self.word('label',194,67,'AGNUXO1LAB    /    STEM    ·    1.18',23,'mono',self.accent)
        self.word('section',1726,67,f'{index+1:02}    /    '+section,23,'mono',self.soft,'r')
        self.box('rule',194,113,1532,2,self.line)
        # Reporter credit and two-line caption reserve
        self.box('separator',194,849,1532,2,self.line)
        self.word('credit',194,992,'Francisco Angulo de Lafuente   /   Agnuxo1Lab',23,'medium',self.soft)
        source=('J. Wei et al. · 10.18126/E73H-3W6N · CC BY 4.0' if self.tag=='transfer' else
                ('Study a84017a0   ·   Synthetic voice by Kokoro' if self.tag=='close' else
                 'H. Eliasson · Zenodo 10887716 · CC BY 4.0'))
        if self.tag=='contrast':source='H. Eliasson   /   J. Wei et al.   /   CC BY 4.0'
        self.word('source',1726,992,source,21,'mono',self.soft,'r')
        self.box('progress',194,849,1532,3,self.accent)
        t0=self.t['start']/T['duration'];t1=(self.t['start']+self.d)/T['duration']
        self.tween('progress',0,self.d,f'scaleX:{t0},transformOrigin:"0% 50%"',f'scaleX:{t1}',ease='none')
    def key(self,key):return self.tag+'-'+key
    def var(self,k,kind,default):
        self.vars.append(dict(id=self.key(k),type=kind,label=k.replace('-',' ').title(),default=default))
    def tween(self,key,t,d,p,q,ease='power2.out'):
        assert t>=0 and t+d<=self.d+.001,(self.tag,key,t,d,self.d)
        self.tweens.append('tl.fromTo("#'+self.key(key)+'",{'+p+'},{'+q+',duration:'+xx(d)+',ease:"'+ease+'"},'+xx(t)+');')
    def show(self,k,t,kind='up',duration=.48):
        if t is None:return
        if kind=='bar':
            self.tween(k,t,duration,'scaleX:0,transformOrigin:"0% 50%"','scaleX:1')
        elif kind=='fade':self.tween(k,t,duration,'opacity:0','opacity:1')
        elif kind=='up':self.tween(k,t,duration,'opacity:0,y:14','opacity:1,y:0')
    def word(self,k,x,y,content,z=36,font='sans',color=None,anchor='l',at=None,limit=None):
        bx=self.key(k);color=color or self.fg;z=max(z,28)
        family,fn,wt=ff[font]
        shape=ImageFont.truetype(str(TYPE/fn),z);length=shape.getlength(content)
        start=x-length*{'l':0,'r':1,'c':.5}[anchor]
        if start<183 or start+length>1737 or (limit is not None and length>limit):
            raise ValueError([self.tag,k,round(start),round(length),limit,content])
        report.append([self.tag,k,round(start),y,round(length),z,content])
        self.var(k,'string',content)
        align={'l':f'left:{x}px','r':f'right:{1920-x}px','c':f'left:{x-650}px;width:1300px;text-align:center'}[anchor]
        self.el.append(f'<div id="{bx}" data-var-text="{bx}" style="position:absolute;{align};top:{y}px;color:{color};font:{wt} {z}px/1.14 {family};white-space:nowrap;letter-spacing:0">{html.escape(content)}</div>')
        self.show(k,at)
    def box(self,k,x,y,w,h,c,at=None,delay=.5):
        self.el.append(f'<div id="{self.key(k)}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c}"></div>')
        self.show(k,at,'bar',delay)
    def img(self,k,name,x,y,w,at=None):
        src=f'assets/{name}.png'
        shutil.copyfile(PLATES/(name+'.png'),F/src)
        key=self.key(k)
        self.var(k,'string',src)
        self.el.append(f'<img id="{key}" src="{src}" alt="{name}" data-var-src="{key}" width="{w}" height="{w}" data-layout-allow-overlap style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w}px">')
        self.show(k,at,'fade',.36)
    def headline(self,text,z=69):
        self.word('title',194,143,text,z,'serif',limit=1530)
    def end(self):
        tag=self.tag
        var=html.escape(json.dumps(self.vars,ensure_ascii=False,separators=(',',':')),quote=True)
        layout='\n'.join(self.el);tweens='\n'.join(self.tweens)
        root=f'<div id="root" data-composition-id="{tag}" data-width="1920" data-height="1080" data-composition-variables="{var}">'
        src=('<template>\n<style>#root{position:absolute;inset:0;background:'+self.bg+';overflow:hidden;}</style>\n'+root+'\n'+layout+
             '\n</div>\n<script>\nconst tl=gsap.timeline({paused:true});\n'+tweens+
             '\nwindow.__timelines["'+tag+'"]=tl;\n</script>\n</template>\n')
        (F/'compositions'/(tag+'.html')).write_text(src,encoding='utf-8',newline='\n')
        hosts.append(f'<div id="{tag}" class="clip" data-composition-id="{tag}" data-composition-src="compositions/{tag}.html" data-start="{xx(self.t["start"])}" data-duration="{xx(self.d)}" data-width="1920" data-height="1080" data-track-index="1" data-track-kind="graphics"></div>')
def launch():
    x=Scene(0,'SYNTHETIC SCENE 170   ·   00',True)
    x.img('raw','s170-raw',1084,156,642)
    x.img('det','s170-predictions',1084,156,642,2.38)
    x.word('project',194,211,'ML FOR MICROSCOPY HACKATHON 3',27,'mono',light)
    x.word('title',189,285,'Can we trust',111,'serif',limit=858)
    x.word('rest',189,407,'the atoms?',111,'serif',limit=850)
    x.word('line',194,603,'31 detections. All 31 match.',50,'medium',light,at=3.35)
    x.word('name',194,722,'Francisco Angulo de Lafuente',38,'sans',cream,at=.48)
    x.word('meaning',194,777,'Agnuxo1Lab    /    1.18',25,'mono',faint,at=.6)
    x.end()
def blind():
    x=Scene(1,'THE MISSING LATTICE',True)
    x.img('pred','s170-predictions',1084,156,642);x.img('marks','s170-all',1084,156,642,.55)
    x.word('tag',194,183,'REFERENCE OVERLAY   /   59 COLUMNS',27,'mono',light)
    x.word('number',186,238,'28 missed',112,'serif',coral,at=.54)
    x.word('count',194,405,'31 matches   /   0 extra peaks',45,'medium',cream,at=3.2)
    x.word('redkey',194,485,'Coral crosses mark omissions.',36,'sans',faint,at=3.4)
    x.box('divider',194,573,755,2,x.line)
    x.word('rawscore',194,611,'PixelFlow rank score',38,'sans',cream,at=6.9)
    x.word('rawvalue',951,606,'0.9989',40,'mono',light,'r',7.0)
    x.word('f1',194,689,'Detection F1',38,'sans',cream,at=8.05)
    x.word('f1v',951,684,'0.689',40,'mono',coral,'r',8.18)
    x.word('message',194,767,'Retained at half coverage despite F1 < 0.8',32,'medium',gold,at=8.47)
    x.end()
def smooth():
    x=Scene(2,'EXPERIMENTAL   /   IMAGE 00000')
    x.headline('Follow the weak peak')
    x.img('before','detail-all',194,256,468)
    x.img('after','detail-g-all',693,256,468,3.55)
    x.word('before-label',194,752,'Raw image',36,'medium',teal)
    x.word('after-label',693,752,'Gaussian, σ = 1 px',36,'medium',rust,at=3.55)
    x.word('focus',1215,273,'REFERENCE 0',27,'mono',teal)
    x.word('window',1215,330,'Peak within 2 px',43,'medium')
    for j,(name,mu,t,c) in enumerate([('raw',.311459,1.3,teal),('gauss',.224635,4.1,rust)]):
        y=426+112*j
        x.box('r-'+name,1215,y,342,22,'#dbe6df',t)
        x.box('m-'+name,1215,y,round(342*mu/.4),22,c,t+.06,.68)
        x.word('v-'+name,1726,y-16,f'{mu:.3f}',40,'mono',c,'r',t+.32)
    x.box('limit',1428,398,4,183,ink,.91)
    x.word('limit-label',1215,604,'Detection threshold   0.25',32,'medium',ink,at=1.1)
    x.word('caution',1215,694,'Missing peak ≠ vacancy',39,'medium',rust,at=7.51,limit=510)
    x.word('extent',1215,765,'SAME 56 × 56 PX CROP',25,'mono',gray)
    x.end()
def paired():
    x=Scene(3,'10 PREVIOUSLY SEEN STEM IMAGES')
    x.headline('Follow the same 702 reference positions',65)
    labels=[('both','Both methods'),('raw_only','Raw only'),('gaussian_only','Gaussian only'),('neither','Neither')]
    for j,(k,cap) in enumerate(labels):
        bx=194+j*389
        col=teal if j==0 else rust if j==1 else ink
        x.word('n'+k,bx,277,f'{s[k]}',91,'serif',col,at=.32+j*.18)
        x.word('d'+k,bx,400,cap,36,'medium',ink,at=.42+j*.18)
    x.box('divider',194,491,1532,2,x.line)
    x.word('h1',194,535,'Mean error on 649 common matches',44,'medium',ink,at=3.1)
    x.word('v1',1726,526,'0.403  →  0.258 px',48,'mono',teal,'r',3.3)
    x.word('h2',194,632,'Pooled detection F1',44,'medium',ink,at=5.8)
    x.word('v2',1726,623,'0.9436  →  0.9274',48,'mono',rust,'r',6.0)
    x.word('foot',194,759,'Raw to Gaussian    /    No image fell below F1 0.8 in either condition.',34,'medium',gray,at=7)
    x.end()
def patches():
    x=Scene(4,'SYNTHETIC SCENE 406   ·   11',True)
    x.headline('What does PixelFlow add?')
    example=obj(PLATES/'patch-examples.json')['active']
    assert example['active']==[12,14,12] and example['column']==61
    for j,(nm,cap,sub) in enumerate([('','9 × 9 patch','Detection 61'),('-25','Threshold 0.25','12 cells on'),('-50','Threshold 0.50','14 cells on'),('-75','Threshold 0.75','12 cells on')]):
        px=194+393*j; t=0.1 if j==0 else .7+j*.55
        x.img('p'+str(j),'patch-active'+nm,px,265,321,t)
        x.word('d'+str(j),px,614,cap,36,'medium',cream,at=t+.2)
        x.word('a'+str(j),px,668,sub,26,'mono',light if j else faint,at=t+.4)
    x.box('divider',194,732,1532,2,x.line)
    x.word('method',194,770,'4 rings × 3 thresholds = 12 extra features',35,'medium',light,at=4.2)
    x.word('fit',1726,770,'Compare with and without PixelFlow',34,'medium',cream,'r',6.9)
    x.end()
def ranking():
    x=Scene(5,'PRIMARY TEST   /   SYNTHETIC')
    x.headline('Which images pass despite F1 < 0.8?',66)
    x.word('sizes',194,245,'383 scenes   ×   12 views     /     4,596 images     /     At full coverage, F1 is 0.8280',33,'medium',gray)
    x.word('budget',194,327,'Keep 2,298 views    ·    50% coverage',41,'medium',ink,at=2.65)
    x.word('failtag',1726,331,'FAILURES RETAINED',32,'mono',rust,'r',2.92)
    for i,(tag,label,col,time) in enumerate([
        ('confidence','Starter confidence',rust,3.8),('stability','Stability',gray,5.25),
        ('confidence_fit','Fitted confidence',gray,6.45),('patch','Patches',teal,8.0),('pixelflow','Patches + PixelFlow',teal,9.3)]):
        n=a['methods'][tag]['at_50']['failures']
        dy=413+76*i
        x.word('type-'+tag,194,dy,label,37,'medium',ink,at=time)
        x.box('base-'+tag,635,dy+12,870,20,'#dbe6df',time,.39)
        x.box('bar-'+tag,635,dy+12,round(870*n/500),20,col,time+.12,.64)
        x.word('failed-'+tag,1726,dy-8,str(n),45,'mono',col,'r',time+.21)
    x.word('tie',194,791,'Same four failures    /    108 missed references and no extra peaks',31,'medium',teal,at=10.61)
    x.end()
def mixture():
    x=Scene(6,'SENSITIVITY TO NOISE MIX')
    x.headline('What if each noise level gets a quota?',65)
    x.word('tag',194,245,'Views with F1 below 0.8 that passed each ranking rule',35,'medium',gray)
    x.word('global',1093,346,'Pooled',44,'medium',ink,'r')
    x.word('within',1726,346,'Within noise level',44,'medium',ink,'r',1.33)
    x.word('global-n',1093,407,'2,298 views',28,'mono',gray,'r')
    x.word('within-n',1726,407,'12 × 192 = 2,304 views',28,'mono',gray,'r',1.48)
    for j,(m,k) in enumerate([('confidence','Starter confidence'),('patch','Patches'),('pixelflow','Patches + PixelFlow')]):
        y=474+84*j
        x.box(k='row'+str(j),x=194,y=y-14,w=1532,h=2,c=x.line)
        x.word('arm'+str(j),194,y,k,39,'medium',ink)
        x.word('fixed'+str(j),1093,y-3,str(diag['retained_failures'][m]),47,'mono',teal,'r')
        x.word('test'+str(j),1726,y-3,str(diag['stratified_failures'][m]),47,'mono',rust,'r',2.8+j*.54)
    x.word('decision',194,765,'PixelFlow needed fewer failures than patches in the pilot and test. Both tied.',37,'medium',teal,at=5.1)
    x.end()
def alerts():
    x=Scene(7,'SECONDARY TEST   /   SYNTHETIC',True)
    x.headline('A fixed budget for checking peaks')
    x.word('how',194,245,'Review the lowest-ranked 34,673 of 346,733 detections',39,'medium',faint)
    x.word('pf',194,346,'33,920',87,'serif',light,at=1.44)
    x.word('pf-h',194,465,'Unmatched peaks flagged',34,'medium',cream,at=1.75)
    x.word('diff',813,346,'+265',87,'serif',gold,at=3.64)
    x.word('diff-h',813,465,'Over plain patches',34,'medium',cream,at=3.92)
    x.word('false',1324,346,'753',87,'serif',coral,at=5.1)
    x.word('false-h',1324,465,'False alerts',34,'medium',cream,at=5.35)
    x.box('base',194,600,1532,36,'#41606a',5.97)
    x.box('mark',194,600,round(1532*33920/86737),36,light,6.55,.77)
    x.box('ceiling',194+round(1532*34673/86737),579,6,78,gold,8.0,.22)
    x.word('low',194,662,'39.11% caught',41,'medium',light,at=7.85)
    x.word('ceiling-label',806,662,'39.97% limit',39,'medium',gold,'c',8.4)
    x.word('left',1726,662,'52,817 still unflagged',39,'medium',cream,'r',8.62)
    x.word('explain',194,769,'PixelFlow    /    At most 34,673 of 86,737 unmatched peaks fit the review budget.',31,'medium',faint,at=6.45)
    x.end()
def transfer():
    x=Scene(8,'WEI   /   EXPERIMENTAL TRANSFER')
    x.headline('Can we use the same scores on real data?',61)
    x.word('n',194,241,'94 raw views    /    64 label sets    /    192 × 192 px crops    /    No refitting',35,'medium',gray)
    for j,(tag,label) in enumerate([('wei-0000','SrTiO₃'),('wei-0271','GaAs'),('wei-0294','WS₂ monolayer')]):
        # A cropped field never implies that the materials share one scale.
        info=obj(PLATES/'wei-crops.json')[tag]
        bx=194+537*j
        x.img('plate'+str(j),tag,bx,311,366,.2+j*.45)
        x.word('mat'+str(j),bx,694,label,35,'medium',ink,at=.48+j*.45)
        x.word('nm'+str(j),bx,746,f'{info["pm_px"]:.2f} pm/px',26,'mono',teal,at=1.5+j*.4)
    if wei:
        names=['confidence','patch','pixelflow']
        kept=[wei['methods'][m]['at_50']['failures'] for m in names]
        message=f'Failures in 47 retained views    /    Starter {kept[0]}    ·    Patches {kept[1]}    ·    PixelFlow {kept[2]}'
    else:message='192 × 192 px crops   /   Varying scales and materials limit transfer claims.'
    x.word('check',194,795,message,31,'medium',rust,at=6.35,limit=1530)
    x.end()
def contrast():
    x=Scene(9,'SUPPLEMENTARY   /   SMOOTHING')
    x.headline('Does smoothing always improve detection?',62)
    x.word('desc',194,237,'Same detector   /   All images   /   Pooled F1 by evaluation set',35,'medium',gray)
    for i,(name,coord,anc) in enumerate([('IMAGES',194,'l'),('RAW',1055,'r'),('GAUSSIAN  σ = 1 px',1726,'r')]):
        x.word('column'+str(i),coord,327,name,30,'mono',teal,anc)
    x.box('rowline',194,382,1532,2,x.line)
    for i,(stage,name) in enumerate([('test','4,596   Synthetic'),('wei','94        Wei'),('experimental','10        Previously inspected')]):
        st=obj(E/stage/'enhancement/summary.json')
        assert st['parity']
        y=402+i*92
        x.word('which'+str(i),194,y+4,name,44,'medium',ink,at=.35+.33*i)
        x.word('before'+str(i),1055,y,f'{st["raw"]["f1"]:.4f}',50,'mono',ink,'r',1+.43*i)
        x.word('after'+str(i),1726,y,f'{st["gaussian"]["f1"]:.4f}',50,'mono',teal if i<2 else rust,'r',1.8+.6*i)
    x.box('divider',194,693,1532,2,x.line)
    x.word('detail',194,741,'9 of 10 earlier fields had lower error on shared references and lower F1.',39,'medium',rust,at=4.4)
    x.end()
def close():
    x=Scene(10,'REPRODUCIBLE CPU STUDY',True)
    x.img('all','s170-all',1084,156,642)
    x.img('back','s170-raw',1084,156,642,2.38)
    x.tween('back',5.18,.36,'opacity:1','opacity:0,immediateRender:false')
    x.word('tag',194,192,'EXPLORE THE EVIDENCE',28,'mono',light)
    x.word('title',189,266,'Check what',94,'serif',limit=835)
    x.word('title2',189,377,'went missing.',94,'serif',limit=845)
    x.word('viewer',194,560,'Open review.html in a browser.',45,'medium',light,at=.8)
    x.word('detail',194,627,'Switch overlays. Change coverage.',37,'sans',cream,at=1.14)
    x.word('person',194,751,'ORCID    0009-0001-1634-7063',26,'mono',faint,at=3.53)
    x.end()
def main():
    assert a['all']['n_images']==4596 and diag['total_missed_in_retained_failures']==108
    assert a['methods']['pixelflow']['points_90']['flagged_unmatched']==33920 and s['both']==649
    for fn in (launch,blind,smooth,paired,patches,ranking,mixture,alerts,transfer,contrast,close):fn()
    for shot in T['scenes']:
        left=next(q for q in report if q[:2]==[shot['tag'],'credit'])
        right=next(q for q in report if q[:2]==[shot['tag'],'source'])
        assert left[2]+left[4]+50<right[2],(shot,left,right)
    duration=xx(T['duration'])
    shutil.copyfile(F/'audio/voice-en.wav',D/'speech-en.wav')
    hosts.append(f'<audio id="speech-en" class="clip" data-start="0" data-duration="{duration}" data-track-index="2" data-track-kind="audio" src="assets/speech-en.wav" data-volume="1"></audio>')
    blocks='\n'.join(hosts)
    begin='<!doctype html>\n<html lang="en"><head><meta charset="UTF-8"><title>Can we trust the atoms? • Francisco Angulo de Lafuente</title><style>'+fonts+basecss+'</style><script src="assets/gsap.min.js"></script></head><body>\n'
    main=f'<div id="root" data-composition-id="main" data-start="0" data-duration="{duration}" data-fps="30" data-width="1920" data-height="1080">\n'+blocks+'</div>\n'
    end='<script>window.__timelines=window.__timelines||{};window.__timelines.main=gsap.timeline({paused:true}).to({},{duration:'+duration+'});</script></body></html>'
    (F/'index.html').write_text(begin+main+end,encoding='utf-8',newline='\n')
    (F/'hyperframes.json').write_text(json.dumps(dict(width=1920,height=1080,fps=30,authoringSkill='hyperframes'))+'\n')
    (F/'layout.json').write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
    print(len(report),'words in',len(hosts),'sequences,',duration,'s')
if __name__=='__main__':main()
