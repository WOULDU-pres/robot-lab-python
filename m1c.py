from lab_support import run_local


# [검증 계약]
# 함수 이름과 인자를 변경하지 않는다.
# {"status": str, "steps": int} 형식으로 반환한다.


def run(bot, tasks):

    # ==========================================
    # [제공 코드] 작업 조건 읽기
    # ==========================================

    task = tasks[0]

    goal_x = task["goal_x"]
    max_steps = task["max_steps"]

    stop_distance = task["stop_distance"]
    slow_distance = task["slow_distance"]

    slow_speed = task["slow_speed"]
    cruise_speed = task["cruise_speed"]

    steps = 0

    print(f"목표 x좌표: {goal_x} m")
    print(f"최대 실행 단계: {max_steps}")

    # ==========================================
    # [제공 코드] 반복문 기본 골격
    # ==========================================

    while steps < max_steps and not bot.collided:

        # ======================================
        # TODO 1. 목적지 도달 여부 확인
        # ======================================
        # 현재 x좌표가 goal_x 이상이면
        # 반복문을 종료한다.


        # ======================================
        # TODO 2. 전방 센서 데이터 읽기
        # ======================================
        # 매번 새로운 센서 데이터를 읽는다.
        # 340~359번과 0~20번 값을 연결한다.
        # 전방 최솟값을 구한다.

        ranges = None
        front = None
        front_distance = None

        # ======================================
        # TODO 3. 이동 속도 결정
        # ======================================
        # 전방 최소 거리에 따라
        # 정지, 감속, 정상 이동을 결정한다.

        linear = None


        # ======================================
        # TODO 4. 이동 명령 실행
        # ======================================
        # 결정한 선속도로 한 시간 단계 이동한다.
        # 각속도는 0이다.


        # [제공 코드] 실행 단계 기록

        steps += 1

    # ==========================================
    # [제공 코드] 종료 상태 결정
    # ==========================================

    if bot.collided:
        status = "collision"

    elif bot.pose[0] >= goal_x:
        status = "arrived"

    else:
        status = "step_limit"

    print(f"종료 상태: {status}")
    print(f"실행 단계: {steps}")

    return {
        "status": status,
        "steps": steps,
    }


# [제공 코드] 수정하지 않는다.

if __name__ == "__main__":
    run_local(run, "scenarios/m1c.json")
