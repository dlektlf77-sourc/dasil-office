#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-04 12:00 듀오링고 회차 반영 (다실 오피스)"""
import io, sys, re

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 ─────────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.04 09:00</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.04 12:17</div>')

# ── 오피스 히어로 칩 ────────────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 5,550 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 5,625 XP</span>')
rep('<div class="head-note">09:00 기준</div>',
    '<div class="head-note">12:17 기준</div>')

# ── 지도 카드 ───────────────────────────────────────────────
rep('<span class="desc">810일 연속 · 리그 1위 5,550 XP (+936)</span>',
    '<span class="desc">810일 연속 · 리그 1위 5,625 XP (+1,011)</span>')

# ── 푸터 (오피스·체험단 등 09:00 기준 표기) ─────────────────
html = html.replace('2026.12.04 09:00 기준', '2026.12.04 12:17 기준')
html = html.replace('2026-12-04 09:00 기준', '2026-12-04 12:17 기준')

# ── 듀오링고 히어로 ─────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 4/5</span>',
    '<span class="chip p"><i></i>하트 5/5</span>')
rep('<span class="chip g"><i></i>보석 18,142</span>',
    '<span class="chip g"><i></i>보석 18,147</span>')

# ── 리더보드 ────────────────────────────────────────────────
rep('<div class="xp">5,550<small>XP</small></div>',
    '<div class="xp">5,625<small>XP</small></div>')
rep('<div class="bar"><i style="width:83%"></i></div>',
    '<div class="bar"><i style="width:82%"></i></div>')
rep('<div class="xp">4,614<small>-936</small></div>',
    '<div class="xp">4,614<small>-1,011</small></div>')
rep('<div class="bar"><i style="width:76%"></i></div>',
    '<div class="bar"><i style="width:75%"></i></div>')
rep('<div class="xp">4,216<small>-1,334</small></div>',
    '<div class="xp">4,216<small>-1,409</small></div>')

# ── 리더보드 노트 ───────────────────────────────────────────
rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-04 09:13 리더보드에서 2위 onur와 +936점 차(3위 jaclin vats -1,334)로 1위예요. 09시 회차는 유닛 124 일반 레슨을 점프 테스트 없이 마쳤고, 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-04 12:16 리더보드에서 2위 onur와 <b>+1,011점</b> 차(3위 jaclin vats -1,409, 4위 Benjamin 3,770)로 1위예요. 12시 회차는 점프 테스트 없이 맞춤형 연습(+10 XP)과 유닛 124 복습(+40 XP)을 오답 없이 마쳤고, 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

# ── 오늘의 루틴 : 일본어 진도 ───────────────────────────────
rep('<div class="rt"><div class="em">🇯🇵</div><div class="h">일본어</div><div class="sp"></div><div class="nm">섹션 8 · 유닛 124 스토리 완료</div></div>',
    '<div class="rt"><div class="em">🇯🇵</div><div class="h">일본어</div><div class="sp"></div><div class="nm">섹션 8 · 유닛 125 진행</div></div>')
rep('<p class="note">유닛 124 ‘우주 탐사 영상에 대해 말하기’ 스토리 ‘空飛ぶカメラ’ 완료(+28 XP, 스토리 1/1) · 다음은 Lesson 1 of 1.<br>점프 테스트 없이 차근차근 진행해요 · 09:00 회차는 하트 회복(2/5)부터 해요.</p>',
    '<p class="note">유닛 124 ‘우주 탐사 영상에 대해 말하기’ 복습까지 완료(보상 상자 +5 보석 · 맞춤형 연습 +10 XP · 유닛 복습 +40 XP, 모두 무오답).<br>현재 위치는 섹션 8 유닛 125 ‘우주여행의 미래에 대해 토론하기’ Lesson 1 of 1 · 다음 15:00 회차에서 이어가요. 오늘의 퀘스트 3종(50 XP·15분·연속 정답)도 모두 완료.</p>')
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 18,142개 · 12-04 09:13 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,147개 · 12-04 12:16 기준</p>')

# ── 셋톡 요약 · 올빼미 대사 ─────────────────────────────────
rep('<li><b>06:00 듀오링고</b> — 하트 <b>2/5</b> 공유하고 @뮤즈 확인 완료 · 09:00 회차는 하트 회복부터 해요</li>',
    '<li><b>12:00 듀오링고</b> — 일본어 맞춤형 연습·유닛 124 복습을 오답 없이 마쳐 <b>5,625 XP</b>(+75) · 1위 격차 +1,011</li>')
rep("'리그 1위 5,550 XP · +936 차!'",
    "'리그 1위 5,625 XP · +1,011 차!'")
rep("['owl', '810일 연속 스트릭 갱신! 리그는 5,550 XP로 1위예요 🥇', 42]",
    "['owl', '810일 연속 스트릭 갱신! 리그는 5,625 XP로 1위예요 🥇', 42]")

# ── 상태 버전 ───────────────────────────────────────────────
rep("var STATUS_VER = '20261204_0923';",
    "var STATUS_VER = '20261204_1217';")

for old, new, count in edits:
    n = html.count(old)
    if n < 1:
        print("MISS:", old[:80])
        continue
    html = html.replace(old, new, count)

# 검증
def cnt(s):
    return html.count(s)

checks = ['5,625', '1,011', '1,409', '18,147', '하트 5/5', '유닛 125']
for c in checks:
    print(c, cnt(c))
print('남은 5,550:', cnt('5,550'), '| 남은 18,142:', cnt('18,142'), '| 남은 +936:', cnt('+936'))

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("written", len(orig), "->", len(html))
