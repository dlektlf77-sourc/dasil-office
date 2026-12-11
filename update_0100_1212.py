#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 01:00 듀오링고 순위 확인 (00:30 회차 직접 학습 뒤 실제 반영분)
- 3,592 XP(6위) → 3,653 XP(5위) · +61 XP
  00:32 유닛 200 첫 레슨(+15) · 스토리 「日常のアート」(+28) · 유닛 200 마지막 레슨(+13) · /practice 하트 회복(+5)
- 1위 Keith G10 9,411(-5,758) / 2위 Холерик 5,676(-1,977) / 3위 LACRO-POLE 5,280(-1,581)
- 4위 Надя 4,142(-489) / 6위 Simon "Ghost" Riley 3,598(+55) / 7위 thuhoa 3,258(+395)
- 8 gerardo 2,830 / 9 Iyo sky 2,280 / 10 Annabel 2,185 / 11 マタマユ 1,903
- 12 Harshal 1,387 / 13 Batuhan 1,288 / 14 Khao Zeus 1,020 / 15 Syffancipa 875
- 하트 3/5 · 보석 17,851 · 스트릭 818일 · 리그 마감 12-13 19:00
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

ROWS = '''          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:60%"></i></div>
            </div>
            <div class="xp">5676<small>-1977</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">5280<small>-1581</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">Надя</div>
              <div class="bar"><i style="width:44%"></i></div>
            </div>
            <div class="xp">4142<small>-489</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3653<small>-5758</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">Simon &quot;Ghost&quot; Riley</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3598<small>+55</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:35%"></i></div>
            </div>
            <div class="xp">3258<small>+395</small></div>
          </div>
        </div>
        '''

NOTE = (
    '01:00 순위 확인 <b>다이아몬드 리그 5위 3,653 XP</b> · 00:32~00:58 회차에서 '
    '유닛 200 첫 레슨(+15 XP) · 스토리 「日常のアート」(+28 XP) · 유닛 200 마지막 레슨(+13 XP) · '
    '하트 회복 연습(+5 XP)으로 <b>+61 XP</b>, 6위에서 <b>5위로 올라섰어요</b>. '
    '1위 Keith G10(9,411)와 <b>-5,758점</b> 차예요. 2위 Холерик Меланхольный 5,676 · 3위 LACRO-POLE 5,280 · '
    '4위 Надя 4,142(<b>-489</b>) · 6위 Simon &quot;Ghost&quot; Riley 3,598(<b>+55</b>) · '
    '7위 thuhoa 3,258(<b>+395</b>) · 8위 gerardo 2,830 · 9위 Iyo sky 2,280 · '
    '10위 Annabel Twinkleberry 2,185 · 11위 マタマユ 1,903 · 12위 Harshal 1,387 · 13위 Batuhan 1,288 · '
    '14위 Khao Zeus 1,020 · 15위 Syffancipa 875이에요. 5위 자리로 한 칸 올라섰고 '
    '<b>6위 Simon(3,598)과 +55점</b>, 7위 thuhoa와는 <b>+395점</b> 차예요. 4위 Надя(4,142)와는 <b>-489점</b> — '
    '점프 10회 거리예요. 12위 Harshal(1,387, 토너먼트 커트라인)과는 <b>+2,266점</b>, '
    '강등권 13위 Batuhan(1,288)과는 <b>+2,365점</b> 차로 안전해요. '
    '하트 <b>3/5</b>·보석 <b>17,851</b>·스트릭 <b>818일</b>, 리그 마감(12-13 19:00)까지 <b>1일</b> 남았어요.'
)

