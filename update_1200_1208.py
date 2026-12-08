#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-08 12:00 듀오링고 순위 확인 반영
- 다이아몬드 리그 5위 1,649 XP (1위 Keith G10 4,910과 -3,261)
- 2위 thuhoa 1,836 · 3위 LACRO-POLE 1,787 · 4위 1,685(과 -36)
- 학습 없이 확인만 · 하트 5/5 · 보석 18,132 · 스트릭 814일
"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 기준 시각 ──────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.08 09:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.08 12:00</div>')
rep('<span>5개 방 · 12.08 09:00 기준</span>',
    '<span>5개 방 · 12.08 12:00 기준</span>')
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.08 09:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.08 12:00 기준</p>', 3)

# ── 지도·방 목록·말풍선 ────────────────────────────
rep('<span class="chip p"><i></i>리그 5위 · 1,454 XP</span>',
    '<span class="chip p"><i></i>리그 5위 · 1,649 XP</span>')
rep('<span class="desc">814일 연속 · 리그 5위 1,454 XP (-3,434)</span>',
    '<span class="desc">814일 연속 · 리그 5위 1,649 XP (-3,261)</span>')
rep('🦉 듀오링고 5위 · -3,434 추격 중',
    '🦉 듀오링고 5위 · -3,261 추격 중', 2)

# ── 리더보드 표 ───────────────────────────────────
rep('<div class="nm">LACRO-POLE</div>',
    '<div class="nm">thuhoa</div>')
rep('<div class="xp">1787<small>-3101</small></div>',
    '<div class="xp">1836<small>-3074</small></div>')
rep('<div class="xp">4888<small>XP</small></div>',
    '<div class="xp">4910<small>XP</small></div>')
rep('<div class="bar"><i style="width:30%"></i></div>',
    '<div class="bar"><i style="width:34%"></i></div>')
rep('<div class="xp">1454<small>-3434</small></div>',
    '<div class="xp">1649<small>-3261</small></div>')

# ── 순위 메모 ─────────────────────────────────────
old_note = html[html.index('<p class="note">06:00 순위 확인'):]
old_note = old_note[:old_note.index('</p>') + 4]
new_note = ('<p class="note">12:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 5위 1,649 XP</b> · '
            '1위 Keith G10(4,910)와 <b>-3,261점</b> 차예요. 2위 thuhoa 1,836 · 3위 LACRO-POLE 1,787 · '
            '4위 Холерик Меланхольный 1,685 · 6위 Надя 1,338 · 7위 Batuhan 1,240 · 8위 Levy Rosman 1,088 · '
            '9위 gerardo 1,070 · 10위 Iyo sky 1,050 · 11위 Annabel Twinkleberry 787 · 12위 Harshal 698이에요. '
            '06:00의 1,454 XP에서 <b>+195점</b>이 쌓여 5위를 지켰고, 4위와는 <b>-36점</b> 차까지 붙었어요</p>')
html = html.replace(old_note, new_note, 1)

rep('<div class="tm" style="font-size:12px">5위 · 1위 -3,434 추격</div>',
    '<div class="tm" style="font-size:12px">5위 · 1위 -3,261 추격</div>')

# ── 오늘의 루틴 메모 ──────────────────────────────
old_rt = html[html.index('<p class="note">12:00~12:20 <b>월요일 세 번째 회차</b>'):]
old_rt = old_rt[:old_rt.index('</p>') + 4]
new_rt = ('<p class="note">12-08은 직접 학습 없이 <b>순위·스트릭만 확인</b>하는 날이에요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
          '06:00 1,454 XP → 12:00 <b>1,649 XP</b>로 <b>+195 XP</b>가 쌓여 5위를 지켰고, 4위와는 <b>-36점</b> 차예요. '
          '하트 <b>5/5</b> · 보석 <b>18,132</b>개 · 스트릭 <b>814일</b> 그대로예요.</p>')
html = html.replace(old_rt, new_rt, 1)

# ── 듀오링고 푸터 ─────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,132개 · 12-08 06:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,132개 · 12-08 12:00 기준</p>')

# ── 셋톡 요약 ─────────────────────────────────────
rep('듀오링고 5위 1,454 XP</li>', '듀오링고 5위 1,649 XP</li>')

# ── 대화·말풍선 스크립트 ───────────────────────────
rep("'리그 5위 1,454 XP · 1위와 -3,434 차!'",
    "'리그 5위 1,649 XP · 1위와 -3,261 차!'")
rep("'814일 연속 스트릭! 새 주간 리그는 1,454 XP로 5위, 1위와 -3,434점 차예요 🦉'",
    "'814일 연속 스트릭! 새 주간 리그는 1,649 XP로 5위, 1위와 -3,261점 차예요 🦉'")
rep("'1위와 -3,434점 차예요. 6시에 순위만 확인했는데 5위로 세 계단 올랐어요 🦉'",
    "'1위와 -3,261점 차예요. 12시 확인에서 4위와 36점 차까지 붙었어요 🦉'")
rep("var STATUS_VER = '20261208_0900';",
    "var STATUS_VER = '20261208_1200';")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK")
