import glob,json,os,re,sys
M="yay wonderful delighted celebrate glad sunshine|sorry hug comfort gentle tissues heart|rest nap cozy recharge cheer pillow|breathe steady safe calm slowly grounded|vent unfair fuming rant frustrating steam|thrilling buzzing woohoo eager ecstatic hype|company together friend beside alone visit|game puzzle adventure explore riddle quest"
O="happy sad tired anxious angry excited lonely bored".split()
W=re.compile(r"[^\W_]+")
def w(s):return W.findall(s)
def n(s):return [x for x in w(s) if x[0].isupper() and x!="I"]
def f(d):
 h=d["history"];m=d["message"];N=d["name"];g={x.lower() for x in w(m) if len(x)>2};r=[]
 for l in h:
  if l[:6]=="user: ":
   t=l[6:]
   if any(x.lower() in g for x in w(t)):
    for x in n(t):
     if x not in r:r+=[x]
 a=r+[x for x in n(m) if x not in r];c=None
 for l in h[::-1]:
  if l[:11]=="companion: ":c=[x.lower() for x in w(l[11:])];break
 L=M.split("|")[O.index(d["mood"])].split();i=0;e=""
 while 1:
  y=N+", "+L[i%6]+", "+("thinking of "+", ".join(a)+" with you, " if a else "")+"always here."+e
  if c is None or [x.lower() for x in w(y)]!=c:break
  i+=1
  if i>5:e+=" again";i=0
 return{"reply":y,"remember":[x+" on my mind" for x in n(m)[:10]]}
I=os.environ.get("MAKEFUN_INPUT_DIR","/input");U=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
a=sys.argv[1:]
p=[a[0]] if a and os.path.isfile(a[0]) else [I+"/"+a[0]+".in"] if a else sorted(glob.glob(I+"/*.in")) or sorted(glob.glob("*.in"))
for q in p:
 d=json.load(open(q,encoding="utf-8"));s=os.path.splitext(os.path.basename(q))[0]
 o=U+"/"+s+".out" if os.path.isdir(U) else os.path.splitext(q)[0]+".out"
 open(o,"w",encoding="utf-8").write(json.dumps(f(d),ensure_ascii=False)+"\n")
