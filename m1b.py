from lab_support import run_local, execute_arm_plan


# [검증 계약]
# 함수 이름과 인자를 변경하지 않는다.
# 새로운 작업 계획 딕셔너리를 반환한다.


def run(arm, tasks):

    # ==========================================
    # [제공 코드] 전체 작업 정보 가져오기
    # ==========================================

    packet = tasks[0]

    selected_index = packet["selected_index"]
    orders = packet["orders"]
    slots_by_kind = packet["slots_by_kind"]
    carry_z = packet["carry_z"]

    print(f"전체 작업 수: {len(orders)}")
    print(f"선택할 작업 인덱스: {selected_index}")

    # ==========================================
    # TODO 1. 처리할 작업 선택
    # ==========================================
    # orders에서 selected_index에 해당하는 요청을 찾는다.
    # 요청에서 작업 ID, 물품 ID, 슬롯 번호를 가져온다.

    order = None
    order_id = None
    item_id = None
    slot_index = None

    # ==========================================
    # TODO 2. 실제 물품 정보 조회
    # ==========================================
    # arm.cubes에서 item_id에 해당하는 정보를 찾는다.
    # 물품 종류와 현재 위치를 가져온다.
    # 출발 위치는 (x, y, z) 튜플로 구성한다.

    item = None
    kind = None
    source = None

    # ==========================================
    # TODO 3. 새로운 목적지 결정
    # ==========================================
    # slots_by_kind에서 물품 종류에 해당하는 목록을 찾는다.
    # slot_index에 해당하는 좌표를 튜플로 변환한다.

    slots = None
    destination = None

    # ==========================================
    # TODO 4. 새로운 작업 계획 만들기
    # ==========================================
    # 기존 order를 변경하지 않는다.
    # 지정된 다섯 개의 키를 가진 새 딕셔너리를 작성한다.

    plan = None

    # ==========================================
    # TODO 5. 작업 계획 실행
    # ==========================================
    # execute_arm_plan()을 호출한다.
    # arm, plan, carry_z를 전달한다.


    # ==========================================
    # [제공 코드] 실행 결과 및 반환
    # ==========================================

    print(f"기존 작업 요청: {order}")
    print(f"새로운 작업 계획: {plan}")

    return plan


# [제공 코드] 수정하지 않는다.

if __name__ == "__main__":
    run_local(run, "scenarios/m1b.json")
