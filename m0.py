from lab_support import run_local


# [제공 코드]
# M0에서는 아래 Python 코드를 수정하지 않는다.


def run(robot, tasks):
    task = tasks[0]

    if task["robot"] == "arm":
        # 목표 위치로 로봇팔을 이동시킨다.
        target = tuple(task["target"])
        robot.move_to(target)

        return {
            "position": robot.position,
            "holding": robot.holding,
        }

    elif task["robot"] == "turtlebot":
        # LiDAR 측정값을 읽는다.
        ranges = robot.scan()

        # 시나리오에서 지정한 횟수만큼 이동한다.
        for _ in range(task["steps"]):
            robot.step(
                task["linear"],
                task["angular"],
            )

        return {
            "pose": robot.pose,
            "collided": robot.collided,
            "scan_count": len(ranges),
        }

    raise ValueError("지원하지 않는 로봇 종류입니다.")


# [제공 코드] 직접 실행할 때만 로봇을 생성한다.

if __name__ == "__main__":
    run_local(run, "scenarios/m0_arm.json")
