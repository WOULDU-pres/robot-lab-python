from lab_support import run_local


# ==========================================
# TODO 9. 공통 모듈에서 함수 가져오기
# ==========================================
# robot_utils에서 choose_speed를 import한다.


# [검증 계약]
# run(bot, tasks)의 이름과 인자를 유지한다.
# {"status": str, "steps": int} 형식으로 반환한다.


def run(bot, tasks):

    # [제공 코드] M1-C에서 작성한 배송 프로그램

    task = tasks[0]

    goal_x = task["goal_x"]
    max_steps = task["max_steps"]

    steps = 0

    print(f"목표 x좌표: {goal_x} m")
    print(f"최대 실행 단계: {max_steps}")

    while steps < max_steps and not bot.collided:

        if bot.pose[0] >= goal_x:
            break

        ranges = bot.scan()

        # ======================================
        # TODO 10. 공통 함수로 이동 속도 결정
        # ======================================
        # choose_speed()에 ranges와 task를 전달한다.
        # 반환된 선속도를 linear에 저장한다.

        linear = 0.0

        # [제공 코드] 결정된 속도를 실제로 적용

        bot.step(linear, 0.0)

        steps += 1

    # [제공 코드] 종료 상태 판단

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
