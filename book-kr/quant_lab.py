"""8~10장 독자 실습. Python 3 표준 라이브러리만 사용한다.
수업 발표와 측정표에서 옮긴 수치로 계산을 재현한다. 보드 속도를 새로 측정하지 않는다.
"""
from math import isclose

def snap(x,step):
    return max(-7,min(7,round(x/step)))*step

def loss(step,copies=1):
    data=[.09,.11,.19,.21,.31]*copies+[1.40]
    return sum((x-snap(x,step))**2 for x in data)

def choose(size,ms,score):
    # 배포 파일 크기, 보드 네 스레드 중앙값, 시험 정확도
    rows=[('FP32',8.50,12.38,87.2),('FP16',4.29,12.37,87.3),
          ('INT8',2.60,16.73,86.9),('Q4',1.29,16.70,85.9)]
    return [n for n,m,t,a in rows if m<=size and t<=ms and a>=score]

def coverage(width,shift):
    if width<=0:
        raise ValueError("width must be positive")
    return max(0,width-abs(shift))/width

def adapter_bytes(head=1731,pairs=52864,layers=22):
    return (pairs+head)*2,(pairs+7)//8+2*(layers+head)

if __name__=='__main__':
    checks=[
        ('8A 좁은 눈금',loss(.1),.4905),('8A 넓은 눈금',loss(.2),.0245),
        ('8A 작은 값 100묶음',loss(.1,100),.54),
        ('8A 작은 값 100묶음',loss(.2,100),2.45),
        ('8B 파일 한도',choose(1.5,17,85),['Q4']),
        ('8B 동시 제약',choose(1.5,15,85),[]),
        ('8B 시간 한도',choose(5,15,87),['FP16']),
        ('9A 작은 얼굴',coverage(20,4),.8),('9A 큰 얼굴',coverage(100,4),.96),
        ('9A 겹침 없음',coverage(20,25),0),
        ('9B 처리율',round(1000/63.91,2),15.65),
        ('9B 12ms 추가',round(1000/(63.91+12),2),13.17),
        ('10A 변경분 바이트',adapter_bytes(),(109190,10114)),
        ('10B 열 명 KiB',round(adapter_bytes()[1]*10/1024,2),98.77),
        ('10B 포장 후 한도 초과',(adapter_bytes()[1]+256)*10>100*1024,True),
        ('퀴즈 갱신',.25-.1*(2*.25-1)*2,.35)]
    for label,value,expected in checks:
        if not (isclose(value,expected) if isinstance(expected,float) else value==expected):
            raise AssertionError((label,value,expected))
        print(label, value)
