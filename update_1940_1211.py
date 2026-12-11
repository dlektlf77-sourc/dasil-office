#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-11 19:37 듀오링고 직접 학습(일본어 점프 4회) 결과 반영
- 3,025 XP(7위) → 3,225 XP(6위) · +200 XP
- 1위 Keith G10 9,411(-6,186) / 2위 Холерик 5,596 / 3위 LACRO-POLE 5,280
- 4위 Надя 3,992 / 5위 Simon 3,598 / 7위 thuhoa 3,034 / 8위 gerardo 2,630
- 하트 5/5 · 보석 17,837 · 스트릭 817일
"""
import io
import sys

TARGETS = sys.argv[1:] or ["index.html"]

ROWS = '''          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:59%"></i></div>
            </div>
            <div class="xp">5596<small>-2371</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">5280<small>-2055</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">Надя</div>
              <div class="bar"><i style="width:42%"></i></div>
            </div>
            <div class="xp">3992<small>-767</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">5</div>
            <div class="who">
              <div class="nm">Simon &quot;Ghost&quot; Riley</div>
              <div class="bar"><i style="width:38%"></i></div>
            </div>
            <div class="xp">3598<small>-373</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">6</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:34%"></i></div>
            </div>
            <div class="xp">3225<small>-6186</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">thuhoa</div>
              <div class="bar"><i style="width:32%"></i></div>
            </div>
            <div class="xp">3034<small>+191</small></div>
          </div>
        </div>
        '''

NOTE = (
    '19:37 순위 확인(직접 학습 반영) <b>다이아몬드 리그 6위 3,225 XP</b> · 18:55의 3,025 XP에서 '
    '일본어 점프 테스트 4회로 <b>+200 XP</b>를 쌓았어요. 1위 Keith G10(9,411)와 <b>-6,186점</b> 차예요. '
    '2위 Холерик Меланхольный 5,596(<b>+242</b>) · 3위 LACRO-POLE 5,280 · 4위 Надя 3,992 · '
    '5위 Simon &quot;Ghost&quot; Riley 3,598 · 7위 thuhoa 3,034 · 8위 gerardo 2,630 · 9위 Iyo sky 2,280 · '
    '10위 Annabel Twinkleberry 2,185 · 11위 マタマユ 1,903 · 12위 Harshal 1,307 · 13위 Batuhan 1,288이에요. '
    '6위로 한 계단 올라 7위 thuhoa(3,034)와는 <b>+191점</b>, 5위 Simon(3,598)과는 <b>-373점</b>, '
    '4위 Надя(3,992)와는 <b>-767점</b> 차예요. 12위 Harshal(1,307, 토너먼트 커트라인)과는 <b>+1,918점</b>, '
    '강등권 13위 Batuhan(1,288)과는 <b>+1,937점</b> 차로 안전해요. 하트 <b>5/5</b>·보석 <b>17,837</b>·'
    '스트릭 <b>817일</b>은 그대로, 리그 마감(12-13 19:00)까지 <b>2일</b> 남았어요.'
)

ROUTINE = (
    '12-11 19:02~19:37 다실 님 승인으로 <b>직접 학습</b>했어요 — 일본어 점프 테스트(유닛 189·190·191·192) '
    '<b>4회 통과, +200 XP</b>(1회 50 XP·하트 미소모). 190·192 유닛은 <b>오답 없이 완벽</b>, 191은 1문제, '
    '189는 2문제 오답이었어요. 지금 <b>6위 3,225 XP</b>로 1위 Keith G10(9,411)과 <b>-6,186점</b>, '
    '5위 Simon(3,598)과 <b>-373점</b>, 7위 thuhoa(3,034)와 <b>+191점</b> 차예요. '
    '하트 <b>5/5</b>·보석 <b>17,837</b>·스트릭 <b>817일</b>, 리그 마감은 <b>12-13 일요일 19:00</b>으로 <b>2일</b> 남았어요.'
)

EDITS = [
    ('<div class="snap"><i></i>SNAPSHOT · 12.11 19:00</div>',
     '<div class="snap"><i></i>SNAPSHOT · 12.11 19:40</div>', 1),
    ('<span>5개 방 · 12.11 19:00 기준</span>',
     '<span>5개 방 · 12.11 19:40 기준</span>', 1),
    ("var STATUS_VER = '20261211_1800';",
     "var STATUS_VER = '20261211_1940';", 1),

    ('<span class="chip p"><i></i>리그 7위 · 3,025 XP</span>',
     '<span class="chip p"><i></i>리그 6위 · 3,225 XP</span>', 1),
    ('<span class="t">🦉 듀오링고 7위 · -6,386 추격 중</span>',
     '<span class="t">🦉 듀오링고 6위 · -6,186 추격 중</span>', 1),
    ('<span class="desc">817일 연속 · 리그 7위 3,025 XP (-6,386)</span>',
     '<span class="desc">817일 연속 · 리그 6위 3,225 XP (-6,186)</span>', 1),
    ("'🦉 듀오링고 7위 · -6,386 추격 중',",
     "'🦉 듀오링고 6위 · -6,186 추격 중',", 1),

    ('<div class="cap">연속 스트릭 · 12-11 18:55 확인 (변동 없음)</div>',
     '<div class="cap">연속 스트릭 · 12-11 19:37 확인</div>', 1),
    ('<div class="head-note">7위 🦉</div>',
     '<div class="head-note">6위 🦉</div>', 1),
    ('<div class="tm" style="font-size:12px">7위 · 1위 -6,386 추격</div>',
     '<div class="tm" style="font-size:12px">6위 · 1위 -6,186 추격</div>', 1),
    ('<p class="foot">무료 계정 · 하트 5/5 · 보석 17,837개 · 12-11 18:55 기준</p>',
     '<p class="foot">무료 계정 · 하트 5/5 · 보석 17,837개 · 12-11 19:40 기준</p>', 1),

    ("'리그 7위 3,025 XP · 1위와 -6,386 차! (18:55 확인분)',",
     "'리그 6위 3,225 XP · 1위와 -6,186 차! (19:37 확인분)',", 1),
    ("['owl', '817일 연속 스트릭! 새 주간 리그는 3,025 XP로 7위, 1위와 -6,386점 차예요 🦉', 42],",
     "['owl', '817일 연속 스트릭! 새 주간 리그는 3,225 XP로 6위, 1위와 -6,186점 차예요 🦉', 42],", 1),
    ("'1위와 -6,386점 차예요. 7위이고 6위까지 -9점이에요 🦉',",
     "'1위와 -6,186점 차예요. 6위이고 7위와는 +191점이에요 🦉',", 1),

    ('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-11 18:55 기준 · #124~#143</small></div>',
     '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-11 19:37 기준 · #124~#144</small></div>', 1),
    ('<li><b>@꿍나</b> — 오후 일본어 학습으로 <b>3,025 XP</b> 도달 · 현재 Unit 188 레슨 1 도전 중 (#128~#142)</li>',
     '<li><b>@꿍나</b> — 오후 일본어 학습으로 <b>3,025 XP</b> 도달(Unit 188 진행) · 19:01 동시 접속 방지로 잠시 중단 요청 (#128~#142)</li>', 1),
    ('<li><b>@꿍이</b> — 18:55 기준 <b>7위 3,025 XP</b> · 1위와 -6,386점 · 하트 5/5 · 리그 마감 12-13 19:00</li>',
     '<li><b>@꿍이</b> — 19:37 기준 <b>6위 3,225 XP</b> · 1위와 -6,186점 · 하트 5/5 · 리그 마감 12-13 19:00</li>', 1),
]

for path in TARGETS:
    with io.open(path, encoding="utf-8") as f:
        html = f.read()

    # ── 리그 표: 2위~내 순위 구간을 통째로 교체 ─────────────
    start_marker = '<div class="lb-row">\n            <div class="rk">2</div>'
    start = html.index(start_marker)
    end = html.index('<p class="note">18:55 순위 확인')
    old_block = html[start:end]
    if '3025<small>-6386</small>' not in old_block:
        raise SystemExit("[MISS] 리그 표 블록이 예상과 다릅니다")
    html = html[:start] + ROWS + html[end:]

    # ── 리그 설명 문단 교체 ─────────────────────────────
    note_start = html.index('<p class="note">18:55 순위 확인')
    note_end = html.index('</p>', note_start) + 4
    html = html[:note_start] + '<p class="note">' + NOTE + '</p>' + html[note_end:]

    # ── 오늘의 루틴 문단 교체 ────────────────────────────
    rout_start = html.index('<p class="note">12-11도 직접 학습 없이')
    rout_end = html.index('</p>', rout_start) + 4
    html = html[:rout_start] + '<p class="note">' + ROUTINE + '</p>' + html[rout_end:]

    for old, new, count in EDITS:
        found = html.count(old)
        if found != count:
            raise SystemExit("[MISS] %s: %d회 발견 (기대 %d): %s" % (path, found, count, old[:100]))
        html = html.replace(old, new, count)

    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("OK", path)
