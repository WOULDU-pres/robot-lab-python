from lab_support import run_local, execute_arm_plan
from robot_utils import build_plan


# ==========================================
# TODO 1. 실행 오류 재현 및 수정
# ==========================================
# 먼저 프로그램을 실행한다.
# Traceback과 전달된 작업 데이터를 확인한다.
# 오류의 실제 원인을 찾아 필요한 부분을 수정한다.


# ==========================================
# [제공 코드] 실제 배치 위치 비교
# ==========================================


def position_close(actual, expected, tolerance=0.003):

    return (
        abs(actual[0] - expected[0]) <= tolerance
        and abs(actual[1] - expected[1]) <= tolerance
        and abs(actual[2] - expected[2]) <= tolerance
    )


# ==========================================
# [검증 계약]
# run(arm, tasks)의 이름과 인자를 유지한다.
#
# 반환 형식:
# {
#     "status": str,
#     "plan": dict,
#     "actual_position": tuple,
# }
# ==========================================


def run(arm, tasks):

    packet = tasks[0]

    orders = packet["orders"]

    selected_index = packet["selected_index"]

    slots_by_kind = packet["slots_by_kind"]
    slot_unit = packet["slot_unit"]
    carry_z = packet["carry_z"]

    order = orders[selected_index]

    print(f"선택한 작업 요청: {order}")

    plan_order = {
        "id": order["id"],
        "item_id": order["id"],
        "slot_index": order["slot_index"],
    }

    plan = build_plan(
        plan_order,
        arm.cubes,
        slots_by_kind,
        slot_unit,
    )

    print(f"생성된 작업 계획: {plan}")

    execute_arm_plan(
        arm,
        plan,
        carry_z,
    )

    # [제공 코드] 실제 물품 배치 결과 확인

    actual_position = tuple(
        arm.cubes[plan["item_id"]]["position"]
    )

    expected_position = plan["destination"]

    if (
        arm.holding is None
        and position_close(
            actual_position,
            expected_position,
        )
    ):
        status = "completed"

    else:
        status = "placement_failed"

    return {
        "status": status,
        "plan": plan,
        "actual_position": actual_position,
    }


# [제공 코드] 직접 실행할 때만 로봇 생성

if __name__ == "__main__":
    run_local(run, "scenarios/m4_arm.json")
