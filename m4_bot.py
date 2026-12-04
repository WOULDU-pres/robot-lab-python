from lab_support import run_local


# ==========================================
# TODO 2. 논리 오류 재현 및 수정
# ==========================================
# 정상 입력에서는 프로그램이 실행된다.
# 거리 조건의 경계값을 직접 검사한다.
# 실제 반환값과 기대값을 비교하여
# 잘못된 동작의 원인을 찾아 수정한다.


# ==========================================
# [검증 계약] 이동 속도 판단 함수
# ==========================================
# 360개 센서 데이터와 설정을 받아
# 선속도를 반환한다.
#
# 입력 데이터는 변경하지 않는다.
# 로봇을 생성하거나 움직이지 않는다.


def decide_speed(ranges, settings):

    # [제공 코드] 입력 데이터 개수 확인

    if len(ranges) != 360:

        raise ValueError(
            "LiDAR 데이터는 360개여야 합니다."
        )

    stop_distance = settings["stop_distance"]
    slow_distance = settings["slow_distance"]

    slow_speed = settings["slow_speed"]
    cruise_speed = settings["cruise_speed"]

    front = ranges[340:] + ranges[:21]

    front_distance = min(front)

    if front_distance < stop_distance:

        return 0.0

    elif front_distance <= slow_distance:

        return slow_speed

    else:

        return cruise_speed


# ==========================================
# [검증 계약] 실제 로봇 실행 프로그램
# ==========================================
# 반환 형식:
# {
#     "steps": int,
#     "speeds": list,
#     "pose": tuple,
#     "collided": bool,
# }


def run(bot, tasks):

    task = tasks[0]

    step_count = task["steps"]

    speeds = []

    for _ in range(step_count):

        if bot.collided:
            break

        ranges = bot.scan()

        linear = decide_speed(
            ranges,
            task,
        )

        bot.step(linear, 0.0)

        speeds.append(linear)

        print(
            f"step={len(speeds)}, "
            f"v={linear:.6f}, "
            f"pose={bot.pose}"
        )

    return {
        "steps": len(speeds),
        "speeds": speeds,
        "pose": bot.pose,
        "collided": bot.collided,
    }


# [제공 코드] 직접 실행할 때만 로봇 생성

if __name__ == "__main__":
    run_local(run, "scenarios/m4_bot.json")
