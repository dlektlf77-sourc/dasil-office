#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 00:00 듀오링고 순위 확인 반영
- 다이아몬드 리그 4위 2,409 XP (1위 Keith G10 4,910과 -2,501)
- 2위 LACRO-POLE 2,867 (-458) · 3위 Холерик 2,464 (-55) · 5위 thuhoa 1,921 (+488)
- 21:00(3위 2,199 XP) 대비 +210 XP, Холерик +301로 4위로 한 자리 하락
- 학습 없이 확인만 · 하트 5/5 · 보석 18,147 · 스트릭 814일
"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 기준 시각 ──────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.08 21:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.09 00:00</div>')
rep('<span>5개 방 · 12.08 21:00 기준</span>',
    '<span>5개 방 · 12.09 00:00 기준</span>')
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.08 21:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 00:00 기준</p>', 3)

# ── 지도·방 목록·말풍선 ────────────────────────────
rep('<span class="chip p"><i></i>리그 3위 · 2,199 XP</span>',
    '<span class="chip p"><i></i>리그 4위 · 2,409 XP</span>')
rep('<span class="desc">814일 연속 · 리그 3위 2,199 XP (-2,711)</span>',
    '<span class="desc">814일 연속 · 리그 4위 2,409 XP (-2,501)</span>')
rep('🦉 듀오링고 3위 · -2,711 추격 중',
    '🦉 듀오링고 4위 · -2,501 추격 중', 2)

# ── 리더보드 표 ───────────────────────────────────
rep('<div class="head-note">3위 🦉</div>', '<div class="head-note">4위 🦉</div>')
rep('<div class="bar"><i style="width:45%"></i></div>',
    '<div class="bar"><i style="width:49%"></i></div>')
rep('<div class="xp">2199<small>-2711</small></div>',
    '<div class="xp">2409<small>-2501</small></div>')

# 내 순위 칸 번호
rep('''          <div class="lb-row me">
            <div class="rk">3</div>''',
    '''          <div class="lb-row me">
            <div class="rk">4</div>''')

# ── 순위 메모 ─────────────────────────────────────
old_note = html[html.index('<p class="note">21:00 순위 확인'):]
old_note = old_note[:old_note.index('</p>') + 4]
new_note = ('<p class="note">00:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 4위 2,409 XP</b> · '
            '1위 Keith G10(4,910)와 <b>-2,501점</b> 차예요. 2위 LACRO-POLE 2,867 · 3위 Холерик Меланхольный 2,464 · '
            '5위 thuhoa 1,921 · 6위 Надя 1,439 · 7위 Levy Rosman 1,318 · 8위 Batuhan 1,240 · 9위 Iyo sky 1,210 · '
            '10위 gerardo 1,120 · 11위 Annabel Twinkleberry 870 · 12위 Harshal 833이에요. '
            '21:00의 2,199 XP에서 <b>+210점</b>이 쌓였지만 Холерик이 +301점을 더 쌓아 <b>4위로 한 자리 내려왔어요</b>. '
            '3위 Холерик과는 <b>-55점</b>, 5위 thuhoa와는 <b>+488점</b> 차예요</p>')
html = html.replace(old_note, new_note, 1)

rep('<div class="tm" style="font-size:12px">3위 · 1위 -2,711 추격</div>',
    '<div class="tm" style="font-size:12px">4위 · 1위 -2,501 추격</div>')

# ── 보석 ─────────────────────────────────────────
rep('<span class="chip g"><i></i>보석 18,137</span>',
    '<span class="chip g"><i></i>보석 18,147</span>')

# ── 오늘의 루틴 메모 ──────────────────────────────
old_rt = html[html.index('<p class="note">12-08은 직접 학습 없이'):]
old_rt = old_rt[:old_rt.index('</p>') + 4]
new_rt = ('<p class="note">12-09는 직접 학습 없이 <b>순위·스트릭만 확인</b>하는 날이에요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
          '21:00 <b>2,199 XP</b> → 00:00 <b>2,409 XP</b>로 <b>+210 XP</b>가 쌓였고, 밤사이 Холерик(2,464)이 앞서 <b>4위</b>가 됐어요. '
          '3위 Холерик과는 <b>-55점</b> 차라 다음 회차에 다시 올라설 수 있어요. '
          '하트 <b>5/5</b> · 보석 <b>18,147</b>개 · 스트릭 <b>814일</b>이에요.</p>')
html = html.replace(old_rt, new_rt, 1)

# ── 듀오링고 푸터 ─────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,137개 · 12-08 21:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,147개 · 12-09 00:00 기준</p>')

# ── 대화·말풍선 스크립트 ───────────────────────────
rep("'리그 3위 2,199 XP · 1위와 -2,711 차!'",
    "'리그 4위 2,409 XP · 1위와 -2,501 차!'")
rep("['owl', '814일 연속 스트릭! 새 주간 리그는 2,199 XP로 3위, 1위와 -2,711점 차예요 🦉', 42]",
    "['owl', '814일 연속 스트릭! 새 주간 리그는 2,409 XP로 4위, 1위와 -2,501점 차예요 🦉', 42]")
rep("'1위와 -2,711점 차예요. 18시 3위에서 21시에도 3위를 지켰어요 🦉'",
    "'1위와 -2,501점 차예요. 21시 3위에서 00시엔 4위로 한 자리 내려왔어요 🦉'")
rep("var STATUS_VER = '20261208_2100';",
    "var STATUS_VER = '20261209_0000';")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK")
