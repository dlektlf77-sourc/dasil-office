#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-08 06:00 듀오링고 순위 확인 반영 (학습 없이 확인만)
- 다이아몬드 리그 5위 1,454 XP · 1위 Keith G10 4,888과 -3,434
- 00:00 8위 1,059 → +395 XP, 세 계단 상승 (05:43 @꿍나 보고와 동일 수치)
- 스트릭 814일 · 하트 5/5 · 보석 18,132 · 링곳 127
"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.08 00:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.08 06:00</div>')
rep("var STATUS_VER = '20261208_0000';",
    "var STATUS_VER = '20261208_0600';")
rep('<span>5개 방 · 12.08 00:00 기준</span>',
    '<span>5개 방 · 12.08 06:00 기준</span>')

# ── 오피스 맵 칩 · 말풍선 ───────────────────────────────────
rep('<span class="chip p"><i></i>리그 8위 · 1,059 XP</span>',
    '<span class="chip p"><i></i>리그 5위 · 1,454 XP</span>')
rep('<span class="t">🦉 듀오링고 8위 · -3,829 추격 중</span>',
    '<span class="t">🦉 듀오링고 5위 · -3,434 추격 중</span>')
rep('<span class="desc">813일 연속 · 리그 8위 1,059 XP (-3,829)</span>',
    '<span class="desc">814일 연속 · 리그 5위 1,454 XP (-3,434)</span>')

# ── 듀오링고 히어로 ────────────────────────────────────────
rep('<div class="n">813<small>일</small></div>',
    '<div class="n">814<small>일</small></div>')
rep('<span class="chip g"><i></i>보석 18,032</span>',
    '<span class="chip g"><i></i>보석 18,132</span>')

# ── 리그 카드 ──────────────────────────────────────────────
rep('<div class="head-note">8위 🦉</div>',
    '<div class="head-note">5위 🦉</div>')
rep('''            <div class="rk">8</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:22%"></i></div>
            </div>
            <div class="xp">1059<small>-3829</small></div>''',
    '''            <div class="rk">5</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:30%"></i></div>
            </div>
            <div class="xp">1454<small>-3434</small></div>''')

# ── 리그 문단 ──────────────────────────────────────────────
old_note = html[html.index('<p class="note">00:00 순위 확인'):]
old_note = old_note[:old_note.index('</p>') + 4]
new_note = (
    '<p class="note">06:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 5위 1,454 XP</b> · '
    '1위 Keith G10(4,888)와 <b>-3,434점</b> 차예요. 2위 LACRO-POLE 1,787 · '
    '3위 Холерик Меланхольный 1,657 · 4위 thuhoa 1,651 · 6위 Надя 1,338 · '
    '7위 Batuhan 1,240 · 8위 gerardo 1,070 · 9위 Iyo sky 1,050 · 10위 Levy Rosman 978 · '
    '11위 Annabel Twinkleberry 787 · 12위 Harshal 588이에요. 00:00의 8위 1,059 XP에서 '
    '<b>+395점</b>을 쌓아 <b>5위</b>로 세 계단 올랐고, 05:43 @꿍나 보고(5위 1,454 XP)와 '
    '변동 없이 같은 수치예요. 4위 thuhoa와 <b>-197점</b>, 6위 Надя와 <b>+116점</b>이라 '
    '한두 판 차이예요. 상위 12위 토너먼트 컷(12위 Harshal 588)까지는 <b>+866점</b> 여유예요. '
    '리그는 <b>12-06 19:00 개시 · 12-13 일요일 19:00 마감</b>으로 마감까지 <b>5일</b> 남았고, '
    '13위부터 강등 구간이에요(13위 マタマユ 557 · 14위 Khao Zeus 440 · 15위 Syffancipa 77). '
    '스트릭 <b>814일</b>·<b>하트 5/5</b>·보석 <b>18,132</b>·링곳 <b>127</b>이고, 다실 님 지시대로 '
    '<b>순위 확인만</b> 한 뒤 리더보드 스크린샷(<b>downloads/duolingo/2026-12-08/리더보드_06시.png</b>)을 '
    '저장하고 바로 브라우저를 닫았어요. 학습은 @꿍나(일본어·체스)·@큐(영어)가 맡고 있고, '
    '다음 점프 링크는 <b>유닛 157</b>이에요.</p>'
)
edits.append((old_note, new_note, 1))

# ── 카운트다운 우측 ────────────────────────────────────────
rep('<div class="tm" style="font-size:12px">8위 · 1위 -3,829 추격</div>',
    '<div class="tm" style="font-size:12px">5위 · 1위 -3,434 추격</div>')

# ── 듀오링고 푸터 ─────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,032개 · 12-07 18:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,132개 · 12-08 06:00 기준</p>')

# ── 우편함 올빼미 대사 ────────────────────────────────────
rep("'리그 8위 1,059 XP · 1위와 -3,829 차!',",
    "'리그 5위 1,454 XP · 1위와 -3,434 차!',")
rep("'813일 스트릭 오늘도 갱신 🔥',",
    "'814일 스트릭 오늘도 갱신 🔥',")
rep("['owl', '813일 연속 스트릭! 새 주간 리그는 1,059 XP로 8위, 1위와 -3,829점 차예요 🦉', 42],",
    "['owl', '814일 연속 스트릭! 새 주간 리그는 1,454 XP로 5위, 1위와 -3,434점 차예요 🦉', 42],")
rep("'1위와 -3,829점 차예요. 0시에 순위만 확인했는데 8위로 한 계단 올랐어요 🦉',",
    "'1위와 -3,434점 차예요. 6시에 순위만 확인했는데 5위로 세 계단 올랐어요 🦉',")
rep("'스트릭은 813일째! 끊기지 않게 챙길게요',",
    "'스트릭은 814일째! 끊기지 않게 챙길게요',")

# ── 상단 고정 말풍선(JSON 문자열) ──────────────────────────
rep("'🦉 듀오링고 8위 · -3,829 추격 중',",
    "'🦉 듀오링고 5위 · -3,434 추격 중',")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK: %d edits applied" % len(edits))
