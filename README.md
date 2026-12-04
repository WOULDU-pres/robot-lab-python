# Robot Lab Python

KANT 5강 Python 실습 프로젝트입니다. kantlab은 로봇팔 OpenMANIPULATOR-X와 터틀봇 TurtleBot3 Burger 시뮬레이터입니다. 이 시뮬레이터로 미션 M0~M4를 풉니다.
미션 안내는 https://kant-robot.vercel.app/lab/5/ 에 있습니다.

## 시작하기

미션 안내문 M0과 같은 순서입니다.

1. 이 저장소에서 `Use this template` → `Create a new repository`로 내 계정에 저장소를 만듭니다.
2. 내 노트북의 로컬 터미널에서 내 저장소를 가져오고, 가상환경을 만들어 kantlab을 설치한 뒤 M0을 검증합니다.

```bash
git clone <내 저장소 주소> robot_lab_python
cd robot_lab_python
python3 --version                    # 수업 기준은 3.12
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --no-index --find-links wheels -r requirements.txt
python -m kantlab doctor             # READY가 나오면 준비 끝
python -m kantlab check m0
```

VS Code에서 Python 인터프리터를 고를 때도 `.venv`를 고릅니다.

## 채점 결과

`python -m kantlab check <미션>`을 처음 실행하면 이름을 묻습니다. 강사가 알아볼 수 있게 실명으로 적습니다. 이름은 `.kantlab/student.json`에 저장되고 Git에는 올라가지 않습니다.
검증이 끝날 때마다 미션별 PASS/FAIL, 실패한 검사 ID, 미션 파일의 지문(파일 내용으로 계산한 짧은 값)이 강사 화면으로 갑니다. 코드 내용은 보내지 않습니다. 이름을 바꾸려면 `python -m kantlab name`을 실행합니다.
인터넷이 없어도 check는 똑같이 검증합니다. 보내지 못한 결과는 인터넷에 연결한 뒤 같은 check를 다시 실행하면 다시 보냅니다.

## 파일 구성

| 파일·폴더 | 내용 |
| --- | --- |
| `m0.py` ~ `m4_bot.py` | 미션 파일. TODO를 채웁니다 (M0은 고치지 않습니다) |
| `robot_utils.py` | M1-D에서 만드는 작업 함수 모듈 |
| `lab_support.py` | 실행 도우미. 고치지 않습니다 |
| `scenarios/` | 미션 시나리오 JSON |
| `notebooks/` | 5.6 Jupyter 실험 |
| `wheels/` | kantlab 설치 파일 (인터넷 없이 설치) |
