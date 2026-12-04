import math

from lab_support import run_local
from robot_utils import choose_speed


# ==========================================
# [제공 코드] 위치 및 방향의 완료 기준
# ==========================================

POSITION_EPS = 1e-6
ANGLE_EPS = 1e-6


# ==========================================
# [제공 코드] 방향 및 거리 계산 함수
# ==========================================
# 아래 함수들은 계산만 수행한다.
# 로봇을 생성하거나 움직이지 않는다.


def heading_angle(heading):

    headings = {
        "E": 0.0,
        "N": math.pi / 2,
        "W": math.pi,
        "S": -math.pi / 2,
    }

    return headings[heading]


def angle_error(current_yaw, target_yaw):
    """목표 방향까지의 최단 회전 각도를 반환한다."""

    return (
        (target_yaw - current_yaw + math.pi)
        % (2 * math.pi)
        - math.pi
    )


def turn_command(error, dt, turn_speed):
    """남은 각도와 최대 회전 속도를 고려한다."""

    return max(
        -turn_speed,
        min(turn_speed, error / dt),
    )


def remaining_distance(pose, goal, target_yaw):
    """목표 방향의 경로를 따라 남은 거리를 반환한다."""

    x, y, yaw = pose

    goal_x, goal_y = goal

    dx = goal_x - x
    dy = goal_y - y

    return (
        dx * math.cos(target_yaw)
        + dy * math.sin(target_yaw)
    )


def position_reached(pose, goal):

    return (
        abs(pose[0] - goal[0]) <= POSITION_EPS
        and abs(pose[1] - goal[1]) <= POSITION_EPS
    )


# ==========================================
# [제공 코드] 작업 결과 생성 함수
# ==========================================


def make_result(status, steps, completed_segments):

    return {
        "status": status,
        "steps": steps,
        "completed_segments": completed_segments,
    }


# ==========================================
# [검증 계약] 전체 배송 프로그램
# ==========================================
# 함수 이름과 인자를 유지한다.
#
# 반환 형식:
# {
#     "status": str,
#     "steps": int,
#     "completed_segments": list,
# }


def run(bot, tasks):

    # [제공 코드] 작업 설정 읽기

    task = tasks[0]

    segments = task["segments"]

    turn_speed = task["turn_speed"]
    max_steps = task["max_steps"]
    wait_limit_steps = task["wait_limit_steps"]

    steps = 0
    completed_segments = []

    # [제공 코드] 배송 구간 순회

    for segment in segments:

        segment_id = segment["id"]
        goal = segment["goal"]

        target_yaw = heading_angle(
            segment["heading"]
        )

        wait_steps = 0

        print(f"배송 구간 시작: {segment_id}")
        print(f"목표 위치: {goal}")
        print(f"이동 방향: {segment['heading']}")

        # [제공 코드] 현재 구간 반복 실행

        while True:

            # [제공 코드] 충돌 확인

            if bot.collided:

                return make_result(
                    "collision",
                    steps,
                    completed_segments,
                )

            # [제공 코드] 현재 위치와 방향 확인

            pose = bot.pose

            error = angle_error(
                pose[2],
                target_yaw,
            )

            remaining = remaining_distance(
                pose,
                goal,
                target_yaw,
            )

            # ==================================
            # TODO 1. 현재 구간 완료 여부
            # ==================================
            # 위치와 방향이 모두 허용 범위 안이면
            # 완료 목록에 ID를 추가하고 break한다.
            #
            # 아래 False를 올바른 조건으로 바꾼다.

            if False:

                completed_segments.append(segment_id)

                print(f"구간 완료: {segment_id}")

                break

            # ==================================
            # TODO 2. 연속 정지 대기 제한
            # ==================================
            # 연속 대기 횟수가 제한에 도달했다면
            # wait_limit 결과를 반환한다.

            if False:

                return make_result(
                    "wait_limit",
                    steps,
                    completed_segments,
                )

            # [제공 코드] 전체 실행 단계 제한

            if steps >= max_steps:

                return make_result(
                    "step_limit",
                    steps,
                    completed_segments,
                )

            # ==================================
            # TODO 3. 최신 센서 데이터 읽기
            # ==================================

            ranges = None

            # [제공 코드] 이번 단계의 명령 초기화

            linear = 0.0
            angular = 0.0

            # ==================================
            # TODO 4. 제자리 회전 판단 및 명령
            # ==================================
            # 목표 방향과 차이가 허용 범위를 넘으면
            # 제자리 회전 명령을 계산한다.
            #
            # 아래 False와 angular를 수정한다.

            if False:

                angular = 0.0

                wait_steps = 0

            else:

                # ==============================
                # TODO 5. 직진 속도 결정
                # ==============================
                # choose_speed()를 호출하여
                # 장애물 기준 허용 속도를 가져온다.
                #
                # 목표까지 남은 거리를 고려하여
                # 실제 선속도를 결정한다.

                allowed_speed = 0.0

                linear = 0.0

                # ==============================
                # TODO 6. 연속 대기 횟수 갱신
                # ==============================
                # 장애물로 정지하면 1 증가한다.
                # 다시 이동하면 0으로 초기화한다.

                if False:
                    wait_steps += 1
                else:
                    wait_steps = 0

            # [제공 코드] 실제 로봇 이동

            bot.step(linear, angular)

            steps += 1

    # [제공 코드] 모든 구간 완료

    return make_result(
        "arrived",
        steps,
        completed_segments,
    )


# [제공 코드] 수정하지 않는다.

if __name__ == "__main__":
    run_local(run, "scenarios/m3.json")
