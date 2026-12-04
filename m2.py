from lab_support import run_local
from robot_utils import build_plan


# ==========================================
# [제공 코드] 좌표 비교 기능
# ==========================================
# 물품 중심의 실제 위치와 기대 위치를 비교한다.
# 세 좌표 모두 허용 오차 이내여야 한다.


def position_close(actual, expected, tolerance=0.003):

    return (
        abs(actual[0] - expected[0]) <= tolerance
        and abs(actual[1] - expected[1]) <= tolerance
        and abs(actual[2] - expected[2]) <= tolerance
    )


# ==========================================
# [검증 계약] 물품 한 개 운반
# ==========================================
# 함수 이름과 인자를 유지한다.
#
# 반환 상태:
# "completed"
# "unreachable"
# "grip_failed"
# "placement_failed"


def move_one(arm, plan, carry_z):

    # [제공 코드] 작업 계획에서 좌표 가져오기

    item_id = plan["item_id"]

    sx, sy, sz = plan["source"]
    dx, dy, dz = plan["destination"]

    grab_z = 0.009

    # [제공 코드] 이동에 필요한 네 개의 좌표

    source_above = (sx, sy, carry_z)

    pick_position = (sx, sy, sz + grab_z)

    destination_above = (dx, dy, carry_z)

    place_position = (dx, dy, dz + grab_z)

    waypoints = [
        source_above,
        pick_position,
        destination_above,
        place_position,
    ]

    # ==========================================
    # TODO 1. 이동 가능 여부 확인
    # ==========================================
    # waypoints를 반복하며 can_reach()로 검사한다.
    # 도달할 수 없는 위치가 하나라도 있다면
    # "unreachable"을 반환한다.


    # ==========================================
    # TODO 2. 물품 집기 및 성공 확인
    # ==========================================
    # 출발 위치 위로 이동한다.
    # 집기 위치로 이동한다.
    # 그리퍼를 닫는다.
    #
    # arm.holding을 이용하여 실제 집기 결과를 확인한다.
    #
    # 집기 실패 시:
    # 그리퍼를 열고 출발 위치 위로 복귀한다.
    # "grip_failed"를 반환한다.


    # ==========================================
    # TODO 3. 물품 운반 및 배치
    # ==========================================
    # 출발 위치 위로 상승한다.
    # 목적지 위로 이동한다.
    # 배치 위치로 하강한다.
    # 그리퍼를 연다.
    # 목적지 위로 복귀한다.


    # ==========================================
    # TODO 4. 실제 배치 결과 확인
    # ==========================================
    # arm.cubes에서 물품의 현재 위치를 다시 읽는다.
    #
    # position_close()로 실제 위치와 목표 위치를 비교한다.
    # 그리퍼도 비어 있어야 한다.
    #
    # 성공하면 "completed"를 반환한다.
    # 실패하면 "placement_failed"를 반환한다.

    return "not_implemented"


# ==========================================
# [검증 계약] 전체 작업 관리자
# ==========================================
# run(arm, tasks)의 이름과 인자를 유지한다.
#
# 반환 형식:
# {
#     "results": list,
#     "completed_ids": set,
#     "used_slots": dict
# }


def run(arm, tasks):

    # [제공 코드] 전체 작업 정보 가져오기

    packet = tasks[0]

    orders = packet["orders"]

    slots_by_kind = packet["slots_by_kind"]
    slot_unit = packet["slot_unit"]
    carry_z = packet["carry_z"]

    # [제공 코드] 작업 결과 및 상태 초기화

    results = []

    completed_ids = set()

    used_slots = {}

    for kind in slots_by_kind:
        used_slots[kind] = 0

    # [제공 코드] 작업 요청 순회

    for order in orders:

        item_id = order["item_id"]

        # 이번 작업의 결과를 담을 새로운 딕셔너리

        result = {
            "id": order["id"],
            "item_id": item_id,
            "status": None,
            "slot_index": None,
        }

        results.append(result)

        print(f"작업 시작: {order['id']} / {item_id}")

        # ======================================
        # TODO 5. 이미 처리한 물품 확인
        # ======================================
        # 완료 집합에 포함된 물품이라면
        # result["status"]를 "duplicate"로 설정한다.
        # 다음 작업으로 넘어간다.


        # ======================================
        # TODO 6. 종류별 슬롯 선택
        # ======================================
        # arm.cubes에서 현재 물품 정보를 가져온다.
        # 물품 종류를 확인한다.
        # 해당 종류의 다음 슬롯 번호를 결정한다.
        #
        # 사용할 슬롯이 없다면
        # result["status"]를 "no_slot"으로 설정한다.
        # 다음 작업으로 넘어간다.

        cubes = arm.cubes

        kind = None
        slot_index = None

        # ======================================
        # [제공 코드] 새로운 요청 만들기
        # ======================================
        # 원본 order에는 슬롯 번호를 추가하지 않는다.

        plan_order = {
            "id": order["id"],
            "item_id": item_id,
            "slot_index": slot_index,
        }

        result["slot_index"] = slot_index

        # ======================================
        # TODO 7. 공통 작업 계획 생성
        # ======================================
        # build_plan()에 필요한 인자를 전달한다.

        plan = None

        # ======================================
        # TODO 8. 개별 운반 함수 실행
        # ======================================
        # move_one()을 호출한다.
        # 반환된 작업 상태를 status에 저장한다.

        status = None

        result["status"] = status

        # ======================================
        # TODO 9. 성공한 작업만 상태 갱신
        # ======================================
        # status가 "completed"인 경우에만
        # 완료 집합에 물품 ID를 추가한다.
        # 해당 종류의 사용 완료 슬롯 수를 증가시킨다.


        print(f"작업 결과: {result}")

    # [제공 코드] 전체 작업 결과 반환

    print(f"완료된 물품: {completed_ids}")
    print(f"종류별 사용 슬롯 수: {used_slots}")

    return {
        "results": results,
        "completed_ids": completed_ids,
        "used_slots": used_slots,
    }


# [제공 코드] 수정하지 않는다.

if __name__ == "__main__":
    run_local(run, "scenarios/m2.json")
