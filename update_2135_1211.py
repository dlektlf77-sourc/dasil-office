#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-11 21:35 듀오링고 순위 확인 (21시 점프 테스트 타임아웃 뒤 실제 반영분)
- 3,225 XP(6위) → 3,435 XP(6위) · +210 XP
- 1위 Keith G10 9,411(-5,976) / 2위 Холерик 5,676(+80) / 3위 LACRO-POLE 5,280
- 4위 Надя 4,142(+150) / 5위 Simon 3,598 / 7위 thuhoa 3,034(+401)
- 8 gerardo 2,630 / 9 Iyo sky 2,280 / 10 Annabel 2,185 / 11 マタマユ 1,903
- 12 Harshal 1,307 / 13 Batuhan 1,288 / 14 Khao Zeus 1,020 / 15 Syffancipa 875
- 하트 5/5 · 보석 17,837 · 스트릭 817일 · 리그 마감 12-13 19:00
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
            <div class="xp">5676<small>-2241</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">5280<small>-1845</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">Надя</div>
              <div class="bar"><i style="width:44%"></i></div>
            </div>
            <div class="xp">4142<small>-707</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">Simon &quot;Ghost&quot; Riley</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3598<small>-163</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:36%"></i></div>
            </div>
            <div class="xp">3435<small>-5976</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:32%"></i></div>
            </div>
            <div class="xp">3034<small>+401</small></div>
          </div>
        </div>
        '''

NOTE = (
    '21:35 순위 확인 <b>다이아몬드 리그 6위 3,435 XP</b> · 19:37의 3,225 XP에서 21시 회차 학습분 '
    '<b>+210 XP</b>가 실제로 반영됐어요. 1위 Keith G10(9,411)와 <b>-5,976점</b> 차예요. '
    '2위 Холерик Меланхольный 5,676(19:37 5,596 → <b>+80</b>) · 3위 LACRO-POLE 5,280 · '
    '4위 Надя 4,142(19:37 3,992 → <b>+150</b>) · 5위 Simon &quot;Ghost&quot; Riley 3,598 · '
    '7위 thuhoa 3,034 · 8위 gerardo 2,630 · 9위 Iyo sky 2,280 · 10위 Annabel Twinkleberry 2,185 · '
    '11위 マタマユ 1,903 · 12위 Harshal 1,307 · 13위 Batuhan 1,288 · 14위 Khao Zeus 1,020 · '
    '15위 Syffancipa 875이에요. 6위 자리는 그대로인데 <b>5위 Simon(3,598)과 -163점</b>까지 좁혀 '
    '한 번만 더 점프를 통과하면 5위예요. 7위 thuhoa(3,034)와는 <b>+401점</b>, 4위 Надя(4,142)와는 '
    '<b>-707점</b> 차예요. 12위 Harshal(1,307, 토너먼트 커트라인)과는 <b>+2,128점</b>, 강등권 '
    '13위 Batuhan(1,288)과는 <b>+2,147점</b> 차로 안전해요. 하트 <b>5/5</b>·보석 <b>17,837</b>·'
    '스트릭 <b>817일</b>은 그대로, 리그 마감(12-13 19:00)까지 <b>1일</b>(약 45시간) 남았어요.'
)

ROUTINE = (
    '12-11 19:02~19:37 다실 님 승인으로 <b>직접 학습</b>해 일본어 점프 테스트 4회(+200 XP, 하트 미소모)를 '
    '통과했고, 21:00 회차에서도 점프 테스트를 이어가 <b>+210 XP</b>가 더 반영됐어요. 다만 21시 회차 '
    '서브에이전트는 32분 타임아웃으로 끝나 통과 유닛 수는 확인하지 못했고, 화면에 반영된 순위·XP만 확인했어요. '
    '지금 <b>6위 3,435 XP</b>로 1위 Keith G10(9,411)과 <b>-5,976점</b>, 5위 Simon(3,598)과는 <b>-163점</b> '
    '— 점프 한 번이면 5위예요. 7위 thuhoa(3,034)와는 <b>+401점</b> 차. 하트 <b>5/5</b>·보석 <b>17,837</b>·'
    '스트릭 <b>817일</b>, 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았어요.'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.11 19:40</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.11 21:35</div>', 1),
    ('<span>5개 방 · 12.11 19:40 기준</span>',
     '<span>5개 방 · 12.11 21:35 기준</span>', 1),
    ("var STATUS_VER = '20261211_1940';",
     "var STATUS_VER = '20261211_2135';", 1),

    ('<span class="chip p"><i></i>리그 6위 · 3,225 XP</span>',
     '<span class="chip p"><i></i>리그 6위 · 3,435 XP</span>', 1),
    ('<span class="t">🦉 듀오링고 6위 · -6,186 추격 중</span>',
     '<span class="t">🦉 듀오링고 6위 · -5,976 추격 중</span>', 1),
    ('<span class="desc">817일 연속 · 리그 6위 3,225 XP (-6,186)</span>',
     '<span class="desc">817일 연속 · 리그 6위 3,435 XP (-5,976)</span>', 1),
    ("'🦉 듀오링고 6위 · -6,186 추격 중',",
     "'🦉 듀오링고 6위 · -5,976 추격 중',", 1),

    ('<div class="cap">연속 스트릭 · 12-11 19:37 확인</div>',
     '<div class="cap">연속 스트릭 · 12-11 21:35 확인</div>', 1),
    ('<span class="chip g"><i></i>보석 17,832</span>',
     '<span class="chip g"><i></i>보석 17,837</span>', 1),
    ('<div class="tm" style="font-size:12px">6위 · 1위 -6,186 추격</div>',
     '<div class="tm" style="font-size:12px">6위 · 1위 -5,976 · 5위 -163</div>', 1),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 17,837개 · 12-11 19:40 기준</p>',
     '<p class="foot">무료 계정 · 하트 5/5 · 보석 17,837개 · 12-11 21:35 기준</p>', 1),

    ("'리그 6위 3,225 XP · 1위와 -6,186 차! (19:37 확인분)',",
     "'리그 6위 3,435 XP · 1위와 -5,976 차! 5위까지 -163! (21:35 확인분)',", 1),
    ("['owl', '817일 연속 스트릭! 새 주간 리그는 3,225 XP로 6위, 1위와 -6,186점 차예요 🦉', 42],",
     "['owl', '817일 연속 스트릭! 새 주간 리그는 3,435 XP로 6위, 1위와 -5,976점 차예요 🦉', 42],", 1),
    ("'1위와 -6,186점 차예요. 6위이고 7위와는 +191점이에요 🦉',",
     "'1위와 -5,976점 차예요. 6위이고 5위까지 -163점이에요 🦉',", 1),

    ('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-11 19:37 기준 · #124~#144</small></div>',
     '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-11 21:35 기준 · #124~#144</small></div>', 1),
    ('<li><b>@꿍이</b> — 19:37 기준 <b>6위 3,225 XP</b> · 1위와 -6,186점 · 하트 5/5 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 21:35 기준 <b>6위 3,435 XP</b> · 1위와 -5,976점 · 5위까지 -163점 · 하트 5/5 · 리그 마감 12-13 19:00</li>', 1),
]

FOOT_OLD = '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.11 19:00 기준</p>'
FOOT_NEW = '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.11 21:35 기준</p>'

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    # ── 리그 표: 2위~내 순위 구간을 통째로 교체 ─────────────
    start_marker = '<div class="lb-row">\n            <div class="rk">2</div>'
    start = html.index(start_marker)
    end = html.index('<p class="note">19:37 순위 확인')
    old_block = html[start:end]
    if '3225<small>-6186</small>' not in old_block:
        raise SystemExit("[MISS] 리그 표 블록이 예상과 다릅니다")
    html = html[:start] + ROWS + html[end:]

    # ── 리그 설명 문단 교체 ─────────────────────────────
    note_start = html.index('<p class="note">19:37 순위 확인')
    note_end = html.index('</p>', note_start) + 4
    html = html[:note_start] + '<p class="note">' + NOTE + '</p>' + html[note_end:]

    # ── 오늘의 루틴 문단 교체 ────────────────────────────
    rout_start = html.index('<p class="note">12-11 19:02~19:37')
    rout_end = html.index('</p>', rout_start) + 4
    html = html[:rout_start] + '<p class="note">' + ROUTINE + '</p>' + html[rout_end:]

    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, count, old[:100]))
        html = html.replace(old, new, count)

    # ── 페이지 하단 기준 시각(전용 푸터 3곳) ────────────────
    found = html.count(FOOT_OLD)
    if found != 3:
        raise SystemExit("[MISS] 전용 푸터 %d회 발견 (기대 3)" % found)
    html = html.replace(FOOT_OLD, FOOT_NEW)

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
