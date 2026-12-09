#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 15:00 듀오링고 순위 확인 반영
- 다이아몬드 리그 4위 2,820 XP (1위 Keith G10 4,931과 -2,111)
- 2위 LACRO-POLE 4,019 (-1,199) · 3위 Холерик Меланхольный 3,105 (-285) · 5위 thuhoa 2,099 (+721)
- 학습 없이 확인만 · 하트 3/5 → 5/5(보석 18,160 → 17,810, -350) · 스트릭 815일
"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 기준 시각 ──────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.09 12:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.09 15:00</div>')
rep('<span>5개 방 · 12.09 12:00 기준</span>',
    '<span>5개 방 · 12.09 15:00 기준</span>')
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 12:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 15:00 기준</p>', 3)

# ── 지도·방 목록·말풍선 ────────────────────────────
rep('<span class="chip p"><i></i>리그 3위 · 2,760 XP</span>',
    '<span class="chip p"><i></i>리그 4위 · 2,820 XP</span>')
rep('<span class="desc">815일 연속 · 리그 3위 2,760 XP (-2,171)</span>',
    '<span class="desc">815일 연속 · 리그 4위 2,820 XP (-2,111)</span>')
rep('🦉 듀오링고 3위 · -2,171 추격 중',
    '🦉 듀오링고 4위 · -2,111 추격 중', 2)

# ── 리더보드 표 (1~4위, 나는 4위) ──────────────────
rep('<div class="head-note">3위 🦉</div>',
    '<div class="head-note">4위 🦉</div>')

old_lb = html[html.index('<div class="lb">'):]
old_lb = old_lb[:old_lb.index('<p class="note">')]
new_lb = '''<div class="lb">
          <div class="lb-row">
            <div class="rk">1</div>
            <div class="who">
              <div class="nm">Keith G10</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">4931<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">2</div>
            <div class="who">
              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:82%"></i></div>
            </div>
            <div class="xp">4019<small>-912</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">Холерик Меланхольный</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">3105<small>-1826</small></div>
          </div>
          <div class="lb-row me">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:57%"></i></div>
            </div>
            <div class="xp">2820<small>-2111</small></div>
          </div>
        </div>
        '''
html = html.replace(old_lb, new_lb, 1)

# ── 순위 메모 ─────────────────────────────────────
old_note = html[html.index('<p class="note">12:00 순위 확인'):]
old_note = old_note[:old_note.index('</p>') + 4]
new_note = ('<p class="note">15:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 4위 2,820 XP</b> · '
            '1위 Keith G10(4,931)와 <b>-2,111점</b> 차예요. 2위 LACRO-POLE 4,019 · '
            '3위 Холерик Меланхольный 3,105 · 5위 thuhoa 2,099 · 6위 Levy Rosman 1,548 · 7위 Надя 1,537 · '
            '8위 gerardo 1,300 · 9위 Batuhan 1,248 · 10위 Iyo sky 1,210 · 11위 マタマユ 1,180 · '
            '12위 Harshal 955이에요. 12:00의 2,760 XP에서 <b>+60점</b>이 쌓였지만 2위 LACRO-POLE이 '
            '2,867→4,019(<b>+1,152</b>), 3위 Холерик이 2,589→3,105(<b>+516</b>)로 앞서 나가며 3위에서 '
            '<b>4위</b>로 내려왔어요 — 3위와 <b>-285점</b>, 5위와 <b>+721점</b> 차예요. '
            '하트는 3/5에서 <b>5/5</b>로 회복됐고(보석 18,160→17,810, <b>-350</b>), 스트릭 <b>815일</b>은 그대로예요.</p>')
html = html.replace(old_note, new_note, 1)

rep('<div class="tm" style="font-size:12px">3위 · 1위 -2,171 추격</div>',
    '<div class="tm" style="font-size:12px">4위 · 1위 -2,111 추격</div>')

# ── 오늘의 루틴 메모 ──────────────────────────────
old_rt = html[html.index('<p class="note">12-09는 직접 학습 없이'):]
old_rt = old_rt[:old_rt.index('</p>') + 4]
new_rt = ('<p class="note">12-09는 직접 학습 없이 <b>순위·스트릭만 확인</b>하는 날이에요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
          '12:00 <b>2,760 XP</b> → 15:00 <b>2,820 XP</b>로 <b>+60 XP</b>가 쌓였어요. '
          '2위 LACRO-POLE(4,019)과는 <b>-1,199점</b>, 3위 Холерик(3,105)과는 <b>-285점</b>, 5위 thuhoa(2,099)와는 <b>+721점</b> 차예요. '
          '하트는 3/5 → <b>5/5</b>로 회복(보석 18,160 → <b>17,810</b>)됐고 스트릭 <b>815일</b>은 그대로예요.</p>')
html = html.replace(old_rt, new_rt, 1)

# ── 하트 칩·듀오링고 푸터 ─────────────────────────
rep('<span class="chip p"><i></i>하트 3/5</span>',
    '<span class="chip p"><i></i>하트 5/5</span>')
rep('<span class="chip g"><i></i>보석 18,160</span>',
    '<span class="chip g"><i></i>보석 17,810</span>')
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 18,160개 · 12-09 12:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 17,810개 · 12-09 15:00 기준</p>')

# ── 대화·말풍선 스크립트 ───────────────────────────
rep("'리그 3위 2,760 XP · 1위와 -2,171 차!'",
    "'리그 4위 2,820 XP · 1위와 -2,111 차!'")
rep("'815일 연속 스트릭! 새 주간 리그는 2,760 XP로 3위, 1위와 -2,171점 차예요 🦉'",
    "'815일 연속 스트릭! 새 주간 리그는 2,820 XP로 4위, 1위와 -2,111점 차예요 🦉'")
rep("'1위와 -2,171점 차예요. 3위를 지키고 있고 2위까지 -107점이에요 🦉'",
    "'1위와 -2,111점 차예요. 4위이고 3위까지 -285점이에요 🦉'")
rep("var STATUS_VER = '20261209_1200';",
    "var STATUS_VER = '20261209_1500';")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK")
