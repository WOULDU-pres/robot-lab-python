from lab_support import run_local, execute_arm_plan


# ==========================================
# TODO 6. 공통 모듈에서 함수 가져오기
# ==========================================
# robot_utils에서 build_plan을 import한다.


# [검증 계약]
# run(arm, tasks)의 이름과 인자를 유지한다.
# status, plan, error를 갖는 딕셔너리를 반환한다.


def run(arm, tasks):

    # [제공 코드] 작업 데이터 읽기

    packet = tasks[0]

    selected_index = packet["selected_index"]
    orders = packet["orders"]
    slots_by_kind = packet["slots_by_kind"]
    slot_unit = packet["slot_unit"]
    carry_z = packet["carry_z"]

    order = orders[selected_index]

    print(f"선택한 작업: {order['id']}")
    print(f"적재 좌표 단위: {slot_unit}")

    # ==========================================
    # TODO 7. 공통 함수를 사용하여 계획 생성
    # ==========================================
    # build_plan()에 필요한 네 인자를 전달한다.
    # 만들어진 계획을 plan에 저장한다.

    try:

        plan = None

    except ValueError as exc:

        # ======================================
        # TODO 8. 잘못된 입력 처리
        # ======================================
        # status: "invalid_input"
        # plan: None
        # error: 실제 예외 메시지를 문자열로 저장
        #
        # 지정된 딕셔너리를 반환하여
        # 아래 로봇 실행 코드로 진행하지 않게 한다.

        return None

    # [제공 코드] 정상적으로 생성된 계획 실행
    # 이 부분은 위의 입력 오류 처리 범위 밖에 둔다.

    execute_arm_plan(arm, plan, carry_z)

    print(f"완료한 작업 계획: {plan}")

    return {
        "status": "completed",
        "plan": plan,
        "error": None,
    }


# [제공 코드] 수정하지 않는다.

if __name__ == "__main__":
    run_local(run, "scenarios/m1d.json")
