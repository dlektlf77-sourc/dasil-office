#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 18:00 듀오링고 순위 점검 반영 (9위 773 XP, 1위와 -4,115 · 하트 5/5 · 보석 18,032)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.07 15:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.07 18:00</div>')
rep("var STATUS_VER = '20261207_1500';",
    "var STATUS_VER = '20261207_1800';")

# ── 오피스 맵 칩 · 말풍선 · 방 설명 ──────────────────────────
rep('<span class="chip p"><i></i>리그 7위 · 689 XP</span>',
    '<span class="chip p"><i></i>리그 9위 · 773 XP</span>')

rep('<span class="t">🦉 듀오링고 7위 · -4,199 추격 중</span>',
    '<span class="t">🦉 듀오링고 9위 · -4,115 추격 중</span>')

rep('<span class="desc">813일 연속 · 리그 7위 689 XP (-4,199)</span>',
    '<span class="desc">813일 연속 · 리그 9위 773 XP (-4,115)</span>')

# ── 듀오링고 방 히어로 칩 ────────────────────────────────────
rep('<span class="chip p"><i></i>하트 4/5</span>',
    '<span class="chip p"><i></i>하트 5/5</span>')
rep('<span class="chip g"><i></i>보석 18,382</span>',
    '<span class="chip g"><i></i>보석 18,032</span>')

# ── 리그 카드 ────────────────────────────────────────────────
rep('<div class="head-note">7위 🦉</div>',
    '<div class="head-note">9위 🦉</div>')

rep('''              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:25%"></i></div>
            </div>
            <div class="xp">1215<small>-3673</small></div>''',
    '''              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:26%"></i></div>
            </div>
            <div class="xp">1260<small>-3628</small></div>''')

rep('''            <div class="rk">7</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:14%"></i></div>
            </div>
            <div class="xp">689<small>-4199</small></div>''',
    '''            <div class="rk">9</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:16%"></i></div>
            </div>
            <div class="xp">773<small>-4115</small></div>''')

_old_note_start = '<p class="note">15:00 순위 점검'
_i1 = html.find(_old_note_start)
_i2 = html.find('</p>', _i1)
if _i1 < 0 or _i2 < 0:
    raise SystemExit("[MISS] 리그 note 문단을 찾지 못했습니다")
_new_note = ('<p class="note">18:00 순위 점검(18:00 기준 · 학습 없이 확인만) <b>다이아몬드 리그 9위 773 XP</b> · '
             '1위 Keith G10(4,888)와 <b>-4,115점</b> 차(2위 LACRO-POLE 1,260 · 3위 Batuhan 1,170 · 4위 Надя 1,119 · '
             '5위 Холерик Меланхольный 1,112 · 6위 Iyo sky 1,000 · 7위 Levy Rosman 818 · 8위 Annabel Twinkleberry 787 · '
             '10위 gerardo 750)예요. 17:17의 8위 773 XP에서 <b>XP는 그대로</b>인데 Levy Rosman(418→818)과 '
             'Annabel Twinkleberry(588→787)가 올라오며 <b>9위</b>로 한 계단 내려갔어요 — 8위와 <b>-14점</b>, '
             '상위 12위 토너먼트 컷(12위 thuhoa 456)까지는 <b>+317점</b> 여유예요. 리그는 <b>12-06 19:00 개시 · '
             '12-13 일요일 19:00 마감</b>으로 6일 남았고, 13위부터 강등 구간이에요'
             '(13위 Khao Zeus 300 · 14위 マタマユ 274 · 15위 Syffancipa 77). 11위 Harshal 538 · 12위 thuhoa 456이에요. '
             '스트릭 <b>813일</b>·<b>하트 5/5</b>·보석 <b>18,032</b>이고, 다실 님 지시대로 <b>순위 확인만</b> 한 뒤 '
             '리더보드 스크린샷(downloads/duolingo/2026-12-07/리더보드_18시.png)을 저장하고 바로 브라우저를 닫았어요. '
             '마지막 학습은 12:00 회차(일본어 점프 4개 · +200 XP)이고, 다음 점프 링크는 <b>유닛 152·153</b>이에요.</p>')
html = html[:_i1] + _new_note + html[_i2 + 4:]

rep('<div class="tm" style="font-size:12px">7위 · 1위 -4,199 추격</div>',
    '<div class="tm" style="font-size:12px">9위 · 1위 -4,115 추격</div>')

# ── 안내 문구 ────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 18,382개 · 12-07 15:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,032개 · 12-07 18:00 기준</p>')

# ── 셋톡 요약 @꿍이 줄 ──────────────────────────────────────
rep('<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 689 XP</b> 7위(1위 Keith G10 4,888, -4,199 · 6위 gerardo 750, -61) · 15:00 순위 확인만(학습 없음) · 하트 4/5 · 12:00 회차가 마지막 학습</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 773 XP</b> 9위(1위 Keith G10 4,888, -4,115 · 8위 Annabel Twinkleberry 787, -14) · 18:00 순위 확인만(학습 없음) · 하트 5/5 · 12:00 회차가 마지막 학습</li>')

# ── 올빼미 대사 ────────────────────────────────────────────
rep("""        '리그 7위 689 XP · 1위와 -4,199 차!',
        '813일 스트릭 오늘도 갱신 🔥',""",
    """        '리그 9위 773 XP · 1위와 -4,115 차!',
        '813일 스트릭 오늘도 갱신 🔥',""")
rep("'🦉 듀오링고 7위 · -4,199 추격 중',",
    "'🦉 듀오링고 9위 · -4,115 추격 중',")
rep("['owl', '813일 연속 스트릭! 새 주간 리그는 689 XP로 7위, 1위와 -4,199점 차예요 🦉', 42],",
    "['owl', '813일 연속 스트릭! 새 주간 리그는 773 XP로 9위, 1위와 -4,115점 차예요 🦉', 42],")
rep("'1위와 -4,199점 차예요. 15시에 순위만 확인했어요 — 12시 회차 점프 4개로 +200 XP 쌓은 게 마지막 학습이에요 🦉',",
    "'1위와 -4,115점 차예요. 18시에 순위만 확인했어요 — 12시 회차 점프 4개로 +200 XP 쌓은 게 마지막 학습이에요 🦉',")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:70]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK: %d edits applied" % len(edits))
