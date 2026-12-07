#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 15:00 듀오링고 순위 점검 반영 (7위 689 XP, 1위와 -4,199) + 올빼미 대사 쉼표 누락 수정"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.07 12:20</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.07 15:00</div>')
rep("var STATUS_VER = '20261207_1220';",
    "var STATUS_VER = '20261207_1500';")

# ── 오피스 맵 칩 · 말풍선 · 방 설명 ──────────────────────────
rep('<span class="chip p"><i></i>리그 4위 · 639 XP</span>',
    '<span class="chip p"><i></i>리그 7위 · 689 XP</span>')

rep('<span class="t">🦉 듀오링고 4위 · -4,249 추격 중</span>',
    '<span class="t">🦉 듀오링고 7위 · -4,199 추격 중</span>')

rep('<span class="desc">813일 연속 · 리그 4위 639 XP (-4,249)</span>',
    '<span class="desc">813일 연속 · 리그 7위 689 XP (-4,199)</span>')

# ── 리그 카드 ────────────────────────────────────────────────
rep('<div class="head-note">4위 🦉</div>',
    '<div class="head-note">7위 🦉</div>')

rep('''              <div class="nm">Batuhan</div>
              <div class="bar"><i style="width:24%"></i></div>
            </div>
            <div class="xp">1170<small>-3718</small></div>''',
    '''              <div class="nm">LACRO-POLE</div>
              <div class="bar"><i style="width:25%"></i></div>
            </div>
            <div class="xp">1215<small>-3673</small></div>''')

rep('''            <div class="rk">4</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:13%"></i></div>
            </div>
            <div class="xp">639<small>-4249</small></div>''',
    '''            <div class="rk">7</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:14%"></i></div>
            </div>
            <div class="xp">689<small>-4199</small></div>''')

_old_note_start = '<p class="note">12:00~12:20 회차(12:20 기준)'
_i1 = html.find(_old_note_start)
_i2 = html.find('</p>', _i1)
if _i1 < 0 or _i2 < 0:
    raise SystemExit("[MISS] 리그 note 문단을 찾지 못했습니다")
_new_note = ('<p class="note">15:00 순위 점검(15:00 기준 · 학습 없이 확인만) <b>다이아몬드 리그 7위 689 XP</b> · '
             '1위 Keith G10(4,888)와 <b>-4,199점</b> 차(2위 LACRO-POLE 1,215 · 3위 Batuhan 1,170 · 4위 Iyo sky 1,000 · '
             '5위 Холерик Меланхольный 947 · 6위 gerardo 750)예요. 12:20의 639 XP·4위에서 <b>+50 XP</b>가 더 쌓였지만 '
             '다른 참가자들이 크게 올라 <b>7위</b>가 됐어요 — 6위 gerardo와 <b>-61점</b>, 3위 Batuhan과 -481점 차예요. '
             '리그는 <b>12-06 19:00 개시 · 12-13 일요일 19:00 마감</b>으로 6일 남았고, 13위부터 강등 구간이에요'
             '(13위 マタマユ 274 · 14위 Khao Zeus 260 · 15위 Syffancipa 50). 8위 Надя 628 · 9위 Annabel Twinkleberry 588 · '
             '10위 thuhoa 456 · 11위 Levy Rosman 418 · 12위 Harshal 338이에요. 스트릭 <b>813일</b>·<b>하트 4/5</b>·'
             '보석 <b>18,382</b>는 그대로이고, 다실 님 지시대로 <b>순위 확인만</b> 한 뒤 리더보드 스크린샷'
             '(downloads/duolingo/2026-12-07/리더보드_15시.png)을 저장하고 바로 브라우저를 닫았어요. '
             '마지막 학습은 12:00 회차(일본어 점프 4개 · +200 XP)이고, 다음 점프 링크는 <b>유닛 152·153</b>이에요.</p>')
html = html[:_i1] + _new_note + html[_i2 + 4:]

rep('<div class="tm" style="font-size:12px">4위 · 1위 -4,249 추격</div>',
    '<div class="tm" style="font-size:12px">7위 · 1위 -4,199 추격</div>')

# ── 안내 문구 ────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 18,382개 · 12-07 12:20 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 18,382개 · 12-07 15:00 기준</p>')

# ── 셋톡 요약 @꿍이 줄 ──────────────────────────────────────
rep('<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 639 XP</b> 4위(1위 Keith G10 4,888, -4,249) · 일본어 점프 4개 통과(유닛 148~151, +200 XP) · 하트 4/5 · 12:00 회차 반영</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 689 XP</b> 7위(1위 Keith G10 4,888, -4,199 · 6위 gerardo 750, -61) · 15:00 순위 확인만(학습 없음) · 하트 4/5 · 12:00 회차가 마지막 학습</li>')

# ── 올빼미 대사 ────────────────────────────────────────────
rep("""        '리그 4위 639 XP · 1위와 -4,249 차!'
        '813일 스트릭 오늘도 갱신 🔥',""",
    """        '리그 7위 689 XP · 1위와 -4,199 차!',
        '813일 스트릭 오늘도 갱신 🔥',""")
rep("'🦉 듀오링고 4위 · -4,249 추격 중',",
    "'🦉 듀오링고 7위 · -4,199 추격 중',")
rep("['owl', '813일 연속 스트릭! 새 주간 리그는 639 XP로 4위, 1위와 -4,249점 차예요 🦉', 42],",
    "['owl', '813일 연속 스트릭! 새 주간 리그는 689 XP로 7위, 1위와 -4,199점 차예요 🦉', 42],")
rep("'1위와 -4,249점 차예요. 방금 12시 회차로 유닛 148~151 점프 테스트 4개를 통과해 +200 XP 쌓았어요 🦉',",
    "'1위와 -4,199점 차예요. 15시에 순위만 확인했어요 — 12시 회차 점프 4개로 +200 XP 쌓은 게 마지막 학습이에요 🦉',")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:70]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK: %d edits applied" % len(edits))
