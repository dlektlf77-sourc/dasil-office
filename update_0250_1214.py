#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 02:50 듀오링고 추가 회차 반영 ("계속해줘" → "2000이상차이나게해줘" → "최대한 빨리")
- 다이아몬드 토너먼트 1위 1,120 XP → 1위 1,420 XP (+300)
- 영어 점프 테스트 6회: 섹션 3 유닛 5·6·7·8·9·10 (/45~/50 test)
- 보석 419 그대로(0개 사용) · 하트 5/5 · 820일 스트릭 유지 · 2위 Lena 702와 +718
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

ROWS = [
    ("1", "다율", 100, "1,420", "me"),
    ("2", "Lena Filyanova", 49, "702", ""),
    ("3", "조성호", 42, "598", ""),
    ("4", "Kei", 27, "390", ""),
    ("5", "shizuka", 25, "360", ""),
    ("6", "けっけ", 25, "354", ""),
    ("7", "Sneha Dey", 7, "100", ""),
    ("8", "naorion", 4, "63", ""),
    ("9", "sumaiya mahdia", 4, "52", ""),
    ("10", "Jenny He · 준결승 마지노선", 4, "50", ""),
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

NOTE_NEW = (
    '🆕 <b>12-14 02:20~02:50 회차</b> — 다실 님 <b>"계속해줘"</b> → <b>"2000이상차이나게해줘"</b> 지시로 격차를 더 벌린 회차예요. '
    '<b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>6회</b> 더 돌려 <b>1,120 → 1,420 XP</b>(<b>+300 XP</b>)가 됐어요. '
    '섹션 3 <b>유닛 5</b>(<code>/lesson/unit/45/test</code>) · <b>유닛 6</b>(<code>/46/test</code>) · <b>유닛 7</b>(<code>/47/test</code>) · '
    '<b>유닛 8</b>(<code>/48/test</code>) · <b>유닛 9</b>(<code>/49/test</code>) · <b>유닛 10</b>(<code>/50/test</code>), 각 <b>+50 XP</b>이고 '
    '5회는 <b>오답 0 · 「완벽한 레슨」</b>, 유닛 6·7에서 각 1개씩 틀렸지만 <b>하트는 5/5 그대로</b>였어요. '
    '이로써 <b>2위 Lena 702와 +718</b>(직전 +418), <b>3위 조성호 598과 +822</b>, 마지노선(10위 50 XP)과는 <b>+1,370</b>이에요. '
    '<b>보석 419개 그대로</b>(한 개도 사용 안 함) · <b>하트 5/5</b> · <b>820일 연속 스트릭</b> 유지 · 영어 스코어 <b>23</b>. '
    '학습 후 <code>/courses</code>에서 <b>일본어 코스로 복귀</b> 완료. '
    '다음 후보: 영어 <b>유닛 11 점프</b>(<code>/lesson/unit/51/test</code>) · <b>섹션 4 점프</b>(<code>/lesson/section/4/test</code>) · 스토리(+20) · 체스 점프. '
    '목표 <b>2,710 XP</b>(2위와 2,000 차)까지 <b>+1,290 XP = 점프 26회</b> 남았어요.'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.14 02:20</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.14 02:50</div>', 1),

    ('<span class="chip p"><i></i>토너먼트 1위 · 1,120 XP</span>',
     '<span class="chip p"><i></i>토너먼트 1위 · 1,420 XP</span>', 1),

    ('<div class="m">12-14 새벽 <b>토너먼트 1위</b> · 1,120 XP<br>2위 Lena 702(<b>+418</b>) · 3위 조성호 598(+522) · 하트 5/5 · 보석 419 · 820일</div>',
     '<div class="m">12-14 새벽 <b>토너먼트 1위</b> · 1,420 XP<br>2위 Lena 702(<b>+718</b>) · 3위 조성호 598(+822) · 하트 5/5 · 보석 419 · 820일</div>', 1),

    ('<span>토너먼트 1위 · 1,120 XP</span>',
     '<span>토너먼트 1위 · 1,420 XP</span>', 1),

    ('<small>12.14 02:20 · 토너먼트 1위 1,120 XP · 820일 · 보석 0 사용</small>',
     '<small>12.14 02:50 · 토너먼트 1위 1,420 XP · 820일 · 보석 0 사용</small>', 1),

    ('<div class="chk-duo"><b>1위</b><span>1,120 XP</span></div>',
     '<div class="chk-duo"><b>1위</b><span>1,420 XP</span></div>', 1),
    ('<p class="chk-li"><b>다이아몬드 토너먼트 1위</b> · 2위 Lena 702(<b>+418</b>) · 3위 조성호 598(<b>+522</b>)</p>',
     '<p class="chk-li"><b>다이아몬드 토너먼트 1위</b> · 2위 Lena 702(<b>+718</b>) · 3위 조성호 598(<b>+822</b>)</p>', 1),
    ('<p class="chk-li"><span class="mu">영어 점프 테스트 6회 추가 +300 XP(820 → 1,120 · 보석 0) · 12-14 02:20 확인</span></p>',
     '<p class="chk-li"><span class="mu">영어 점프 테스트 6회 또 추가 +300 XP(1,120 → 1,420 · 보석 0) · 12-14 02:50 확인</span></p>', 1),

    ('<span class="t">🦉 토너먼트 1위 · 1,120 XP!</span>',
     '<span class="t">🦉 토너먼트 1위 · 1,420 XP!</span>', 1),
    ('<span class="desc">820일 연속 · 토너먼트 1위 1,120 XP · 2위 +418</span>',
     '<span class="desc">820일 연속 · 토너먼트 1위 1,420 XP · 2위 +718</span>', 1),

    ('<div class="head-note">1위 · 1,120 XP 🦉</div>',
     '<div class="head-note">1위 · 1,420 XP 🦉</div>', 1),
    ('현재 <b>1위 1,120 XP</b>(2위 Lena 702와 <b>+418</b>, 3위 조성호 598과 <b>+522</b>)',
     '현재 <b>1위 1,420 XP</b>(2위 Lena 702와 <b>+718</b>, 3위 조성호 598과 <b>+822</b>)', 1),
    ('<div class="tm" style="font-size:12px">토너먼트 1위 · 1,120 XP</div>',
     '<div class="tm" style="font-size:12px">토너먼트 1위 · 1,420 XP</div>', 1),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 1위 1,120 XP · 12-14 02:20 기준</p>',
     '<p class="foot">무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 1위 1,420 XP · 12-14 02:50 기준</p>', 1),

    ("var STATUS_VER = '20261214_0220';",
     "var STATUS_VER = '20261214_0250';", 1),

    ('<li><b>@꿍이</b> — <b>12-14 새벽 토너먼트 1위 1,120 XP</b>(영어 점프 테스트 6회 추가 +300 · 보석 0) · 2위와 <b>+418</b> · 하트 5/5 · 보석 419 · <b>820일</b></li>',
     '<li><b>@꿍이</b> — <b>12-14 새벽 토너먼트 1위 1,420 XP</b>(영어 점프 테스트 6회 또 추가 +300 · 보석 0) · 2위와 <b>+718</b> · 하트 5/5 · 보석 419 · <b>820일</b></li>', 1),

    ("'토너먼트 1위 1,120 XP! 영어 점프 6회로 +300 더 🦉',",
     "'토너먼트 1위 1,420 XP! 영어 점프 6회 또 +300 🦉',", 1),
    ("'2위와 +418 격차 · 보석은 0개 썼어요',",
     "'2위와 +718 격차 · 보석은 0개 썼어요',", 1),
    ("['owl', '820일 연속 스트릭! 토너먼트는 1위 1,120 XP · 2위 +418 · 보석 419 🦉', 42],",
     "['owl', '820일 연속 스트릭! 토너먼트는 1위 1,420 XP · 2위 +718 · 보석 419 🦉', 42],", 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    start = html.index('<div class="lb">')
    end = html.index('<p class="note">🆕 <b>12-14 02:10~02:20')
    block = html[start:end]
    if '1,120<small>XP</small>' not in block:
        raise SystemExit("[MISS] 리그 표 블록이 예상과 다릅니다")
    html = html[:start] + NEW_ROWS + '<p class="note">' + NOTE_NEW + '</p>\n        ' + html[end:]

    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:100]))
        html = html.replace(old, new, count)

    old_foot = '2026.12.14 02:20 기준'
    n = html.count(old_foot)
    if n < 1:
        raise SystemExit("[MISS] 푸터 기준 시각 없음")
    html = html.replace(old_foot, '2026.12.14 02:50 기준')

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path, "| 푸터 갱신", n, "곳")
