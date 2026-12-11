#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 00:22 듀오링고 순위 확인 (00시 일본어 점프 테스트 3회 뒤 실제 반영분)
- 3,442 XP(6위) → 3,592 XP(6위) · +150 XP (점프 3회 × +50)
- 1위 Keith G10 9,411(-5,819) / 2위 Холерик 5,676 / 3위 LACRO-POLE 5,280
- 4위 Надя 4,142 / 5위 Simon 3,598(-6) / 7위 thuhoa 3,258(+334)
- 8 gerardo 2,830 / 9 Iyo sky 2,280 / 10 Annabel 2,185 / 11 マタマユ 1,903
- 12 Harshal 1,307 / 13 Batuhan 1,288 / 14 Khao Zeus 1,020 / 15 Syffancipa 875
- 하트 4/5 · 보석 17,842 · 스트릭 818일 · 리그 마감 12-13 19:00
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
            <div class="xp">3598<small>-6</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3592<small>-5819</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:35%"></i></div>
            </div>
            <div class="xp">3258<small>+334</small></div>
          </div>
        </div>
        '''

NOTE = (
    '00:22 순위 확인 <b>다이아몬드 리그 6위 3,592 XP</b> · 자정 넘어 00시 회차에서 일본어 점프 테스트 '
    '3회(<b>+150 XP</b>)를 통과한 점수가 그대로 반영됐어요. 이번 학습으로 <b>818일 연속 스트릭</b>이 '
    '갱신됐어요. 1위 Keith G10(9,411)와 <b>-5,819점</b> 차예요. 2위 Холерик Меланхольный 5,676 · '
    '3위 LACRO-POLE 5,280 · 4위 Надя 4,142 · 5위 Simon &quot;Ghost&quot; Riley 3,598 · '
    '7위 thuhoa 3,258(21:35 3,034 → <b>+224</b>) · 8위 gerardo 2,830 · 9위 Iyo sky 2,280 · '
    '10위 Annabel Twinkleberry 2,185 · 11위 マタマユ 1,903 · 12위 Harshal 1,307 · 13위 Batuhan 1,288 · '
    '14위 Khao Zeus 1,020 · 15위 Syffancipa 875이에요. 6위 자리는 그대로인데 <b>5위 Simon(3,598)과 '
    '-6점</b> — 점프 한 번만 더 통과하면 5위예요. 7위 thuhoa(3,258)와는 <b>+334점</b>, '
    '4위 Надя(4,142)와는 <b>-550점</b> 차예요. 12위 Harshal(1,307, 토너먼트 커트라인)과는 '
    '<b>+2,285점</b>, 강등권 13위 Batuhan(1,288)과는 <b>+2,304점</b> 차로 안전해요. '
    '하트 <b>4/5</b>·보석 <b>17,842</b>·스트릭 <b>818일</b>, 리그 마감(12-13 19:00)까지 <b>1일</b> 남았어요.'
)

ROUTINE = (
    '12-12 00:01~00:21 자정 회차에서 <b>일본어 점프 테스트 3회</b>(+150 XP, 하트 미소모)를 연속 통과했어요 — '
    '유닛 197·199·200이 열렸고 세 번 모두 <b>오답 0</b>이었어요. 이어서 <b>818일 연속 스트릭</b>이 갱신됐고, '
    '00:22 확인 기준 <b>6위 3,592 XP</b>로 1위 Keith G10(9,411)과 <b>-5,819점</b>, '
    '5위 Simon(3,598)과는 <b>-6점</b> — 점프 한 번이면 5위예요. 7위 thuhoa(3,258)와는 <b>+334점</b> 차. '
    '하트 <b>4/5</b>·보석 <b>17,842</b>, 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>1일</b> 남았어요. '
    '다음 회차는 <b>00:30</b>에 이어서 돌아요.'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.11 21:35</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.12 00:22</div>', 1),
    ('<span>5개 방 · 12.11 21:35 기준</span>',
     '<span>5개 방 · 12.12 00:22 기준</span>', 1),
    ("var STATUS_VER = '20261211_2135';",
     "var STATUS_VER = '20261212_0022';", 1),

    ('<span class="chip p"><i></i>리그 6위 · 3,435 XP</span>',
     '<span class="chip p"><i></i>리그 6위 · 3,592 XP</span>', 1),
    ('<span class="t">🦉 듀오링고 6위 · -5,976 추격 중</span>',
     '<span class="t">🦉 듀오링고 6위 · 5위까지 -6</span>', 1),
    ('<span class="desc">817일 연속 · 리그 6위 3,435 XP (-5,976)</span>',
     '<span class="desc">818일 연속 · 리그 6위 3,592 XP (-5,819)</span>', 1),
    ("'🦉 듀오링고 6위 · -5,976 추격 중',",
     "'🦉 듀오링고 6위 · 5위까지 -6',", 1),

    ('<div class="n">817<small>일</small></div>',
     '<div class="n">818<small>일</small></div>', 1),
    ('<div class="cap">연속 스트릭 · 12-11 21:35 확인</div>',
     '<div class="cap">연속 스트릭 · 12-12 00:22 확인</div>', 1),
    ('<span class="chip p"><i></i>하트 5/5</span>',
     '<span class="chip p"><i></i>하트 4/5</span>', 1),
    ('<span class="chip g"><i></i>보석 17,837</span>',
     '<span class="chip g"><i></i>보석 17,842</span>', 1),
    ('<div class="tm" style="font-size:12px">6위 · 1위 -5,976 · 5위 -163</div>',
     '<div class="tm" style="font-size:12px">6위 · 1위 -5,819 · 5위 -6</div>', 1),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 17,837개 · 12-11 21:35 기준</p>',
     '<p class="foot">무료 계정 · 하트 4/5 · 보석 17,842개 · 12-12 00:22 기준</p>', 1),

    ("'리그 6위 3,435 XP · 1위와 -5,976 차! 5위까지 -163! (21:35 확인분)',",
     "'리그 6위 3,592 XP · 1위와 -5,819 차! 5위까지 -6! (00:22 확인분)',", 1),
    ("'817일 스트릭 오늘도 갱신 🔥',",
     "'818일 스트릭 자정에 갱신! 🔥',", 1),
    ("['owl', '817일 연속 스트릭! 새 주간 리그는 3,435 XP로 6위, 1위와 -5,976점 차예요 🦉', 42],",
     "['owl', '818일 연속 스트릭! 새 주간 리그는 3,592 XP로 6위, 5위까지 -6점이에요 🦉', 42],", 1),
    ("'1위와 -5,976점 차예요. 6위이고 5위까지 -163점이에요 🦉',",
     "'1위와 -5,819점 차예요. 6위이고 5위까지 -6점이에요 🦉',", 1),
    ("'스트릭은 817일째! 끊기지 않게 챙길게요',",
     "'스트릭은 818일째! 끊기지 않게 챙길게요',", 1),

    ('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-11 21:35 기준 · #124~#144</small></div>',
     '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-12 00:22 기준 · #124~#144</small></div>', 1),
    ('<li><b>@꿍이</b> — 21:35 기준 <b>6위 3,435 XP</b> · 1위와 -5,976점 · 5위까지 -163점 · 하트 5/5 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 00:22 기준 <b>6위 3,592 XP</b> · 1위와 -5,819점 · 5위까지 -6점 · 하트 4/5 · 818일 · 리그 마감 12-13 19:00</li>', 1),
]

FOOT_OLD = '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.11 21:35 기준</p>'
FOOT_NEW = '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.12 00:22 기준</p>'

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    start_marker = '<div class="lb-row">\n            <div class="rk">2</div>'
    start = html.index(start_marker)
    end = html.index('<p class="note">21:35 순위 확인')
    old_block = html[start:end]
    if '3435<small>-5976</small>' not in old_block:
        raise SystemExit("[MISS] 리그 표 블록이 예상과 다릅니다")
    html = html[:start] + ROWS + html[end:]

    note_start = html.index('<p class="note">21:35 순위 확인')
    note_end = html.index('</p>', note_start) + 4
    html = html[:note_start] + '<p class="note">' + NOTE + '</p>' + html[note_end:]

    rout_start = html.index('<p class="note">12-11 19:02~19:37')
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
