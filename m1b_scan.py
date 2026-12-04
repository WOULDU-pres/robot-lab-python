from lab_support import run_local


# [제공 코드]
# 짧은 자료구조 실험용 파일이다.


def run(bot, tasks):

    # [제공 코드] 360개 LiDAR 거리값 읽기

    ranges = bot.scan()

    print(f"전체 센서 데이터 수: {len(ranges)}")

    # ==========================================
    # TODO 1. 전방 거리 데이터 가져오기
    # ==========================================
    # 340~359번과 0~20번 거리값을 가져온다.
    # 두 리스트를 연결한다.

    front = []

    # [제공 코드] 결과 확인

    print(f"전방 데이터 수: {len(front)}")

    return front


if __name__ == "__main__":
    run_local(run, "scenarios/m1c.json")
