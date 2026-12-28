"""5~7장용 모의 기록. Python 3 표준 라이브러리만 사용한다.
학생 프로젝트의 주요 규칙을 독자용으로 단순화했다. 실제 장치나 개인정보를 사용하지 않는다.
"""
from itertools import groupby

def remote(frames, rearm=True, fps=15):
    """확정된 명령의 프레임 번호(1부터)를 반환한다."""
    if fps <= 0:
        raise ValueError("fps must be positive")
    previous, last, fired = None, None, []
    samples = (label if score >= .75 else None for label, score in frames)
    i = 0
    for label, group in groupby(samples):
        run = 0
        for _ in group:
            i += 1
            run += 1
            if run < 8 or label is None:
                continue
            if label in ('palm', 'none'):
                previous = None
            elif (not rearm or previous != label) and (last is None or i-last > 1.5*fps):
                previous, last, run = label, i, 0
                fired.append(i)
    return fired

def alerts(trace, require_now=False, step=.5):
    """한 종류의 자세 문제만 관찰한다. 경고가 표시된 모든 시각을 반환한다."""
    start = last = None
    active = False
    times = []
    for i, seen in enumerate(trace):
        now = i * step
        if seen:
            if start is None:
                start = now
            last = now
        elif last is not None and now-last >= 1.5:
            start = last = None
            active = False
        if start is not None and now-start >= 3 and (seen or not require_now):
            active = True
        if active:
            times.append(now)
    return times

def visits(rows, grace, name='A'):
    """단일 인물, 관측 갱신 후 만료 판정. 마지막 관측으로 구간을 닫는다."""
    start = last = None
    intervals = []
    for now, who in rows:
        if who == name:
            if start is None:
                start = now
            last = now
        elif last is not None and now-last > grace:
            intervals.append((start, last))
            start = last = None
    if start is not None:
        intervals.append((start, last))
    return intervals

if __name__ == '__main__':
    held = [('point', .9)] * 45
    idle = [('none', .9)]
    trace = [1]*6 + [0]*3
    rows = [(0,'A'),(20,'A'),(51,''),(60,'A'),(80,'A')]
    cases = [
        ('5장 유지', remote(held, False), [8,31]),
        ('5장 재무장', remote(held), [8]),
        ('5장 한 장 대기', remote(held[:24]+idle+held[:12]), [8]),
        ('5장 여덟 장 대기', remote(held[:24]+idle*8+held[:12]), [8,40]),
        ('5장 낮은 점수', remote(held[:3]+[('point',.74)]+held[:8]), [12]),
        ('6장 원래 규칙', alerts(trace), [3.0,3.5]),
        ('6장 수정안', alerts(trace,True), []),
        ('6장 지속', alerts([1]*7,True), [3.0]),
        ('7장 30초', visits(rows,30), [(0,20),(60,80)]),
        ('7장 45초', visits(rows,45), [(0,80)]),
        ('7장 빈 화면 누락', visits(rows[:2]+rows[3:],30), [(0,80)]),
        ('7장 정확히 30초', visits([(0,'A'),(30,''),(31,'A')],30), [(0,31)])]
    for label, actual, expected in cases:
        assert actual == expected, (label, actual, expected)
        print(label, actual)
