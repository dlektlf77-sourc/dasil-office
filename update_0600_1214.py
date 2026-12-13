#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 06:00 정기 회차 반영
- 다이아몬드 토너먼트 2위 2,585 XP → 2,785 XP (+200)
- 영어 점프 테스트 4회: 섹션 5 유닛 6·7·8·9 (/lesson/unit/136~139/test)
- 보석 419 그대로(0개 사용) · 하트 5/5 · 820일 스트릭 유지
- 3위 けっけ 741 → +2,044 (2,000 격차 달성) · 1위 Margo 8,308(-5,738)
"""
import sys

TARGETS = sys.argv[1:] or ["index.html"]

ROWS = [
    ("1", "Margo Bog минхоша and Lixx", 100, "8,308", ""),
    ("2", "다율", 34, "2,785", "me"),
    ("3", "けっけ", 9, "741", ""),
    ("4", "Lena Filyanova", 8, "702", ""),
    ("5", "조성호", 7, "598", ""),
    ("6", "Kei", 5, "390", ""),
    ("7", "shizuka", 4, "360", ""),
    ("8", "Sneha Dey", 1, "100", ""),
    ("9", "naorion", 1, "63", ""),
    ("10", "sumaiya mahdia · 준결승 마지노선", 1, "52", ""),
]

parts = ['<div class="lb">']
for rank, name, pct, xp, cls in ROWS:
    row_cls = "lb-row me" if cls == "me" else "lb-row"
    parts.append('          <div class="%s">' % row_cls)
    parts.append('            <div class="rk">%s</div>' % rank)
    parts.append('            <div class="who">')
    parts.append('              <div class="nm">%s</div>' % name)
    parts.append('              <div class="bar"><i style="width:%d%%"></i></div>' % pct)
    parts.append('            </div>')
    parts.append('            <div class="xp">%s<small>XP</small></div>' % xp)
    parts.append('          </div>')
parts.append('        </div>')
NEW_ROWS = "\n".join(parts) + "\n        "

NEW_NOTE = (
    '<p class="note">🆕 <b>12-14 06:00 정기 회차</b> — <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>4회</b> 돌려 '
    '<b>2,585 → 2,785 XP</b>(<b>+200 XP</b>)예요. 섹션 5 <b>유닛 6</b>(<code>/lesson/unit/136/test</code>) · '
    '<b>유닛 7</b>(<code>/137/test</code>, 오답 0 · 「완벽한 레슨」) · <b>유닛 8</b>(<code>/138/test</code>) · '
    '<b>유닛 9</b>(<code>/139/test</code>), 각 <b>+50 XP</b>이고 점프 오답은 <b>하트를 깎지 않아</b> <b>하트 5/5</b> 그대로예요. '
    '06:22 리더보드 확인 결과 <b>2위 2,785 XP</b> · 1위 <b>Margo Bog минхоша and Lixx</b> 8,308(<b>-5,738</b>, 04:15 이후 변화 없음) · '
    '3위 <b>けっけ</b> 741(<b>+2,044</b>) · 4위 Lena 702(+2,083) · 10위 52(<b>+2,733</b>)로, '
    '다실 님이 지시한 <b>3위와 2,000 XP 이상 격차</b>를 넘겼어요. '
    '<b>보석 419개 그대로</b>(한 개도 사용 안 함) · <b>820일 연속 스트릭</b> 유지, <b>올빼미 2배 XP 부스트는 상점·퀘스트 모두 없어</b> 부스트 없이 진행했어요. '
    '학습 후 <code>/courses</code>에서 <b>일본어 코스로 복귀</b> 완료. 다음 후보: 섹션 5 <b>유닛 10 점프</b>(<code>/lesson/unit/140/test</code>) · '
    '<b>유닛 11 점프</b>(<code>/141/test</code>) · <b>섹션 6 점프</b> · 스토리(+20) · 체스 점프.</p>\n        '
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.14 04:15</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.14 06:22</div>', 1),

    ('<span class="chip p"><i></i>토너먼트 2위 · 2,570 XP</span>',
     '<span class="chip p"><i></i>토너먼트 2위 · 2,785 XP</span>', 1),

    ('<div class="m">12-14 04:15 회차 <b>토너먼트 2위</b> · 2,570 XP<br>1위 Margo Bog 8,308(<b>-5,738</b>) · 3위 Lena 702(+1,868) · 하트 5/5 · 보석 419 · 820일</div>',
     '<div class="m">12-14 06:22 회차 <b>토너먼트 2위</b> · 2,785 XP<br>1위 Margo Bog 8,308(<b>-5,738</b>) · 3위 けっけ 741(<b>+2,044</b>) · 하트 5/5 · 보석 419 · 820일</div>', 1),

    ('<span>토너먼트 2위 · 2,570 XP</span>',
     '<span>토너먼트 2위 · 2,785 XP</span>', 1),

    ('<small>12.14 04:15 · 토너먼트 2위 2,570 XP · 820일 · 보석 0 사용</small>',
     '<small>12.14 06:22 · 토너먼트 2위 2,785 XP · 820일 · 보석 0 사용</small>', 1),

    ('<div class="chk-duo"><b>2위</b><span>2,570 XP</span></div>',
     '<div class="chk-duo"><b>2위</b><span>2,785 XP</span></div>', 1),

    ('<p class="chk-li"><span class="mu">영어 점프 테스트 2회 추가 +100 XP(2,470 → 2,570 · 보석 0) · 12-14 04:15 확인</span></p>',
     '<p class="chk-li"><span class="mu">영어 점프 테스트 4회 추가 +200 XP(2,585 → 2,785 · 보석 0) · 12-14 06:22 확인</span></p>', 1),

    ('<span class="t">🦉 토너먼트 2위 · 2,570 XP!</span>',
     '<span class="t">🦉 토너먼트 2위 · 2,785 XP!</span>', 1),

    ('<span class="desc">820일 연속 · 토너먼트 2위 2,570 XP · 1위와 -5,738</span>',
     '<span class="desc">820일 연속 · 토너먼트 2위 2,785 XP · 1위와 -5,738</span>', 1),

    ('<div class="head-note">2위 · 2,570 XP 🦉</div>',
     '<div class="head-note">2위 · 2,785 XP 🦉</div>', 1),

    ('현재 <b>2위 2,570 XP</b>(1위 Margo Bog 8,308과 <b>-5,738</b>, 3위 Lena 702와 <b>+1,868</b>)',
     '현재 <b>2위 2,785 XP</b>(1위 Margo Bog 8,308과 <b>-5,738</b>, 3위 けっけ 741과 <b>+2,044</b>)', 1),

    ('<div class="tm" style="font-size:12px">토너먼트 2위 · 2,570 XP</div>',
     '<div class="tm" style="font-size:12px">토너먼트 2위 · 2,785 XP</div>', 1),

    ('무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 2위 2,570 XP · 12-14 04:15 기준',
     '무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 2위 2,785 XP · 12-14 06:22 기준', 1),

    ('<li><b>@꿍이</b> — <b>12-14 04:15 회차 토너먼트 2위 2,570 XP</b>(영어 점프 테스트 2회 +100 · 보석 0) · 1위와 <b>-5,738</b> · 하트 5/5 · 보석 419 · <b>820일</b></li>',
     '<li><b>@꿍이</b> — <b>12-14 06:22 회차 토너먼트 2위 2,785 XP</b>(영어 점프 테스트 4회 +200 · 보석 0) · 3위 けっけ 741과 <b>+2,044</b> · 하트 5/5 · 보석 419 · <b>820일</b></li>', 1),

    ("        '토너먼트 2위 2,570 XP! 영어 점프 2회 +100 🦉',\n        '1위 Margo와 -5,738 · 보석은 0개 썼어요',",
     "        '토너먼트 2위 2,785 XP! 영어 점프 4회 +200 🦉',\n        '3위와 2,044 차 · 보석은 0개 썼어요',", 1),

    ("['owl', '820일 연속 스트릭! 토너먼트는 2위 2,570 XP · 1위와 -5,738 · 보석 419 🦉', 42]",
     "['owl', '820일 연속 스트릭! 토너먼트는 2위 2,785 XP · 3위와 +2,044 · 보석 419 🦉', 42]", 1),
]


def apply(text):
    # leaderboard rows block
    start = text.find('<div class="lb">')
    end_marker = '<p class="note">🆕 <b>12-14 04:05~04:15 회차(3차)</b>'
    end = text.find(end_marker, start)
    assert start != -1 and end != -1, "leaderboard block not found"
    text = text[:start] + NEW_ROWS + text[end:]
    text = text.replace(end_marker, NEW_NOTE + end_marker, 1)

    for old, new, n in EDITS:
        found = text.count(old)
        assert found == n, "count %d for %r" % (found, old[:60])
        text = text.replace(old, new, n)
    return text


for t in TARGETS:
    with open(t, encoding="utf-8") as f:
        src = f.read()
    out = apply(src)
    tmp = t + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(out)
    import os
    os.replace(tmp, t)
    print("updated", t, len(out))
