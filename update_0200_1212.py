#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 02:00 듀오링고 레전드 회차 반영 (01:00 스냅샷 → 02:00 확인분)
- 3,653 XP → 3,755 XP (리그 5위 유지) · 이번 회차 +90 XP
  · /practice 2회(하트 회복) +5 XP씩 = +10
  · 일본어 유닛 199 레전드 도전 1회 통과: 보석 100개 사용, 40 XP × 2배 XP 부스트 = +80
- 1위 Keith G10 9,411(-5,656) / 2위 Холерик 5,676 / 3위 LACRO-POLE 5,280
- 4위 Надя 4,142(-387) / 6위 Simon "Ghost" Riley 3,598(+157) / 7위 thuhoa 3,258(+497)
- 8 gerardo 2,830 / 9 Iyo sky 2,280 / 10 Annabel 2,185 / 11 マタマユ 1,903
- 12 Harshal 1,387 / 13 Batuhan 1,288 / 14 Khao Zeus 1,020 / 15 Syffancipa 875
- 하트 2/5 · 보석 17,756 · 스트릭 818일 · 리그 마감 12-13 19:00
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

NOTE = (
    '02:00 순위 확인 <b>다이아몬드 리그 5위 3,755 XP</b> · 02:00~02:19 회차에서 '
    '/practice 2회로 하트를 회복하며 <b>+10 XP</b>, 일본어 유닛 199 <b>레전드 도전 1회 통과</b>'
    '(보석 100개 · 40 XP × 2배 XP 부스트 = <b>+80 XP</b>)로 이번 회차 <b>+90 XP</b>, 5위 자리를 지켰어요. '
    '1위 Keith G10(9,411)와 <b>-5,656점</b> 차예요. 2위 Холерик Меланхольный 5,676 · 3위 LACRO-POLE 5,280 · '
    '4위 Надя 4,142(<b>-387</b>) · 6위 Simon &quot;Ghost&quot; Riley 3,598(<b>+157</b>) · '
    '7위 thuhoa 3,258(<b>+497</b>) · 8위 gerardo 2,830 · 9위 Iyo sky 2,280 · '
    '10위 Annabel Twinkleberry 2,185 · 11위 マタマユ 1,903 · 12위 Harshal 1,387 · 13위 Batuhan 1,288 · '
    '14위 Khao Zeus 1,020 · 15위 Syffancipa 875이에요. 4위 Надя와는 <b>-387점</b> — 레전드 5회면 닿는 거리예요. '
    '6위 Simon과는 <b>+157점</b>, 7위 thuhoa와는 <b>+497점</b> 차로 5위를 지켰고, '
    '12위 Harshal(1,387, 토너먼트 커트라인)과는 <b>+2,368점</b> 차로 안전해요. '
    '하트 <b>2/5</b>·보석 <b>17,756</b>·스트릭 <b>818일</b>, 리그 마감(12-13 19:00)까지 <b>1일</b> 남았어요.'
)

