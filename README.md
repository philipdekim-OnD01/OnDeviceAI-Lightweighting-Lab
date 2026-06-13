# OnDeviceAI-Lightweighting-Lab

학생용 On-Device AI 모델 경량화 실습 저장소입니다.

이 저장소는 전체 강의자료가 아니라 실습에 필요한 Jupyter Notebook 코드만 포함합니다. 학생은 이 저장소를 자신의 GitHub 계정으로 fork한 뒤 Colab 또는 GCP GPU 서버에서 실행하면 됩니다.

## 포함 파일

```text
OnDeviceAI-Lightweighting-Lab/
  README.md
  setup-guide.md
  requirements.txt
  notebooks/
    EX_01_Pruning_Whole_Model.ipynb
    EX_02_Pruning_Some_Layer.ipynb
    EX_03_Clustering_Whole_Model.ipynb
    EX_04_Clustering_Some_Layer.ipynb
    EX_05_PTQ_Dynamic_Range.ipynb
    EX_06_PTQ_INT8.ipynb
    EX_07_PTQ_FLOAT16.ipynb
    EX_08_Quantization_Aware_Training.ipynb
    EX_09_Cluster_Preserving_QAT.ipynb
    EX_10_Sparsity_Preserving_QAT.ipynb
    EX_11_Sparsity_and_Cluster_Preserving QAT.ipynb
    EX_12_RPS_Classification_Augmentation_QAT.ipynb
    EX_12_RPS_Classification_Augmentation_QAT_초보자주석.ipynb
    EX_12_RPS_Classification_Augmentation_QAT_ResNet50_초보자주석.ipynb
```

## 실습 목표

- GitHub 저장소를 fork한다.
- 자신의 fork 저장소를 Colab 또는 GCP GPU 서버에서 clone한다.
- MNIST 모델에 Pruning, Clustering, PTQ, QAT를 적용한다.
- 경량화 전후의 정확도와 파일 크기를 비교한다.
- RPS 이미지 분류 모델에 QAT를 적용하고 `.tflite` 모델을 만든다.

## 1. Fork

아래 원본 저장소를 자신의 GitHub 계정으로 fork합니다.

```text
https://github.com/philipdekim-OnD01/OnDeviceAI-Lightweighting-Lab
```

fork 후 자신의 저장소 주소는 보통 다음 형태입니다.

```text
https://github.com/학생아이디/OnDeviceAI-Lightweighting-Lab.git
```

## 2. Clone

GCP GPU 서버 또는 로컬 PC에서 실행합니다.

```bash
mkdir -p ~/workspace
cd ~/workspace
git clone https://github.com/학생아이디/OnDeviceAI-Lightweighting-Lab.git
cd OnDeviceAI-Lightweighting-Lab
code .
```

Colab에서 사용할 경우에는 GitHub 노트북 URL을 열거나, 저장소를 clone해서 노트북을 실행하면 됩니다.

## 3. Python 환경 준비

상세한 개발환경 설정은 `setup-guide.md`를 따릅니다.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 4. 추천 학습 순서

| 순서 | 주제 | 노트북 |
|---:|---|---|
| 1 | 전체 모델 Pruning | `notebooks/EX_01_Pruning_Whole_Model.ipynb` |
| 2 | 일부 레이어 Pruning | `notebooks/EX_02_Pruning_Some_Layer.ipynb` |
| 3 | 전체 모델 Clustering | `notebooks/EX_03_Clustering_Whole_Model.ipynb` |
| 4 | 일부 레이어 Clustering | `notebooks/EX_04_Clustering_Some_Layer.ipynb` |
| 5 | PTQ Dynamic Range | `notebooks/EX_05_PTQ_Dynamic_Range.ipynb` |
| 6 | PTQ INT8 | `notebooks/EX_06_PTQ_INT8.ipynb` |
| 7 | PTQ FLOAT16 | `notebooks/EX_07_PTQ_FLOAT16.ipynb` |
| 8 | QAT | `notebooks/EX_08_Quantization_Aware_Training.ipynb` |
| 9 | Cluster Preserving QAT | `notebooks/EX_09_Cluster_Preserving_QAT.ipynb` |
| 10 | Sparsity Preserving QAT | `notebooks/EX_10_Sparsity_Preserving_QAT.ipynb` |
| 11 | Sparsity and Cluster Preserving QAT | `notebooks/EX_11_Sparsity_and_Cluster_Preserving QAT.ipynb` |
| 12 | RPS QAT 종합 실습 | `notebooks/EX_12_RPS_Classification_Augmentation_QAT_초보자주석.ipynb` |

## 5. 데이터와 저장 경로

MNIST 예제는 Keras 내장 데이터를 사용합니다.

일부 노트북은 baseline 모델을 다음 경로에서 읽습니다.

```text
/content/drive/MyDrive/files/save/baseline_model.h5
```

처음 실습할 때는 `EX_01_Pruning_Whole_Model.ipynb`를 먼저 실행해서 baseline 모델을 저장한 뒤, 이어지는 노트북을 실행하면 흐름이 자연스럽습니다.

RPS 실습은 `RPS_Dataset.zip` 또는 로컬 `RPS_Dataset` 폴더가 필요합니다. 데이터셋은 저장소에 포함하지 않습니다.

## 6. 결과 파일

학습 결과는 환경에 따라 `save/`, `results/`, Google Drive의 `files/save` 등에 생성될 수 있습니다.

대용량 결과 파일은 GitHub에 올리지 않습니다.

```text
*.h5
*.keras
*.tflite
*.zip
results/
save/
```

이 파일들은 `.gitignore`에 포함되어 있습니다.

## 7. GitHub에 결과 push

노트북 수정 내용이나 학습 기록만 push합니다.

```bash
git status
git add notebooks README.md
git commit -m "Run lightweighting lab"
git push origin main
```

대용량 모델 파일(`.h5`, `.keras`, `.tflite`, `.zip`)은 GitHub에 올리지 않습니다.

## 8. 제출 또는 확인 항목

- 자신의 fork 저장소 URL
- 실행한 노트북 이름
- baseline accuracy
- 경량화 후 accuracy
- 생성된 `.tflite` 파일명
- 모델 파일 크기 비교
- push한 commit URL

## 강의자료

개념 설명 자료는 아래 링크에서 확인합니다.

<https://github.com/philipdekim-OnD01/obsidian-vault/tree/ondevice-ai-lightweighting-lecture/CNN20260510/Lecture/OnDeviceAI.RBPI.2026/examples%28COLAB%29/04_Lightweighting/Obsidian_OnDeviceAI_Lightweighting>

