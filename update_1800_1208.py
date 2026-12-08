#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-08 18:00 듀오링고 순위 확인 반영
- 다이아몬드 리그 3위 2,124 XP (1위 Keith G10 4,910과 -2,786)
- 2위 LACRO-POLE 2,867 · 4위 Холерик 2,108 · 5위 thuhoa 1,888
- 학습 없이 확인만 · 하트 5/5 · 보석 18,137 · 스트릭 814일
"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 기준 시각 ──────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.08 15:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.08 18:00</div>')
rep('<span>5개 방 · 12.08 12:00 기준</span>',
    '<span>5개 방 · 12.08 18:00 기준</span>')
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.08 12:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.08 18:00 기준</p>', 3)

# ── 지도·방 목록·말풍선 ────────────────────────────
rep('<span class="chip p"><i></i>리그 5위 · 1,864 XP</span>',
    '<span class="chip p"><i></i>리그 3위 · 2,124 XP</span>')
rep('<span class="desc">814일 연속 · 리그 5위 1,864 XP (-3,046)</span>',
    '<span class="desc">814일 연속 · 리그 3위 2,124 XP (-2,786)</span>')
rep('🦉 듀오링고 5위 · -3,046 추격 중',
    '🦉 듀오링고 3위 · -2,786 추격 중', 2)

# ── 보석 ──────────────────────────────────────────
rep('<span class="chip g"><i></i>보석 18,132</span>',
    '<span class="chip g"><i></i>보석 18,137</span>')

# ── 리더보드 표 ───────────────────────────────────
rep('<div class="head-note">5위 🦉</div>',
    '<div class="head-note">3위 🦉</div>')
rep('''          <div class="lb-row me">
            <div class="rk">5</div>''',
    '''          <div class="lb-row me">
            <div class="rk">3</div>''')
rep('<div class="bar"><i style="width:38%"></i></div>',
    '<div class="bar"><i style="width:43%"></i></div>')
rep('<div class="xp">1864<small>-3046</small></div>',
    '<div class="xp">2124<small>-2786</small></div>')

# ── 순위 메모 ─────────────────────────────────────
old_note = html[html.index('<p class="note">15:00 순위 확인'):]
old_note = old_note[:old_note.index('</p>') + 4]
new_note = ('<p class="note">18:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 3위 2,124 XP</b> · '
            '1위 Keith G10(4,910)와 <b>-2,786점</b> 차예요. 2위 LACRO-POLE 2,867 · 4위 Холерик Меланхольный 2,108 · '
            '5위 thuhoa 1,888 · 6위 Надя 1,338 · 7위 Batuhan 1,240 · 8위 Iyo sky 1,150 · 9위 Levy Rosman 1,128 · '
            '10위 gerardo 1,070 · 11위 Annabel Twinkleberry 847 · 12위 Harshal 833이에요. '
            '15:00의 1,864 XP에서 <b>+260점</b>이 쌓여 5위에서 <b>두 계단 올라 3위</b>가 됐고, '
            '2위 LACRO-POLE과는 <b>-743점</b>, 4위 Холерик과는 <b>+16점</b> 차예요</p>')
html = html.replace(old_note, new_note, 1)

rep('<div class="tm" style="font-size:12px">5위 · 1위 -3,046 추격</div>',
    '<div class="tm" style="font-size:12px">3위 · 1위 -2,786 추격</div>')

# ── 오늘의 루틴 메모 ──────────────────────────────
old_rt = html[html.index('<p class="note">12-08은 직접 학습 없이'):]
old_rt = old_rt[:old_rt.index('</p>') + 4]
new_rt = ('<p class="note">12-08은 직접 학습 없이 <b>순위·스트릭만 확인</b>하는 날이에요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
          '15:00 1,864 XP → 18:00 <b>2,124 XP</b>로 <b>+260 XP</b>가 쌓여 5위에서 <b>3위</b>로 올랐어요. '
          '2위 LACRO-POLE(2,867)과 <b>-743점</b>, 4위 Холерик(2,108)과는 <b>+16점</b> 차라 다음 회차에 자리가 바뀔 수 있어요. '
          '하트 <b>5/5</b> · 보석 <b>18,137</b>개 · 스트릭 <b>814일</b>이에요.</p>')
html = html.replace(old_rt, new_rt, 1)

# ── 듀오링고 푸터 ─────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,132개 · 12-08 15:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,137개 · 12-08 18:00 기준</p>')

# ── 대화·말풍선 스크립트 ───────────────────────────
rep("'리그 5위 1,864 XP · 1위와 -3,046 차!'",
    "'리그 3위 2,124 XP · 1위와 -2,786 차!'")
rep("['owl', '814일 연속 스트릭! 새 주간 리그는 1,864 XP로 5위, 1위와 -3,046점 차예요 🦉', 42]",
    "['owl', '814일 연속 스트릭! 새 주간 리그는 2,124 XP로 3위, 1위와 -2,786점 차예요 🦉', 42]")
rep("'1위와 -3,046점 차예요. 15시 확인에서 4위와 24점 차까지 붙었어요 🦉'",
    "'1위와 -2,786점 차예요. 15시 5위에서 3위로 두 계단 올랐어요 🦉'")
rep("var STATUS_VER = '20261208_1500';",
    "var STATUS_VER = '20261208_1800';")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK")
