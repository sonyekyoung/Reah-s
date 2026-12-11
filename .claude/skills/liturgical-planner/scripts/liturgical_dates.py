"""한 해의 주요 전례일(한국 천주교 기준)을 계산해 표로 출력한다.

사용법:  python3 liturgical_dates.py 2027

부활 대축일은 그레고리력 계산법(익명의 그레고리력 알고리즘)으로 구하고,
나머지 움직이는 축일은 부활과 성탄을 기준으로 계산한다.
한국 교회는 주님 승천 대축일과 그리스도의 성체 성혈 대축일을 주일로 옮겨 지낸다.
결과는 기획용이다. 실제 전례는 매일미사 또는 주교회의 전례력으로 다시 확인한다.
"""

import sys
from datetime import date, timedelta

WEEKDAYS = "월화수목금토일"


def easter(year: int) -> date:
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month, day = divmod(h + l - 7 * m + 114, 31)
    return date(year, month, day + 1)


def next_sunday_on_or_after(d: date) -> date:
    return d + timedelta(days=(6 - d.weekday()) % 7)


def advent_first_sunday(year: int) -> date:
    # 성탄 전 네 번째 주일 = 11월 27일~12월 3일 사이의 주일
    return next_sunday_on_or_after(date(year, 11, 27))


def epiphany_korea(year: int) -> date:
    # 한국: 1월 2일~8일 사이의 주일
    return next_sunday_on_or_after(date(year, 1, 2))


def baptism_of_lord(year: int) -> date:
    ep = epiphany_korea(year)
    if ep.day >= 7:  # 공현이 1월 7일이나 8일이면 다음 날(월요일)
        return ep + timedelta(days=1)
    return ep + timedelta(days=7)


def holy_family(year: int) -> date:
    # 성탄 팔일 축제 안의 주일, 없으면 12월 30일
    for day in range(26, 32):
        d = date(year, 12, day)
        if d.weekday() == 6:
            return d
    return date(year, 12, 30)


def feasts(year: int):
    e = easter(year)
    adv = advent_first_sunday(year)
    rows = [
        (date(year, 1, 1), "천주의 성모 마리아 대축일", "새해 첫날, 성모님께 한 해를 봉헌"),
        (epiphany_korea(year), "주님 공현 대축일", "한국은 1월 2~8일 사이 주일"),
        (baptism_of_lord(year), "주님 세례 축일", "성탄 시기 끝, 연중 시기 시작"),
        (e - timedelta(days=46), "재의 수요일", "사순 시기 시작, 금식과 금육"),
        (date(year, 3, 19), "성 요셉 대축일", "날짜가 성주간과 겹치면 옮겨짐"),
        (date(year, 3, 25), "주님 탄생 예고 대축일", "성주간·부활 팔일 축제와 겹치면 옮겨짐"),
        (e - timedelta(days=7), "주님 수난 성지 주일", "성주간 시작"),
        (e - timedelta(days=3), "주님 만찬 성목요일", "파스카 성삼일 시작"),
        (e - timedelta(days=2), "주님 수난 성금요일", "금식과 금육"),
        (e, "주님 부활 대축일", "부활 시기 50일 시작"),
        (e + timedelta(days=7), "하느님의 자비 주일", "부활 제2주일"),
        (e + timedelta(days=42), "주님 승천 대축일", "한국은 부활 제7주일에 지냄"),
        (e + timedelta(days=49), "성령 강림 대축일", "부활 시기 끝"),
        (e + timedelta(days=56), "삼위일체 대축일", ""),
        (e + timedelta(days=63), "그리스도의 성체 성혈 대축일", "한국은 주일에 지냄"),
        (e + timedelta(days=68), "지극히 거룩하신 예수 성심 대축일", "사제 성화의 날"),
        (date(year, 6, 29), "성 베드로와 성 바오로 사도 대축일", "교황 주일"),
        (date(year, 8, 15), "성모 승천 대축일", "한국 광복절과 같은 날"),
        (date(year, 9, 20), "한국 순교자들 대축일", "주일로 옮겨 지낼 수 있음"),
        (date(year, 11, 1), "모든 성인 대축일", ""),
        (date(year, 11, 2), "위령의 날", "11월 위령 성월"),
        (adv - timedelta(days=7), "온 누리의 임금이신 우리 주 예수 그리스도왕 대축일", "연중 마지막 주일"),
        (adv, "대림 제1주일", "새 전례력 시작"),
        (date(year, 12, 8), "한국 교회의 수호자, 원죄 없이 잉태되신 복되신 동정 마리아 대축일", "대림 주일과 겹치면 옮겨짐"),
        (date(year, 12, 25), "주님 성탄 대축일", ""),
        (holy_family(year), "예수, 마리아, 요셉의 성가정 축일", ""),
    ]
    return sorted(rows)


MONTHS = {
    3: "성 요셉 성월", 5: "성모 성월", 6: "예수 성심 성월",
    9: "순교자 성월", 10: "묵주기도 성월", 11: "위령 성월",
}


def main() -> None:
    year = int(sys.argv[1]) if len(sys.argv) > 1 else date.today().year
    print(f"# {year}년 주요 전례일 (한국 천주교, 기획용)\n")
    print("| 날짜 | 요일 | 전례일 | 메모 |")
    print("|---|---|---|---|")
    for d, name, note in feasts(year):
        print(f"| {d.month}월 {d.day}일 | {WEEKDAYS[d.weekday()]} | {name} | {note} |")
    print("\n## 성월\n")
    for m, name in MONTHS.items():
        print(f"- {m}월: {name}")
    print("\n※ 실제 전례는 매일미사 또는 한국천주교주교회의 전례력으로 다시 확인하세요.")


if __name__ == "__main__":
    main()