ROUTINE = (
    '12-12 00:32~00:58 회차는 점프 테스트가 유닛 201에 없어서 <b>일반 레슨·스토리</b>로 돌렸어요 — '
    '유닛 200 「식당에서 계산하고 포장 주문하기」 첫 레슨(+15 XP), 스토리 「日常のアート」(+28 XP), '
    '유닛 200 마지막 레슨(+13 XP)까지 마쳤고, 하트가 2개로 떨어져 <b>/practice</b>로 하트 1개를 회복했어요(+5 XP, 하트 3/5). '
    '01:00 확인 기준 <b>5위 · 3,653 XP</b>로 6위 Simon(3,598)을 <b>+55점</b> 차로 앞섰고, '
    '4위 Надя(4,142)와는 <b>-489점</b>이에요. 818일 연속 스트릭은 그대로 이어졌고, '
    '리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았어요. 다음 회차는 <b>01:00</b>에 이어서 돌아요.'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.12 00:22</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.12 01:00</div>', 1),
    ('<span>5개 방 · 12.12 00:22 기준</span>',
     '<span>5개 방 · 12.12 01:00 기준</span>', 1),
    ("var STATUS_VER = '20261212_0022';",
     "var STATUS_VER = '20261212_0100';", 1),

    ('<span class="chip p"><i></i>리그 6위 · 3,592 XP</span>',
     '<span class="chip p"><i></i>리그 5위 · 3,653 XP</span>', 1),
    ('<span class="t">🦉 듀오링고 6위 · 5위까지 -6</span>',
     '<span class="t">🦉 듀오링고 5위 · 4위까지 -489</span>', 1),
    ('<span class="desc">818일 연속 · 리그 6위 3,592 XP (-5,819)</span>',
     '<span class="desc">818일 연속 · 리그 5위 3,653 XP (-5,758)</span>', 1),
    ("'🦉 듀오링고 6위 · 5위까지 -6',",
     "'🦉 듀오링고 5위 · 4위까지 -489',", 1),

    ('<div class="cap">연속 스트릭 · 12-12 00:22 확인</div>',
     '<div class="cap">연속 스트릭 · 12-12 01:00 확인</div>', 1),
    ('<span class="chip p"><i></i>하트 4/5</span>',
     '<span class="chip p"><i></i>하트 3/5</span>', 1),
    ('<span class="chip g"><i></i>보석 17,842</span>',
     '<span class="chip g"><i></i>보석 17,851</span>', 1),
    ('<div class="tm" style="font-size:12px">6위 · 1위 -5,819 · 5위 -6</div>',
     '<div class="tm" style="font-size:12px">5위 · 1위 -5,758 · 4위 -489</div>', 1),
    ('<p class="foot">무료 계정 · 하트 4/5 · 보석 17,842개 · 12-12 00:22 기준</p>',
     '<p class="foot">무료 계정 · 하트 3/5 · 보석 17,851개 · 12-12 01:00 기준</p>', 1),

    ("'리그 6위 3,592 XP · 1위와 -5,819 차! 5위까지 -6! (00:22 확인분)',",
     "'리그 5위 3,653 XP · 1위와 -5,758 차! 4위까지 -489! (01:00 확인분)',", 1),
    ("'818일 스트릭 자정에 갱신! 🔥',",
     "'818일 스트릭 · 이제 리그 5위! 🔥',", 1),
    ("['owl', '818일 연속 스트릭! 새 주간 리그는 3,592 XP로 6위, 5위까지 -6점이에요 🦉', 42],",
     "['owl', '818일 연속 스트릭! 새 주간 리그는 3,653 XP로 5위, 4위까지 -489점이에요 🦉', 42],", 1),
    ("'1위와 -5,819점 차예요. 6위이고 5위까지 -6점이에요 🦉',",
     "'1위와 -5,758점 차예요. 5위이고 4위까지 -489점이에요 🦉',", 1),

    ('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-12 00:22 기준 · #124~#144</small></div>',
     '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-12 01:00 기준 · #124~#144</small></div>', 1),
    ('<li><b>@꿍이</b> — 00:22 기준 <b>6위 3,592 XP</b> · 1위와 -5,819점 · 5위까지 -6점 · 하트 4/5 · 818일 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 01:00 기준 <b>5위 3,653 XP</b> · 1위와 -5,758점 · 4위까지 -489점 · 하트 3/5 · 818일 · 리그 마감 12-13 19:00</li>', 1),
]

FOOT_OLD = '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.12 00:22 기준</p>'
FOOT_NEW = '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.12 01:00 기준</p>'

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    start_marker = '<div class="lb-row">\n            <div class="rk">2</div>'
    start = html.index(start_marker)
    end = html.index('<p class="note">00:22 순위 확인')
    old_block = html[start:end]
    if '3592<small>-5819</small>' not in old_block:
        raise SystemExit("[MISS] 리그 표 블록이 예상과 다릅니다")
    html = html[:start] + ROWS + html[end:]

    note_start = html.index('<p class="note">00:22 순위 확인')
    note_end = html.index('</p>', note_start) + 4
    html = html[:note_start] + '<p class="note">' + NOTE + '</p>' + html[note_end:]

    rout_start = html.index('<p class="note">12-12 00:01~00:21')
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