ROUTINE = (
    '12-12 02:00~02:19 회차는 <b>일본어 레전드 도전</b>으로 돌렸어요 — 시작할 때 하트가 1개뿐이라 '
    '<b>/practice</b>를 두 번 마쳐 하트를 3개까지 회복했고(+5 XP씩), 그 사이 <b>2배 XP 부스트(15분)</b>를 받아 '
    '유닛 199 「메뉴에 대해 물어보기」 <b>레전드 도전을 1회 통과</b>(보석 100개)하며 <b>+80 XP</b>를 얻었어요. '
    '02:21 확인 기준 <b>5위 · 3,755 XP</b>, 4위 Надя(4,142)와는 <b>-387점</b>이에요. '
    '818일 연속 스트릭은 그대로 이어졌고, 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았어요. '
    '다음 02:30 회차는 남은 하트 2개를 먼저 회복한 뒤 레전드 도전을 이어갈 계획이에요.'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.12 01:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.12 02:00</div>', 1),
    ('<span>5개 방 · 12.12 01:00 기준</span>',
     '<span>5개 방 · 12.12 02:00 기준</span>', 1),
    ("var STATUS_VER = '20261212_0100';",
     "var STATUS_VER = '20261212_0200';", 1),

    ('<span class="chip p"><i></i>리그 5위 · 3,653 XP</span>',
     '<span class="chip p"><i></i>리그 5위 · 3,755 XP</span>', 1),
    ('<span class="t">🦉 듀오링고 5위 · 4위까지 -489</span>',
     '<span class="t">🦉 듀오링고 5위 · 4위까지 -387</span>', 1),
    ("'🦉 듀오링고 5위 · 4위까지 -489',",
     "'🦉 듀오링고 5위 · 4위까지 -387',", 1),
    ('<span class="desc">818일 연속 · 리그 5위 3,653 XP (-5,758)</span>',
     '<span class="desc">818일 연속 · 리그 5위 3,755 XP (-5,656)</span>', 1),
    ('<div class="head-note">6위 🦉</div>',
     '<div class="head-note">5위 🦉</div>', 1),

    ('<div class="cap">연속 스트릭 · 12-12 01:00 확인</div>',
     '<div class="cap">연속 스트릭 · 12-12 02:00 확인</div>', 1),
    ('<span class="chip p"><i></i>하트 3/5</span>',
     '<span class="chip p"><i></i>하트 2/5</span>', 1),
    ('<span class="chip g"><i></i>보석 17,851</span>',
     '<span class="chip g"><i></i>보석 17,756</span>', 1),
    ('<div class="tm" style="font-size:12px">5위 · 1위 -5,758 · 4위 -489</div>',
     '<div class="tm" style="font-size:12px">5위 · 1위 -5,656 · 4위 -387</div>', 1),
    ('<p class="foot">무료 계정 · 하트 3/5 · 보석 17,851개 · 12-12 01:00 기준</p>',
     '<p class="foot">무료 계정 · 하트 2/5 · 보석 17,756개 · 12-12 02:00 기준</p>', 1),

    ('<div class="xp">3653<small>-5758</small></div>',
     '<div class="xp">3755<small>-5656</small></div>', 1),
    ('<div class="xp">3598<small>+55</small></div>',
     '<div class="xp">3598<small>+157</small></div>', 1),
    ('<div class="xp">3258<small>+395</small></div>',
     '<div class="xp">3258<small>+497</small></div>', 1),

    ("'리그 5위 3,653 XP · 1위와 -5,758 차! 4위까지 -489! (01:00 확인분)',",
     "'리그 5위 3,755 XP · 1위와 -5,656 차! 4위까지 -387! (02:00 확인분)',", 1),
    ("'818일 스트릭 · 이제 리그 5위! 🔥',",
     "'818일 스트릭 · 레전드 통과! 🔥',", 1),
    ("['owl', '818일 연속 스트릭! 새 주간 리그는 3,653 XP로 5위, 4위까지 -489점이에요 🦉', 42],",
     "['owl', '818일 연속 스트릭! 리그는 3,755 XP로 5위, 4위까지 -387점이에요 🦉', 42],", 1),
    ("'1위와 -5,758점 차예요. 5위이고 4위까지 -489점이에요 🦉',",
     "'1위와 -5,656점 차예요. 5위이고 4위까지 -387점이에요 🦉',", 1),

    ('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-12 01:00 기준 · #124~#144</small></div>',
     '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-12 02:00 기준 · #124~#144</small></div>', 1),
    ('<li><b>@꿍이</b> — 01:00 기준 <b>5위 3,653 XP</b> · 1위와 -5,758점 · 4위까지 -489점 · 하트 3/5 · 818일 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 02:00 기준 <b>5위 3,755 XP</b> · 1위와 -5,656점 · 4위까지 -387점 · 하트 2/5 · 보석 17,756 · 818일 · 리그 마감 12-13 19:00</li>', 1),
]

FOOT_OLD = '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.12 01:00 기준</p>'
FOOT_NEW = '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.12 02:00 기준</p>'

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    note_start = html.index('<p class="note">01:00 순위 확인')
    note_end = html.index('</p>', note_start) + 4
    html = html[:note_start] + '<p class="note">' + NOTE + '</p>' + html[note_end:]

    rout_start = html.index('<p class="note">12-12 00:32~00:58')
    rout_end = html.index('</p>', rout_start) + 4
    html = html[:rout_start] + '<p class="note">' + ROUTINE + '</p>' + html[rout_end:]

    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, count, old[:100]))
        html = html.replace(old, new, count)

    found = html.count(FOOT_OLD)
    if found != 3:
        raise SystemExit("[MISS] 전용 푸터 %d회 발견 (기대 3)" % found)
    html = html.replace(FOOT_OLD, FOOT_NEW)

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
