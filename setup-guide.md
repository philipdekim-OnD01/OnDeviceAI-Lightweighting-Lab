# 개발환경 설정 가이드

이 문서는 `OnDeviceAI-Lightweighting-Lab` 실습용 개발환경을 빠르게 만드는 방법을 정리한 파일입니다.

## 1. 대상

- Colab에서 노트북을 실행하는 학생
- GCP GPU 서버에 접속해서 VSCode로 실습하는 학생
- 로컬 PC에서 TensorFlow 실습 환경을 구성하는 학생

## 2. 준비물

- Git
- Python 3.10 이상
- VSCode 또는 Jupyter Notebook
- 저장소 복제본

## 3. 가상환경 만들기

저장소 루트에서 아래 순서로 실행합니다.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

## 4. 패키지 설치

```bash
python -m pip install -r requirements.txt
```

노트북 커널로 등록하면 VSCode에서 선택하기 쉽습니다.

```bash
python -m ipykernel install --user --name ondevice-lightweighting-lab --display-name "Python (ondevice-lightweighting-lab)"
```

## 5. VSCode에서 확인

1. 저장소를 VSCode로 엽니다.
2. 노트북 파일을 엽니다.
3. 커널을 `.venv` 또는 `Python (ondevice-lightweighting-lab)`으로 바꿉니다.
4. 첫 셀을 실행해서 `tensorflow`, `tensorflow_model_optimization`, `numpy` import가 되는지 확인합니다.

## 6. Colab에서 실행

Colab에서는 각 노트북 첫 부분의 설치 셀을 실행합니다.

```python
!pip install tensorflow-model-optimization
```

설치 후에는 런타임을 다시 시작해야 정상 동작하는 경우가 많습니다.

## 7. 자주 쓰는 점검 명령

```bash
which python
python --version
python -m pip list | head
```

GPU 서버인지 확인할 때는 아래를 사용합니다.

```bash
nvidia-smi
```

## 8. 문제 해결

- `ModuleNotFoundError`가 나면 가상환경이 활성화되었는지 먼저 확인합니다.
- `tensorflow_model_optimization` import 오류가 나면 설치 후 런타임 또는 커널을 재시작합니다.
- baseline 모델을 찾지 못하면 `EX_01`을 먼저 실행했는지 확인합니다.
- RPS 데이터셋을 찾지 못하면 데이터셋 zip 또는 폴더 경로를 확인합니다.

## 9. 사용 순서 요약

1. 저장소 fork
2. 저장소 clone
3. `.venv` 생성
4. 패키지 설치
5. 커널 등록
6. 노트북 실행

