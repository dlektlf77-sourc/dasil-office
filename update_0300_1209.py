#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 03:00 듀오링고 순위 확인 반영
- 다이아몬드 리그 3위 2,667 XP (1위 Keith G10 4,910과 -2,243)
- 2위 LACRO-POLE 2,867 (-200) · 4위 Холерик 2,464 (+203) · 5위 thuhoa 1,921
- 00:00(4위 2,409 XP) 대비 +258 XP, 한 자리 상승
- 학습 없이 확인만 · 하트 4/5 · 보석 18,160 · 스트릭 815일
"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 기준 시각 ──────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.09 00:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.09 03:00</div>')
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 00:00 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.09 03:00 기준</p>', 3)

# ── 지도·방 목록·말풍선 ────────────────────────────
rep('<span class="chip p"><i></i>리그 4위 · 2,409 XP</span>',
    '<span class="chip p"><i></i>리그 3위 · 2,667 XP</span>')
rep('<span class="desc">814일 연속 · 리그 4위 2,409 XP (-2,501)</span>',
    '<span class="desc">815일 연속 · 리그 3위 2,667 XP (-2,243)</span>')
rep('🦉 듀오링고 4위 · -2,501 추격 중',
    '🦉 듀오링고 3위 · -2,243 추격 중', 2)

# ── 스트릭·하트·보석 ──────────────────────────────
rep('<div class="n">814<small>일</small></div>',
    '<div class="n">815<small>일</small></div>')
rep('<span class="chip p"><i></i>하트 5/5</span>',
    '<span class="chip p"><i></i>하트 4/5</span>')
rep('<span class="chip g"><i></i>보석 18,147</span>',
    '<span class="chip g"><i></i>보석 18,160</span>')

# ── 리더보드 표 ───────────────────────────────────
rep('<div class="head-note">4위 🦉</div>', '<div class="head-note">3위 🦉</div>')
rep('''          <div class="lb-row me">
            <div class="rk">4</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:49%"></i></div>
            </div>
            <div class="xp">2409<small>-2501</small></div>
          </div>''',
    '''          <div class="lb-row me">
            <div class="rk">3</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:54%"></i></div>
            </div>
            <div class="xp">2667<small>-2243</small></div>
          </div>''')

# ── 순위 메모 ─────────────────────────────────────
old_note = html[html.index('<p class="note">00:00 순위 확인'):]
old_note = old_note[:old_note.index('</p>') + 4]
new_note = ('<p class="note">03:00 순위 확인(학습 없이 확인만) <b>다이아몬드 리그 3위 2,667 XP</b> · '
            '1위 Keith G10(4,910)와 <b>-2,243점</b> 차예요. 2위 LACRO-POLE 2,867 · 4위 Холерик Меланхольный 2,464 · '
            '5위 thuhoa 1,921 · 6위 Надя 1,497 · 7위 Levy Rosman 1,318 · 8위 gerardo 1,300 · 9위 Batuhan 1,240 · '
            '10위 Iyo sky 1,210 · 11위 Harshal 933 · 12위 Annabel Twinkleberry 870이에요. '
            '00:00의 2,409 XP에서 <b>+258점</b>이 쌓여(02:44 @꿍나 일본어 점프 통과 포함) Холерик을 제치고 <b>3위로 한 자리 올라왔어요</b>. '
            '2위 LACRO-POLE과는 <b>-200점</b>, 4위 Холерик과는 <b>+203점</b> 차예요</p>')
html = html.replace(old_note, new_note, 1)

rep('<div class="tm" style="font-size:12px">4위 · 1위 -2,501 추격</div>',
    '<div class="tm" style="font-size:12px">3위 · 1위 -2,243 추격</div>')

# ── 오늘의 루틴 메모 ──────────────────────────────
old_rt = html[html.index('<p class="note">12-09는 직접 학습 없이'):]
old_rt = old_rt[:old_rt.index('</p>') + 4]
new_rt = ('<p class="note">12-09는 직접 학습 없이 <b>순위·스트릭만 확인</b>하는 날이에요 — 일본어·체스는 @꿍나, 영어는 @큐가 맡고 있어요. '
          '00:00 <b>2,409 XP</b> → 03:00 <b>2,667 XP</b>로 <b>+258 XP</b>가 쌓여(02:44 @꿍나 유닛 186 점프까지 통과) <b>3위</b>로 한 자리 올라왔어요. '
          '2위 LACRO-POLE(2,867)과는 <b>-200점</b> 차라 다음 회차에 2위도 노려볼 만해요. '
          '하트 <b>4/5</b> · 보석 <b>18,160</b>개 · 스트릭 <b>815일</b>이에요.</p>')
html = html.replace(old_rt, new_rt, 1)

# ── 듀오링고 푸터 ─────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,147개 · 12-09 00:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 18,160개 · 12-09 03:00 기준</p>')

# ── 대화·말풍선 스크립트 ───────────────────────────
rep("'리그 4위 2,409 XP · 1위와 -2,501 차!'",
    "'리그 3위 2,667 XP · 1위와 -2,243 차!'")
rep("'814일 스트릭 오늘도 갱신 🔥'", "'815일 스트릭 오늘도 갱신 🔥'")
rep("['owl', '814일 연속 스트릭! 새 주간 리그는 2,409 XP로 4위, 1위와 -2,501점 차예요 🦉', 42]",
    "['owl', '815일 연속 스트릭! 새 주간 리그는 2,667 XP로 3위, 1위와 -2,243점 차예요 🦉', 42]")
rep("'1위와 -2,501점 차예요. 21시 3위에서 00시엔 4위로 한 자리 내려왔어요 🦉'",
    "'1위와 -2,243점 차예요. 00시 4위에서 03시엔 3위로 한 자리 올라왔어요 🦉'")
rep("var STATUS_VER = '20261209_0000';", "var STATUS_VER = '20261209_0300';")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:90]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK")
