#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 10:30 회차 동기화
- 토너먼트 2,949 → 3,064 XP (10:50 리더보드)
- 1위와 -5,359 → -5,244 / 3위와 +2,208 → +2,323
- SNAPSHOT · 12.14 10:15 → 12.14 10:50, STATUS_VER 20261214_1015 → 20261214_1050
- 10:30 회차 노트 추가
"""
import os
import sys

TARGETS = sys.argv[1:] or ["index.html"]

NOTE = ('        <p class="note">🆕 <b>12-14 10:30 회차</b>(10:26~10:50) — 다실 님 <b>"1위추격"</b> 이어 <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>2회</b> 돌려 '
        '<b>2,949 → 3,064 XP</b>(<b>+115 XP</b>)가 됐어요. 섹션 5 <b>유닛 16</b>(<code>/lesson/unit/146/test</code>, 유닛 15를 건너뛰고 잠금 해제) · '
        '<b>유닛 17</b>(<code>/147/test</code>, Interview: Respond to job interview questions)을 마쳤고, 이제 <b>유닛 18·19 점프</b>와 <b>섹션 6 점프</b>가 열려 있어요. '
        '10:50 리더보드 기준 <b>2위 3,064 XP</b> · 1위 <b>Margo Bog минхоша and Lixx</b> 8,308(<b>-5,244</b>, 04:15 이후 변화 없음) · 3위 <b>けっけ</b> 741(<b>+2,323</b>) · '
        '4위 Lena 702 · 10위 52(6일 남음, 상위 10위 준결승 사실상 확정). <b>보석 419개 그대로</b>(결제 0) · <b>820일 연속 스트릭</b> · <b>하트 4/5</b>. '
        '이번 회차는 <b>세션 네트워크가 느려</b>(첫 <code>/145/test</code>는 로드 실패, 테스트 1회당 6~10분) 점프 2회에서 끊었어요 — 영어 점프는 계속 <b>+50 XP · 보석 0</b>이 가장 싼 경로예요.</p>\n')

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.14 10:15</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.14 10:50</div>', 1),
    ('<span class="chip p"><i></i>토너먼트 2위 · 2,949 XP</span>',
     '<span class="chip p"><i></i>토너먼트 2위 · 3,064 XP</span>', 1),
    ('<div class="m">12-14 10:09 확인 <b>토너먼트 2위</b> · 2,949 XP<br>1위 Margo Bog 8,308(<b>-5,359</b>) · 3위 けっけ 741(<b>+2,208</b>) · 하트 4/5 · 보석 419 · 820일</div>',
     '<div class="m">12-14 10:50 확인 <b>토너먼트 2위</b> · 3,064 XP<br>1위 Margo Bog 8,308(<b>-5,244</b>) · 3위 けっけ 741(<b>+2,323</b>) · 하트 4/5 · 보석 419 · 820일</div>', 1),
    ('🦉 <b>오늘의 핵심</b> · 09:00 확인 <b>토너먼트 2위 · 2,949 XP</b>(06:22와 동일)이고 1위와 <b>-5,359</b> · 3위와 <b>+2,208</b>예요. <b>12-20 19:00 마감까지 6일</b>, 상위 10위 준결승은 사실상 확정이에요. <b>820일 연속 · 보석 419</b>이고 <b>하트는 4/5</b> — 06:22(5/5) 이후 XP 없이 1개가 줄어서, 다음 학습은 <code>/practice</code>로 회복한 뒤 시작하는 게 좋아요.',
     '🦉 <b>오늘의 핵심</b> · 10:50 확인 <b>토너먼트 2위 · 3,064 XP</b>(09:00 2,949 → <b>+115</b>, 영어 점프 2회)이고 1위와 <b>-5,244</b> · 3위와 <b>+2,323</b>예요. <b>12-20 19:00 마감까지 6일</b>, 상위 10위 준결승은 사실상 확정이에요. <b>820일 연속 · 보석 419</b>이고 <b>하트는 4/5</b> — 점프 테스트는 <b>보석 0 · +50 XP</b>로 계속 돌릴 수 있어요.', 1),
    ('<span>토너먼트 2위 · 2,949 XP</span>',
     '<span>토너먼트 2위 · 3,064 XP</span>', 1),
    ('<small>12.14 10:15 · 토너먼트 2위 2,949 XP · 820일 · 하트 4/5</small>',
     '<small>12.14 10:50 · 토너먼트 2위 3,064 XP · 820일 · 하트 4/5</small>', 1),
    ('<div class="chk-duo"><b>2위</b><span>2,949 XP</span></div>',
     '<div class="chk-duo"><b>2위</b><span>3,064 XP</span></div>', 1),
    ('<b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 8,308(<b>-5,359</b>) · 3위 けっけ 741(<b>+2,208</b>) · 4위 Lena 702',
     '<b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 8,308(<b>-5,244</b>) · 3위 けっけ 741(<b>+2,323</b>) · 4위 Lena 702', 1),
    ('<span class="t">🦉 토너먼트 2위 · 2,949 XP!</span>',
     '<span class="t">🦉 토너먼트 2위 · 3,064 XP!</span>', 1),
    ('<span class="desc">820일 연속 · 토너먼트 2위 2,949 XP · 1위와 -5,359</span>',
     '<span class="desc">820일 연속 · 토너먼트 2위 3,064 XP · 1위와 -5,244</span>', 1),
    ('<div class="head-note">2위 · 2,949 XP 🦉</div>',
     '<div class="head-note">2위 · 3,064 XP 🦉</div>', 1),
    ('현재 <b>2위 2,949 XP</b>(1위 Margo Bog 8,308과 <b>-5,359</b>, 3위 けっけ 741과 <b>+2,208</b>)',
     '현재 <b>2위 3,064 XP</b>(1위 Margo Bog 8,308과 <b>-5,244</b>, 3위 けっけ 741과 <b>+2,323</b>)', 1),
    ('<div class="xp">2,949<small>XP</small></div>',
     '<div class="xp">3,064<small>XP</small></div>', 1),
    ('<div class="tm" style="font-size:12px">토너먼트 2위 · 2,949 XP</div>',
     '<div class="tm" style="font-size:12px">토너먼트 2위 · 3,064 XP</div>', 1),
    ('<p class="foot">무료 계정 · 하트 4/5 · 보석 419개 · 토너먼트 2위 2,949 XP · 12-14 10:15 기준</p>',
     '<p class="foot">무료 계정 · 하트 4/5 · 보석 419개 · 토너먼트 2위 3,064 XP · 12-14 10:50 기준</p>', 1),
    ("['owl', '820일 연속 스트릭! 토너먼트는 2위 2,949 XP · 3위와 +2,208 · 보석 419 🦉', 42],",
     "['owl', '820일 연속 스트릭! 토너먼트는 2위 3,064 XP · 3위와 +2,323 · 보석 419 🦉', 42],", 1),
    ('<li><b>@꿍이</b> — <b>12-14 10:09 확인 토너먼트 2위 2,949 XP</b>(06:22와 동일 · 보석 0) · 3위 けっけ 741과 <b>+2,208</b> · 하트 4/5 · 보석 419 · <b>820일</b></li>',
     '<li><b>@꿍이</b> — <b>12-14 10:50 확인 토너먼트 2위 3,064 XP</b>(10:26~10:50 영어 점프 2회 +115 · 보석 0) · 3위 けっけ 741과 <b>+2,323</b> · 하트 4/5 · 보석 419 · <b>820일</b></li>', 1),
    ("var STATUS_VER = '20261214_1015';", "var STATUS_VER = '20261214_1050';", 1),
]

# 날짜/시각 푸터 (10:15 → 10:50)
FOOT_OLD = '2026.12.14 10:15 기준'
FOOT_NEW = '2026.12.14 10:50 기준'

ANCHOR = '        <p class="note">🆕 <b>12-14 09:00 정기 회차</b>'


def apply(text):
    # 새 회차 노트 삽입
    pos = text.find(ANCHOR)
    assert pos != -1, "anchor note not found"
    text = text[:pos] + NOTE + text[pos:]

    for old, new, n in EDITS:
        found = text.count(old)
        assert found == n, "count %d (expected %d) for %r" % (found, n, old[:70])
        text = text.replace(old, new, n)

    # 10:15 기준 푸터 전부 갱신 (SNAPSHOT·small은 위에서 이미 처리)
    rest = text.count(FOOT_OLD)
    text = text.replace(FOOT_OLD, FOOT_NEW)
    print("foot replaced:", rest)
    return text


for t in TARGETS:
    with open(t, encoding="utf-8") as f:
        src = f.read()
    out = apply(src)
    tmp = t + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(out)
    os.replace(tmp, t)
    print("updated", t, len(out))
