"""11~12장 숫자 실습. 외부 패키지나 모델 없이 Python 3로 실행한다.
사진 생성, 원본 양자화 도구, 보드 벤치마크를 대신하는 프로그램이 아니다.
"""
from math import isclose

def image_bytes(side, channels=3, bytes_per_value=1):
    return side * side * channels * bytes_per_value

def quant(x, peak):
    """대칭형 8비트 설명 예제. 정수 코드와 복원값을 반환한다."""
    if peak < 0:
        raise ValueError('peak must be nonnegative')
    if peak == 0:
        if x != 0:
            raise ValueError('a zero range requires zero input')
        return 0, 0.0
    step = peak / 127
    code = min(127, max(-127, round(x / step)))
    return code, code * step

def token_codes(values):
    peak = max(map(abs, values), default=0)
    return [quant(v, peak)[0] for v in values]

def reduction(before, after):
    return 100 * (before - after) / before

def calls(steps, guided):
    if not 0 <= guided <= steps:
        raise ValueError('check step counts')
    return steps + guided

if __name__ == '__main__':
    xs = [.15, .50, 1.]
    tests = [
        ('11A RGB', image_bytes(512), 786432),
        ('11A 해상도', image_bytes(1024)/image_bytes(512), 4),
        ('11B 공통 눈금',quant(.15,50)[0],0),
        ('11B 작은 눈금',quant(.15,4)[0],5),
        ('최대 메모리 감소율',round(reduction(1646,713),1),56.7),
        ('디코더 속도 비율',round(2.29/.59,2),3.88),
        ('전체 속도 비율',round(4.60/2.88,2),1.60),
        ('12장 소요 시간 예시',12*7.2,86.4),
        ('12A 중간 배열',image_bytes(32,4,2),8192),
        ('12B 공통 눈금',[quant(v,28.8)[0] for v in xs],[1,2,4]),
        ('12B 개별 눈금',token_codes(xs),[19,64,127]),
        ('모두 0',token_codes([0,0]),[0,0]),
        ('표현 범위 초과',quant(2.26,1)[0],127),
        ('연산 결합 구간',round(reduction(30.1,21.4),1),28.9),
        ('전체 시간 감소율',round(reduction(33.4,15.9),1),52.4),
        ('안내 호출 수',calls(5,2),7)]
    for name, result, expected in tests:
        if not (isclose(result,expected) if isinstance(expected,float) else result==expected):
            raise AssertionError((name,result,expected))
        print(name, result)
    print(len(tests), '개 검증 완료')
