#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 02:20 듀오링고 새벽 추가 회차 반영
- 다실 님 "많이차이나게해줘" 지시 → 격차 확대 회차
- 다이아몬드 토너먼트 1위 820 XP → 1위 1,120 XP (+300)
- 영어 점프 테스트 6회: 유닛 29(/39)·30(/40) · 섹션 3 테스트 · 섹션 3 유닛 2·3·4(/42·/43·/44)
- 보석 419 그대로(0개 사용) · 하트 5/5 · 820일 스트릭 유지 · 2위 Lena 702와 +418
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

ROWS = [
    ("1", "다율", 100, "1,120", "me"),
    ("2", "Lena Filyanova", 63, "702", ""),
    ("3", "조성호", 53, "598", ""),
    ("4", "Kei", 35, "390", ""),
    ("5", "shizuka", 32, "360", ""),
    ("6", "けっけ", 32, "354", ""),
    ("7", "Sneha Dey", 9, "100", ""),
    ("8", "naorion", 6, "63", ""),
    ("9", "sumaiya mahdia", 5, "52", ""),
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
    '🆕 <b>12-14 02:10~02:20 회차</b> — 다실 님 <b>"많이차이나게해줘"</b> 지시로 2위와 격차를 벌린 회차예요. '
    '<b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>6회</b> 더 돌려 <b>820 → 1,120 XP</b>(<b>+300 XP</b>)가 됐어요. '
    '<b>유닛 29</b>(<code>/lesson/unit/39/test</code>) · <b>유닛 30</b>(<code>/40/test</code>) → <b>섹션 3 테스트</b>'
    '(<code>/lesson/section/3/test</code>) → 섹션 3 <b>유닛 2</b>(<code>/42/test</code>) · <b>유닛 3</b>(<code>/43/test</code>) · '
    '<b>유닛 4</b>(<code>/44/test</code>), 각 <b>+50 XP</b>이고 대부분 <b>오답 0 · 「완벽한 레슨」</b>이었어요. '
    '이로써 <b>2위 Lena 702와 +418</b>(직전 +118) · <b>3위 조성호 598과 +522</b>로 벌어졌고, 마지노선(10위 50 XP)과는 <b>+1,070</b>이에요. '
    '<b>보석 419개 그대로</b>(한 개도 사용 안 함) · <b>하트 5/5</b> · <b>820일 연속 스트릭</b> 유지 · 영어 스코어 <b>21</b>. '
    '무료 <b>2배 XP 부스트</b>는 여전히 상점에 없어서 순수 점프 테스트만 썼어요. 학습 후 <code>/courses</code>에서 <b>일본어 코스로 복귀</b> 완료. '
    '다음 후보: 영어 유닛 5 점프(<code>/learn</code> «유닛 5(으)로 건너뜁니다») · 섹션 4 점프 · 스토리(+20) · 체스 점프.'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.14 02:05</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.14 02:20</div>', 1),

    ('<span class="chip p"><i></i>토너먼트 1위 · 820 XP</span>',
     '<span class="chip p"><i></i>토너먼트 1위 · 1,120 XP</span>', 1),

    ('<div class="m">12-14 새벽 <b>토너먼트 1위</b> · 820 XP<br>2위 Lena 702(+118) · 3위 조성호 598 · 하트 5/5 · 보석 419 · 820일</div>',
     '<div class="m">12-14 새벽 <b>토너먼트 1위</b> · 1,120 XP<br>2위 Lena 702(<b>+418</b>) · 3위 조성호 598(+522) · 하트 5/5 · 보석 419 · 820일</div>', 1),

    ('<span>토너먼트 1위 · 820 XP</span>',
     '<span>토너먼트 1위 · 1,120 XP</span>', 1),

    ('<small>12.14 02:05 · 토너먼트 1위 820 XP · 820일 · 보석 0 사용</small>',
     '<small>12.14 02:20 · 토너먼트 1위 1,120 XP · 820일 · 보석 0 사용</small>', 1),

    ('<div class="chk-duo"><b>1위</b><span>820 XP</span></div>',
     '<div class="chk-duo"><b>1위</b><span>1,120 XP</span></div>', 1),
    ('<p class="chk-li"><b>다이아몬드 토너먼트 1위</b> · 2위 Lena 702(<b>+118</b>) · 3위 조성호 598(<b>+222</b>)</p>',
     '<p class="chk-li"><b>다이아몬드 토너먼트 1위</b> · 2위 Lena 702(<b>+418</b>) · 3위 조성호 598(<b>+522</b>)</p>', 1),
    ('<p class="chk-li"><span class="mu">영어 점프 테스트 6회 +300 XP(보석 0, 전부 완벽한 레슨) · 12-14 02:05 확인</span></p>',
     '<p class="chk-li"><span class="mu">영어 점프 테스트 6회 추가 +300 XP(820 → 1,120 · 보석 0) · 12-14 02:20 확인</span></p>', 1),

    ('<span class="t">🦉 토너먼트 1위 · 820 XP!</span>',
     '<span class="t">🦉 토너먼트 1위 · 1,120 XP!</span>', 1),
    ('<span class="desc">820일 연속 · 토너먼트 1위 820 XP</span>',
     '<span class="desc">820일 연속 · 토너먼트 1위 1,120 XP · 2위 +418</span>', 1),

    ('<div class="head-note">1위 · 820 XP 🦉</div>',
     '<div class="head-note">1위 · 1,120 XP 🦉</div>', 1),
    ('현재 <b>1위 820 XP</b>(2위 Lena 702와 <b>+118</b>, 3위 조성호 598과 <b>+222</b>)',
     '현재 <b>1위 1,120 XP</b>(2위 Lena 702와 <b>+418</b>, 3위 조성호 598과 <b>+522</b>)', 1),
    ('<div class="tm" style="font-size:12px">토너먼트 1위 · 820 XP</div>',
     '<div class="tm" style="font-size:12px">토너먼트 1위 · 1,120 XP</div>', 1),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 1위 820 XP · 12-14 02:05 기준</p>',
     '<p class="foot">무료 계정 · 하트 5/5 · 보석 419개 · 토너먼트 1위 1,120 XP · 12-14 02:20 기준</p>', 1),

    ("var STATUS_VER = '20261214_0205';",
     "var STATUS_VER = '20261214_0220';", 1),

    ('<li><b>@꿍이</b> — <b>12-14 새벽 토너먼트 1위 820 XP</b>(영어 점프 테스트 6회 +300 · 보석 0) · 하트 5/5 · 보석 419 · <b>820일</b></li>',
     '<li><b>@꿍이</b> — <b>12-14 새벽 토너먼트 1위 1,120 XP</b>(영어 점프 테스트 6회 추가 +300 · 보석 0) · 2위와 <b>+418</b> · 하트 5/5 · 보석 419 · <b>820일</b></li>', 1),

    ("'토너먼트 1위 820 XP! 영어 점프 테스트 6회로 +300 🦉',",
     "'토너먼트 1위 1,120 XP! 영어 점프 6회로 +300 더 🦉',", 1),
    ("'820일 연속 스트릭 갱신! 보석은 0개 썼어요',",
     "'2위와 +418 격차 · 보석은 0개 썼어요',", 1),
    ("['owl', '820일 연속 스트릭! 토너먼트는 1위 820 XP · 하트 5/5 · 보석 419 🦉', 42],",
     "['owl', '820일 연속 스트릭! 토너먼트는 1위 1,120 XP · 2위 +418 · 보석 419 🦉', 42],", 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    start = html.index('<div class="lb">')
    end = html.index('<p class="note">🆕 <b>12-14 01:30~02:05')
    block = html[start:end]
    if '820<small>XP</small>' not in block:
        raise SystemExit("[MISS] 리그 표 블록이 예상과 다릅니다")
    html = html[:start] + NEW_ROWS + '<p class="note">' + NOTE_NEW + '</p>\n        ' + html[end:]

    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:100]))
        html = html.replace(old, new, count)

    old_foot = '2026.12.14 02:05 기준'
    n = html.count(old_foot)
    if n < 1:
        raise SystemExit("[MISS] 푸터 기준 시각 없음")
    html = html.replace(old_foot, '2026.12.14 02:20 기준')

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path, "| 푸터 갱신", n, "곳")
