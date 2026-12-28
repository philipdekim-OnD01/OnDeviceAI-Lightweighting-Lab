"""한국어판 1~4장. Python 3, numpy, scikit-learn. 모든 데이터는 합성 자료입니다.
본문 수치는 scikit-learn 1.7.2에서 얻었습니다. 버전이 다르면 부스팅 결과가 조금 달라질 수 있습니다.
python edge_lab.py        본문 1~4장의 수치
python edge_lab.py seeds  24쪽 반복 실험. 시드 0~19를 비교하므로 시간이 더 걸립니다.
"""
import sys
import numpy as np
from sklearn.metrics import roc_auc_score, average_precision_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
import sklearn
print(np.__version__,sklearn.__version__)

def compare(seed,n=100000):
    """검증 상위 200장과 시험 상위 400장에서 (부스팅 검출 수 - 회귀 검출 수)를 구한다."""
    rng=np.random.default_rng(seed)
    t,p,noise=rng.normal(size=(3,n))
    y=(t+0.8*p+0.9*t*p+noise>5).astype(int)
    p[rng.random(n)<0.05]=np.nan
    x=np.c_[t,p]
    found=[]
    for model in [LogisticRegression(),HistGradientBoostingClassifier(max_iter=60,random_state=42)]:
        m=make_pipeline(SimpleImputer(strategy='median'),model).fit(x[:70000],y[:70000])
        for a,b in [(70000,80000),(80000,n)]:
            s=m.predict_proba(x[a:b])[:,1]
            found.append(y[a:b][np.argsort(-s,kind='stable')[:(b-a)//50]].sum())
    return found[2]-found[0],found[3]-found[1]

if sys.argv[1:]==['seeds']:
    d=np.array([compare(seed) for seed in range(20)])
    for name,v in zip(['검증 200장','시험 400장'],d.T):
        print(name,'부스팅 우세',(v>0).sum(),'같음',(v==0).sum(),'회귀 우세',(v<0).sum(),'평균 차이',v.mean())
    sys.exit()

for limit in [20,40]:
    for name,hit,false in [('A',0,0),('B',8,12),('C',10,30)]:
        print(limit,name,(990-false+hit)/1000,hit/10,hit+false<=limit)
rng=np.random.default_rng(42)
n=100000
t,p,noise=rng.normal(size=(3,n))
y=(t+0.8*p+0.9*t*p+noise>5).astype(int)
p[rng.random(n)<0.05]=np.nan
receipt=10*y+rng.uniform(size=n)
print(y.sum(),np.isnan(p).sum(),y[80000:].sum())
for a,b in [(70000,80000),(80000,n)]:
  for x in [np.c_[t,p,receipt],np.c_[t,p]]:
    for model in [LogisticRegression(),HistGradientBoostingClassifier(max_iter=60,random_state=42)]:
        m=make_pipeline(SimpleImputer(strategy='median'),model)
        m.fit(x[:70000],y[:70000])
        s=m.predict_proba(x[a:b])[:,1]
        k=(b-a)//50
        z=y[a:b]
        hits=z[np.argsort(-s,kind='stable')[:k]].sum()
        print(x.shape[1],type(model).__name__,a,roc_auc_score(z,s),average_precision_score(z,s),hits,k,z.sum())
base,u,v,both=m.predict_proba([[0,0],[2,0],[0,2],[2,2]])[:,1]
du=((u-base)+(both-v))/2
dv=((v-base)+(both-u))/2
print(base,u,v,both,du,dv)
assert np.isclose(base+du+dv,both)
w=0.25
for _ in range(3):
    pred=2*w
    print(w,pred,(pred-1)**2/2)
    w-=0.1*(pred-1)*2
