#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 11:30 회차(보상 상자 + 유닛 128 Practice + 하트 연습) 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 11:18</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 11:43</div>')
rep("var STATUS_VER = '20261205_1118';",
    "var STATUS_VER = '20261205_1143';")

# ── 홈 방 목록 · 히어로 칩 ─────────────────────────────────────
rep('<span class="desc">811일 연속 · 리그 1위 6,138 XP (+370)</span>',
    '<span class="desc">811일 연속 · 리그 1위 6,157 XP (+389)</span>')
rep('<span class="chip p"><i></i>리그 1위 · 6,138 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 6,157 XP</span>')

# ── 보석 ────────────────────────────────────────────────────
rep('<span class="chip g"><i></i>보석 18,194</span>',
    '<span class="chip g"><i></i>보석 18,199</span>')

# ── 리더보드 ────────────────────────────────────────────────
rep('<div class="xp">6,138<small>XP</small></div>',
    '<div class="xp">6,157<small>XP</small></div>')
rep('<div class="xp">5,768<small>-370</small></div>',
    '<div class="xp">5,768<small>-389</small></div>')
rep('<div class="xp">5,098<small>-1,040</small></div>',
    '<div class="xp">5,098<small>-1,059</small></div>')

rep('<p class="note">11:00 회차 후(11:18 리더보드) 기준 1위 <b>6,138 XP</b> · 2위 jaclin vats(5,768)와 <b>+370점</b> 차(3위 onur -1,040, 4위 Pon5 3,870)예요. 이번 회차는 <b>하트 연습 16문항을 오답 없이 완주해 하트를 2/5 → 3/5로 회복</b>한 뒤, 유닛 128 <b>Lesson 1 of 1을 15연속 정답</b>으로 통과해 합계 <b>+20 XP</b>를 더했어요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">11:30 회차 후(11:43 리더보드) 기준 1위 <b>6,157 XP</b> · 2위 jaclin vats(5,768)와 <b>+389점</b> 차(3위 onur -1,059, 4위 Pon5 3,870)예요. 이번 회차는 <b>유닛 128 보상 상자를 열어 보석 +5</b>를 받고, <b>Practice(맞춤형 연습)를 완주</b>해 <b>+14 XP</b>, 이어 <b>하트 연습을 오답 없이 완주</b>해 <b>+5 XP</b>와 <b>하트 2/5 → 3/5</b> 회복까지 챙겨 합계 <b>+19 XP</b>를 더했어요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 128 Lesson 1 완료 → 유닛 복습</div>',
    '<div class="nm">섹션 8 · 유닛 128 Practice 완료 → 유닛 복습</div>')

rep('<p class="note">11:00 회차에서 <b>하트 연습 16문항을 오답 없이 완주</b>해 하트를 <b>3/5로 회복</b>하고, 유닛 128 「계절별 자연재해 위험 안내하기」의 <b>Lesson 1 of 1을 15연속 정답</b>으로 통과했어요(합계 +20 XP). 다음 노드는 같은 유닛의 <b>스토리</b>와 <b>Practice·유닛 복습</b>, 이어 유닛 129 「아름다운 자연 명소 묘사하기」예요. 지금 하트는 <b>3/5</b>, 보석은 18,194개예요. 오늘은 주말이라 <b>30분 간격 정시</b>로 돌고, 점프 테스트 없이 차근차근 진행해요.</p>',
    '<p class="note">11:30 회차에서는 먼저 <b>유닛 128 보상 상자를 열어 보석 +5(18,194 → 18,199)</b>를 받고, 「계절별 자연재해 위험 안내하기」의 <b>Practice(맞춤형 연습)를 16문항·정확도 94%</b>로 완주해 <b>+14 XP</b>를 얻었어요(한 문제만 틀려 하트 3/5 → 2/5). 이어 <b>하트 연습을 오답 없이 완주</b>해 <b>+5 XP</b>와 함께 <b>하트를 3/5로 회복</b>했어요. 다음 노드는 같은 유닛의 <b>유닛 복습</b>이고, 그 뒤로 유닛 129 「아름다운 자연 명소 묘사하기」로 이어져요. 오늘은 주말이라 <b>30분 간격 정시</b>로 돌고, 점프 테스트 없이 차근차근 진행해요.</p>')

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 18,194개 · 12-05 11:18 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 18,199개 · 12-05 11:43 기준</p>')

# ── 셋톡 요약 · 올빼미 대사 ───────────────────────────────────
rep('듀오링고 <b>811일 · 6,138 XP</b> 1위 · 유닛 128 Lesson 1 완료 · 11시 회차·오피스 반영',
    '듀오링고 <b>811일 · 6,157 XP</b> 1위 · 유닛 128 Practice 완료 · 11시 30분 회차·오피스 반영')
rep("'리그 1위 6,138 XP · +370 차!',",
    "'리그 1위 6,157 XP · +389 차!',")
rep("['owl', '811일 연속 스트릭! 리그는 6,138 XP로 1위, 2위와 +370점 차예요 🥇', 42],",
    "['owl', '811일 연속 스트릭! 리그는 6,157 XP로 1위, 2위와 +389점 차예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:100])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("NO CHANGE")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK updated")
