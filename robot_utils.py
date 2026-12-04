# ==========================================
# KANT Robot Lab Python
# M1-D 공통 기능 모듈
# ==========================================
#
# [검증 계약]
# 함수 이름, 인자, 반환 형식을 유지한다.
# 이 모듈에서는 로봇을 생성하거나 움직이지 않는다.


def convert_position(raw_position, unit):

    # ==========================================
    # TODO 1. 단위별 변환 계수 결정
    # ==========================================
    # m, cm, mm의 올바른 변환 계수를 작성한다.

    scale_by_unit = {
        "m": 1.0,
        "cm": None,
        "mm": None,
    }

    # [제공 코드] 지원하지 않는 단위 처리

    if unit not in scale_by_unit:
        raise ValueError(f"지원하지 않는 단위: {unit}")

    scale_to_m = scale_by_unit[unit]

    raw_x, raw_y, raw_z = raw_position

    # ==========================================
    # TODO 2. 좌표 변환 및 반환
    # ==========================================
    # M1-A에서 작성한 코드를 활용한다.
    # 숫자를 float로 변환하고 변환 계수를 적용한다.
    # 세 좌표를 튜플로 구성한다.

    try:

        x_m = None
        y_m = None
        z_m = None

        target = None

    except ValueError as exc:
        # [제공 코드] 숫자 변환 오류 처리
        raise ValueError(
            "좌표를 숫자로 변환할 수 없습니다."
        ) from exc

    return target


def build_plan(order, cubes, slots_by_kind, slot_unit):

    # [제공 코드] M1-B에서 작성한 물품 조회 기능

    item_id = order["item_id"]
    slot_index = order["slot_index"]

    item = cubes[item_id]

    kind = item["kind"]
    source = tuple(item["position"])

    # ==========================================
    # TODO 3. 적재 위치 조회 및 변환
    # ==========================================
    # 물품 종류와 슬롯 번호를 이용하여
    # 원본 적재 위치를 가져온다.
    #
    # 위에서 작성한 convert_position()을 호출하여
    # 적재 위치를 미터 단위 좌표로 변환한다.

    raw_destination = None
    destination = None

    # [제공 코드] 새로운 작업 계획 구성

    plan = {
        "id": order["id"],
        "item_id": item_id,
        "kind": kind,
        "source": source,
        "destination": destination,
    }

    return plan


def choose_speed(ranges, settings):

    # [제공 코드] 이동 조건 조회

    stop_distance = settings["stop_distance"]
    slow_distance = settings["slow_distance"]

    slow_speed = settings["slow_speed"]
    cruise_speed = settings["cruise_speed"]

    # ==========================================
    # TODO 4. 전방 거리 계산
    # ==========================================
    # M1-C에서 작성한 센서 처리 코드를 활용한다.

    front = []
    front_distance = None

    # ==========================================
    # TODO 5. 이동 속도 결정 및 반환
    # ==========================================
    # 거리 조건에 따라 정지, 감속, 정상 이동을 결정한다.
    # 결정된 속도는 출력만 하는 것이 아니라 반환한다.

    linear = None

    return linear
