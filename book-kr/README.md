# 라즈베리파이 5로 배우는 온디바이스 AI

한국어판 250쪽의 독자용 실습입니다. 모의 기록과 예제 숫자를 사용합니다. 사진, 카메라, 보드 없이 시작할 수 있습니다. 보드의 실제 실행 시간이나 인식률을 새로 측정하지는 않습니다.

## 시작하기

원하는 파일명을 누른 다음 GitHub의 Download raw file 버튼으로 저장하세요. 터미널에서 파일을 저장한 폴더로 이동합니다. Python 3.12에서 확인했습니다. 환경에 따라 python 대신 python3를 사용하세요.

처음에는 별도 패키지가 필요 없는 57쪽을 권합니다.

```sh
python interaction_lab.py
```

첫 두 결과에 [8, 31]과 [8]이 보이면 정상입니다. 같은 손짓에서 두 번째 명령이 사라지는 이유를 55~57쪽에서 확인하세요.

| 범위 | 파일 | 비교할 값 |
|---|---|---|
| 1~4장 | [edge_lab.py](edge_lab.py) | 불량 검출 수, AUC, 순서별 기여, 가중치 갱신 |
| 5~7장 | [interaction_lab.py](interaction_lab.py) | 명령 횟수, 알림 시점, 체류 구간 |
| 8~10장 | [quant_lab.py](quant_lab.py) | 용량 제한, 얼굴 가림, 변경분 크기 |
| 11~12장 | [gen_lab.py](gen_lab.py) | 최대 메모리, 처리 시간, 양자화 오차 |
| 13~14장 | [spatial_lab.py](spatial_lab.py) | 접근 시간, 카메라 좌표, 점유 IoU |

## 1~4장 재현

edge_lab.py만 외부 패키지 두 가지를 사용합니다. 새 가상 환경에서 다음 명령을 실행하세요.

```sh
python -m pip install numpy==2.3.5 scikit-learn==1.7.2
python edge_lab.py
python edge_lab.py seeds
```

기본 시험에서는 회귀 224장, 부스팅 228장입니다. 마지막 명령은 자료 생성 시드를 0~19로 바꿉니다. 시험 상위 400장 기준 부스팅 우세 5회, 동률 2회, 회귀 우세 13회가 나옵니다.

## 나머지 계산

```sh
python quant_lab.py
python gen_lab.py
python spatial_lab.py
```

본문에서 함수를 불러올 때는 이 파일과 같은 폴더에 연습 코드를 저장하세요. 파일 이름은 다르게 지정합니다. 37쪽은 별개의 USB 카메라 예제이며 OpenCV가 필요합니다. 39쪽은 독자가 함수를 연결하는 측정 틀입니다. 13장의 시간 계산은 수학 예시이며 보행 경보 장치로 사용할 수 없습니다.
