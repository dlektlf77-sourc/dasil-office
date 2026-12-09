#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 12:00 듀오링고 순위 확인 반영
- 다이아몬드 리그 3위 2,760 XP (1위 Keith G10 4,931과 -2,171)
- 2위 LACRO-POLE 2,867 (-107) · 4위 Холерик Меланхольный 2,589 (+171) · 5위 thuhoa 2,099
- 학습 없이 확인만 · 하트 4/5 → 3/5 · 보석 18,160 · 스트릭 815일
"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 기준 시각 ──────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.09 09:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.09 12:00</div>')
rep('<span>5개 방 · 12.09 09:00 기준</span>',
    '<span>5개 방 · 12.09 12:00 기준</span>')
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 09:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 12:00 기준</p>', 3)

# ── 지도·방 목록·말풍선 ────────────────────────────
rep('<span class="chip p"><i></i>리그 3위 · 2,742 XP</span>',
    '<span class="chip p"><i></i>리그 3위 · 2,760 XP</span>')
rep('<span class="desc">815일 연속 · 리그 3위 2,742 XP (-2,168)</span>',
    '<span class="desc">815일 연속 · 리그 3위 2,760 XP (-2,171)</span>')
rep('🦉 듀오링고 3위 · -2,168 추격 중',
    '🦉 듀오링고 3위 · -2,171 추격 중', 2)

# ── 리더보드 표 ───────────────────────────────────
rep('<div class="xp">4910<small>XP</small></div>',
    '<div class="xp">4931<small>XP</small></div>')
rep('<div class="xp">2867<small>-2043</small></div>',
    '<div class="xp">2867<small>-2064</small></div>')
rep('<div class="xp">2742<small>-2168</small></div>',
    '<div class="xp">2760<small>-2171</small></div>')

# ── 순위 메모 ─────────────────────────────────────
old_note = html[html.index('<p class="note">09:00 순위 확인'):]
old_note = old_note[:old_note.index('</p>') + 4]
new_note = ('<p class="note">12:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 3위 2,760 XP</b> · '
            '1위 Keith G10(4,931)와 <b>-2,171점</b> 차예요. 2위 LACRO-POLE 2,867 · '
            '4위 Холерик Меланхольный 2,589 · 5위 thuhoa 2,099 · 6위 Надя 1,537 · 7위 Levy Rosman 1,398 · '
            '8위 gerardo 1,300 · 9위 Batuhan 1,248 · 10위 Iyo sky 1,210 · 11위 マタマユ 1,180 · '
            '12위 Harshal 955이에요. 09:00의 2,742 XP에서 <b>+18점</b>이 쌓여 3위를 지켰어요 — '
            '1위도 4,910→4,931로 +21이라 1위와 <b>-2,171점</b>, 2위와 <b>-107점</b>, 4위와 <b>+171점</b> 차예요. '
            '하트는 4/5에서 <b>3/5</b>로 한 칸 줄었어요.</p>')
html = html.replace(old_note, new_note, 1)

rep('<div class="tm" style="font-size:12px">3위 · 1위 -2,168 추격</div>',
    '<div class="tm" style="font-size:12px">3위 · 1위 -2,171 추격</div>')

# ── 오늘의 루틴 메모 ──────────────────────────────
old_rt = html[html.index('<p class="note">12-09는 직접 학습 없이'):]
old_rt = old_rt[:old_rt.index('</p>') + 4]
new_rt = ('<p class="note">12-09는 직접 학습 없이 <b>순위·스트릭만 확인</b>하는 날이에요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
          '09:00 <b>2,742 XP</b> → 12:00 <b>2,760 XP</b>로 <b>+18 XP</b>가 쌓여 3위를 지켰어요. '
          '2위 LACRO-POLE(2,867)과는 <b>-107점</b>, 4위 Холерик(2,589)과는 <b>+171점</b> 차예요. '
          '하트는 4/5 → <b>3/5</b>로 한 칸 줄었고, 보석 <b>18,160</b>개 · 스트릭 <b>815일</b>은 그대로예요.</p>')
html = html.replace(old_rt, new_rt, 1)

# ── 하트 칩·듀오링고 푸터 ─────────────────────────
rep('<span class="chip p"><i></i>하트 4/5</span>',
    '<span class="chip p"><i></i>하트 3/5</span>')
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 18,160개 · 12-09 09:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 18,160개 · 12-09 12:00 기준</p>')

# ── 대화·말풍선 스크립트 ───────────────────────────
rep("'리그 3위 2,742 XP · 1위와 -2,168 차!'",
    "'리그 3위 2,760 XP · 1위와 -2,171 차!'")
rep("'815일 연속 스트릭! 새 주간 리그는 2,742 XP로 3위, 1위와 -2,168점 차예요 🦉'",
    "'815일 연속 스트릭! 새 주간 리그는 2,760 XP로 3위, 1위와 -2,171점 차예요 🦉'")
rep("'1위와 -2,168점 차예요. 3위 자리를 지키고 있고 2위까지 -125점이에요 🦉'",
    "'1위와 -2,171점 차예요. 3위를 지키고 있고 2위까지 -107점이에요 🦉'")
rep("var STATUS_VER = '20261209_0900';",
    "var STATUS_VER = '20261209_1200';")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK")
