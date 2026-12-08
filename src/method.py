"""Original multi-lead pulse-morphology fixtures, not cardiac disease labels."""
import math,random
from .common import classify
DESCRIPTION='Three synthetic 12-lead morphology classes, fixed descriptive features and train-only centroids. No PTB-XL recordings or disease inference.'
def features(data):
 if len(data)!=12 or any(len(lead)!=128 for lead in data) or any(type(v) not in (int,float) or not math.isfinite(v) for lead in data for v in lead):raise ValueError('12 by 128 finite samples required')
 out=[]
 for lead in data:
  out.extend([max(lead)-min(lead),sum(v*v for v in lead)/128,sum(abs(b-a) for a,b in zip(lead,lead[1:]))/127])
 return out
def generate(seed):
 rng=random.Random(seed);rows=[]
 for subject in range(15):
  for label,width in enumerate([.025,.06,.12]):
   leads=[]
   for lead in range(12):
    a=(.5+lead/15)*(1+rng.uniform(-.1,.1));leads.append([round(a*sum(math.exp(-((i/128-c)/width)**2) for c in [.2,.6])+rng.gauss(0,.035),8) for i in range(128)])
   rows.append({'id':f's{subject}-m{label}','group':f'subject-{subject}','split':['train','train','train','validation','test'][subject%5],'label':label,'data':leads})
 return rows
def evaluate(rows):return classify(rows,features,3)
