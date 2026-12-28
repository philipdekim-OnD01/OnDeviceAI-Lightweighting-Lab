"""13~14장 교재용 계산. Python 3, 외부 패키지 불필요. 실제 경보용이 아님."""
from math import isclose

def ttc(previous, current, dt):
    """폭과 거리가 반비례하고 일정한 속도로 정면 접근할 때의 남은 시간."""
    if min(previous, current, dt) <= 0:
        raise ValueError("폭과 시간 간격은 양수여야 합니다.")
    if current <= previous:
        return None
    return previous * dt / (current - previous)

def point(u, v, z, cx, cy, fx, fy):
    if min(z, fx, fy) <= 0:
        raise ValueError("깊이와 초점거리를 확인하세요.")
    return (u-cx)*z/fx, (v-cy)*z/fy, z

def iou(a, b):
    return len(a & b)/len(a | b) if a or b else None

if __name__ == "__main__":
    for width in [98, 100, 102, 80]:
        t = ttc(80, width, 0.5)
        print(width, "접근 시간 미산출" if t is None else f"{t:.2f}초", t is not None and t < 2)
    xyz = point(246,147,2,196,147,250,250)
    print("카메라 좌표(m)", xyz)
    a, b = {1,2,3,4}, {2,3,4,5}
    print("점유 IoU", iou(a,b))
    print("초기 비용 회수 최소 장수", int(129.7/(74.33-7.58))+1)
    print(f"호출 감소 {100*(1-43/79):.1f}%, 시간 감소 {100*(1-25561/46793):.1f}%")
    assert ttc(80,100,0.5)==2 and ttc(80,80,0.5) is None
    assert isclose(xyz[0],0.4) and iou(a,b)==0.6 and iou(set(),set()) is None
