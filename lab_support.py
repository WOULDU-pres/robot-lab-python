import argparse
import json
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent


def read_scenario(path):
    """프로젝트 기준 경로에서 시나리오 JSON을 읽는다."""

    path = Path(path)

    if not path.is_absolute():
        path = PROJECT_ROOT / path

    with path.open("r", encoding="utf-8") as file:
        scenario = json.load(file)

    return path, scenario


def run_local(run, default_scenario):
    """학생의 run() 함수를 로컬에서 실행한다."""

    import kantlab
    from kantlab import RobotArm, TurtleBot

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "scenario",
        nargs="?",
        default=default_scenario,
        help="실행할 시나리오 JSON 파일",
    )

    parser.add_argument(
        "--headless",
        action="store_true",
        help="3D 화면 없이 실행",
    )

    args = parser.parse_args()

    path, scenario = read_scenario(args.scenario)

    # --headless를 지정하지 않으면 kantlab의 기본 설정을 사용한다.
    # KANTLAB_HEADLESS 환경 변수도 그대로 적용할 수 있다.
    headless = True if args.headless else None

    print("[KANT Robot Lab Python]")
    print(f"Python: {sys.executable}")
    print(f"Python version: {sys.version.split()[0]}")
    print(f"venv: {sys.prefix != sys.base_prefix}")
    print(f"Environment: {sys.prefix}")
    print(f"kantlab: {kantlab.__file__}")
    print(f"Working directory: {Path.cwd()}")
    print(f"Scenario: {path}")
    print()

    robot_type = scenario["robot"]

    if robot_type == "arm":
        robot = RobotArm(
            scenario=str(path),
            headless=headless,
        )

    elif robot_type == "turtlebot":
        robot = TurtleBot(
            scenario=str(path),
            headless=headless,
        )

    else:
        raise ValueError(f"지원하지 않는 로봇: {robot_type}")

    tasks = scenario["tasks"]

    result = run(robot, tasks)

    print()
    print("[실행 결과]")
    print(f"반환값: {result!r}")

    if robot_type == "arm":
        print(f"로봇팔 위치: {robot.position}")
        print(f"잡고 있는 물품: {robot.holding}")

    else:
        print(f"터틀봇 위치: {robot.pose}")
        print(f"충돌 여부: {robot.collided}")

    print(f"시뮬레이션 시간: {robot.time:.3f} s")

    return result


def execute_arm_plan(arm, plan, carry_z):
    """제공된 작업 계획에 따라 물품 한 개를 옮긴다.

    source와 destination은 물품 중심 좌표이다.
    carry_z는 운반 시 그리퍼 끝점의 절대 높이이다.
    """

    # kantlab README에 명시된 집기 높이 보정값
    grab_z = 0.009

    sx, sy, sz = plan["source"]
    dx, dy, dz = plan["destination"]

    item_id = plan["item_id"]

    if arm.holding is not None:
        raise RuntimeError(
            "작업 시작 전에 그리퍼가 비어 있어야 합니다."
        )

    # 1. 출발 위치 위로 이동
    arm.move_to((sx, sy, carry_z))

    # 2. 물품을 집을 수 있는 높이로 이동
    arm.move_to((sx, sy, sz + grab_z))

    # 3. 물품 집기
    arm.grip(True)

    # 올바른 물품을 잡았는지 확인
    if arm.holding != item_id:
        raise RuntimeError(
            f"집기 실패: 기대 물품={item_id}, "
            f"실제 물품={arm.holding}"
        )

    # 4. 운반 높이로 상승
    arm.move_to((sx, sy, carry_z))

    # 5. 목적지 위로 수평 이동
    arm.move_to((dx, dy, carry_z))

    # 6. 배치 위치로 하강
    arm.move_to((dx, dy, dz + grab_z))

    # 7. 물품 놓기
    arm.grip(False)

    # 8. 그리퍼를 운반 높이로 올린다.
    arm.move_to((dx, dy, carry_z))
