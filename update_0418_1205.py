#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 04:18 듀오링고 회차 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 00:30</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 04:18</div>')
rep("var STATUS_VER = '20261205_0030';",
    "var STATUS_VER = '20261205_0418';")

# ── 오피스 히어로 칩 · 지도 ───────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 5,818 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 5,876 XP</span>')
rep('<span class="desc">811일 연속 · 리그 1위 5,818 XP (+250)</span>',
    '<span class="desc">811일 연속 · 리그 1위 5,876 XP (+108)</span>')

# ── 하트 ─────────────────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 3/5</span>',
    '<span class="chip p"><i></i>하트 2/5</span>')

# ── 리더보드 XP ──────────────────────────────────────────────
rep('<div class="xp">5,818<small>XP</small></div>',
    '<div class="xp">5,876<small>XP</small></div>')
rep('<div class="xp">5,568<small>-250</small></div>',
    '<div class="xp">5,768<small>-108</small></div>')
rep('<div class="xp">5,098<small>-720</small></div>',
    '<div class="xp">5,098<small>-778</small></div>')

# ── 리더보드 설명 ────────────────────────────────────────────
rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 00:30 리더보드에서 2위 jaclin vats와 <b>+250점</b> 차(3위 onur -720, 4위 Pon5 3,854)로 1위예요. jaclin vats가 30분 만에 5,518 → 5,568(+50)로 따라붙어 격차가 285 → 250점이 됐어요. 00:30 회차는 유닛 126 ‘날씨 예보하기’ <b>Lesson 1을 16문항 연속 정답(오답 0)</b>으로 마쳐 +15 XP를 받았고, 스토리 ‘해변의 화가’는 중반까지 갔지만 화면마다 오디오 확인이 필요해 마무리하지 못했어요(스토리 XP 미지급 · 하트 4 → 3). 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 04:18 리더보드에서 2위 jaclin vats와 <b>+108점</b> 차(3위 onur -778, 4위 Pon5 3,870)로 1위예요. 3시간 반 동안 jaclin vats가 5,568 → 5,768(+200)로 크게 따라붙어 격차가 250 → 108점으로 좁혀졌어요. 04시 회차는 유닛 126 <b>스토리 ‘해변의 화가’를 완료(+28 XP)</b>하고 같은 유닛 <b>Lesson을 마쳐(+30 XP)</b> 총 +58 XP를 받았어요. 마지막 하트 1개는 짝짓기에서 선택이 어긋나 잃었어요(3 → 2). 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 126 스토리 차례</div>',
    '<div class="nm">섹션 8 · 유닛 126 연습 차례</div>')
rep("<p class=\"note\">유닛 126 ‘날씨 예보하기’ <b>Lesson 1 완료</b>(+15 XP · 16문항 연속 정답 · 오답 0).<br>스토리 ‘해변의 화가’는 완료하지 못해 다음 회차에 다시 시작해야 해요(하트 3/5). 그다음 순서는 Lesson → 라디오(나중에 하기) → Practice → 유닛 복습이에요.</p>",
    "<p class=\"note\">유닛 126 ‘날씨 예보하기’ <b>스토리 ‘해변의 화가’ 완료</b>(+28 XP) → <b>Lesson 완료</b>(+30 XP) → 보상 상자 열어 보석 +15개(18,174 → 18,189).<br>오늘의 퀘스트 3종(50 XP · 레슨 2개 만점 · 20분 학습) 모두 완료. 남은 순서는 <b>라디오(나중에 하기) → Practice → 유닛 복습</b>이고, 하트가 2/5라 다음 회차는 하트 연습부터 하는 게 좋아요.</p>")

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 18,174개 · 12-05 00:30 기준</p>',
    '<p class="foot">무료 계정 · 하트 2/5 · 보석 18,189개 · 12-05 04:18 기준</p>')

# ── 올빼미 대사 ─────────────────────────────────────────────
rep("'리그 1위 5,818 XP · +250 차!',",
    "'리그 1위 5,876 XP · +108 차!',")
rep("['owl', '811일 연속 스트릭 갱신! 리그는 5,818 XP로 1위예요 🥇', 42],",
    "['owl', '811일 연속 스트릭 갱신! 리그는 5,876 XP로 1위예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:80])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("no change")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("ok", len(edits), "edits")
