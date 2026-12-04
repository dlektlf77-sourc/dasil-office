#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 04:43 듀오링고 회차 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 04:18</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 04:43</div>')
rep("var STATUS_VER = '20261205_0418';",
    "var STATUS_VER = '20261205_0443';")

# ── 오피스 히어로 칩 · 지도 ───────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 5,876 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 5,881 XP</span>')
rep('<span class="desc">811일 연속 · 리그 1위 5,876 XP (+108)</span>',
    '<span class="desc">811일 연속 · 리그 1위 5,881 XP (+113)</span>')

# ── 하트 ─────────────────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 2/5</span>',
    '<span class="chip p"><i></i>하트 3/5</span>')

# ── 리더보드 XP ──────────────────────────────────────────────
rep('<div class="xp">5,876<small>XP</small></div>',
    '<div class="xp">5,881<small>XP</small></div>')
rep('<div class="xp">5,768<small>-108</small></div>',
    '<div class="xp">5,768<small>-113</small></div>')
rep('<div class="xp">5,098<small>-778</small></div>',
    '<div class="xp">5,098<small>-783</small></div>')

# ── 리더보드 설명 ────────────────────────────────────────────
rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 04:18 리더보드에서 2위 jaclin vats와 <b>+108점</b> 차(3위 onur -778, 4위 Pon5 3,870)로 1위예요. 3시간 반 동안 jaclin vats가 5,568 → 5,768(+200)로 크게 따라붙어 격차가 250 → 108점으로 좁혀졌어요. 04시 회차는 유닛 126 <b>스토리 ‘해변의 화가’를 완료(+28 XP)</b>하고 같은 유닛 <b>Lesson을 마쳐(+30 XP)</b> 총 +58 XP를 받았어요. 마지막 하트 1개는 짝짓기에서 선택이 어긋나 잃었어요(3 → 2). 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 04:43 리더보드에서 2위 jaclin vats와 <b>+113점</b> 차(3위 onur -783, 4위 Pon5 3,870)로 1위예요. 2위 jaclin vats는 04:18 이후 XP가 그대로라 격차가 108 → 113점으로 조금 벌어졌어요. 04시 30분 회차는 먼저 <b>하트 연습 16문항을 오답 없이 마쳐</b> 하트 1개를 회복하고(+5 XP · 하트 2 → 3), 유닛 126 라디오 ‘오키나와의 아름다운 자연’은 <b>나중에 하기</b>로 넘긴 뒤 <b>Practice 레슨</b>에 들어가 11문항을 맞히고 1문항(짝짓기)을 틀렸어요(하트 3 → 2에서 회복분 포함 4 → 3). 시간 마감(04:48)이 지나 레슨은 끝내지 못해 XP 반영 전에 나왔고, 다음 회차에 이 레슨부터 이어서 풀면 돼요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 126 연습 차례</div>',
    '<div class="nm">섹션 8 · 유닛 126 Practice 이어서</div>')
rep("<p class=\"note\">유닛 126 ‘날씨 예보하기’ <b>스토리 ‘해변의 화가’ 완료</b>(+28 XP) → <b>Lesson 완료</b>(+30 XP) → 보상 상자 열어 보석 +15개(18,174 → 18,189).<br>오늘의 퀘스트 3종(50 XP · 레슨 2개 만점 · 20분 학습) 모두 완료. 남은 순서는 <b>라디오(나중에 하기) → Practice → 유닛 복습</b>이고, 하트가 2/5라 다음 회차는 하트 연습부터 하는 게 좋아요.</p>",
    "<p class=\"note\">유닛 126 ‘날씨 예보하기’ — <b>하트 연습 16문항 완벽 완료</b>(+5 XP · 하트 +1) → 라디오 ‘오키나와의 아름다운 자연’ <b>나중에 하기</b> → <b>Practice 레슨</b> 11문항 정답·1문항 오답에서 시간 마감으로 중단.<br>다음 회차 순서는 <b>이 Practice 이어서 → 유닛 복습 → 유닛 127</b>이에요. 하트는 3/5라 회차 초반에 하트 연습을 한 번 더 하면 좋아요.</p>")

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 2/5 · 보석 18,189개 · 12-05 04:18 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 18,189개 · 12-05 04:43 기준</p>')

# ── 올빼미 대사 ─────────────────────────────────────────────
rep("'리그 1위 5,876 XP · +108 차!',",
    "'리그 1위 5,881 XP · +113 차!',")
rep("['owl', '811일 연속 스트릭 갱신! 리그는 5,876 XP로 1위예요 🥇', 42],",
    "['owl', '811일 연속 스트릭 갱신! 리그는 5,881 XP로 1위예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:80])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("no change")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("ok", len(edits), "edits")
