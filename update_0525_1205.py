#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 05:25 듀오링고 회차 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 04:43</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 05:25</div>')
rep("var STATUS_VER = '20261205_0443';",
    "var STATUS_VER = '20261205_0525';")

# ── 오피스 히어로 칩 · 지도 ───────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 5,881 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 5,939 XP</span>')
rep('<span class="desc">811일 연속 · 리그 1위 5,881 XP (+113)</span>',
    '<span class="desc">811일 연속 · 리그 1위 5,939 XP (+171)</span>')

# ── 리더보드 XP ──────────────────────────────────────────────
rep('<div class="xp">5,881<small>XP</small></div>',
    '<div class="xp">5,939<small>XP</small></div>')
rep('<div class="xp">5,768<small>-113</small></div>',
    '<div class="xp">5,768<small>-171</small></div>')
rep('<div class="xp">5,098<small>-783</small></div>',
    '<div class="xp">5,098<small>-841</small></div>')

# ── 리더보드 설명 ────────────────────────────────────────────
rep('<p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 04:43 리더보드에서 2위 jaclin vats와 <b>+113점</b> 차(3위 onur -783, 4위 Pon5 3,870)로 1위예요. 2위 jaclin vats는 04:18 이후 XP가 그대로라 격차가 108 → 113점으로 조금 벌어졌어요. 04시 30분 회차는 먼저 <b>하트 연습 16문항을 오답 없이 마쳐</b> 하트 1개를 회복하고(+5 XP · 하트 3 → 4), 유닛 126 라디오 ‘오키나와의 아름다운 자연’은 <b>나중에 하기</b>로 넘긴 뒤 <b>Practice 레슨</b>에 들어가 12문항 중 1문항(짝짓기)만 틀렸지만(시작 하트 3/5 → 연습으로 4/5 → 오답으로 3/5), 마감 시각(04:48)이 지나 완료하지 못해 <b>학습 기록은 저장되지 않았어요</b>. Practice 노드는 다시 ‘시작’ 상태이니 다음 회차에 처음부터 풀면 돼요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 05:25 리더보드에서 2위 jaclin vats와 <b>+171점</b> 차(3위 onur -841, 4위 Pon5 3,870)로 1위예요. 2위 jaclin vats는 04:43 이후 XP가 그대로라 격차가 113 → 171점으로 더 벌어졌어요. 05시 회차는 04:30에 마감으로 못 끝낸 유닛 126 Practice를 이어 풀어 <b>완료(+13 XP)</b>하고, <b>하트 연습 16문항을 오답 없이 마쳐</b> 하트 1개를 회복(+5 XP · 하트 2 → 3), 이어서 <b>유닛 126 유닛 복습을 15문항 전부 정답으로 완료(+40 XP)</b>해 이번 회차에만 <b>+58 XP</b>를 더했어요. 유닛 126 ‘날씨 예보하기’는 이걸로 마무리됐고 크라운도 하나 늘었어요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 126 Practice 이어서</div>',
    '<div class="nm">섹션 8 · 유닛 127 Lesson 차례</div>')
rep('<p class="note">유닛 126 ‘날씨 예보하기’ — <b>하트 연습 16문항 완벽 완료</b>(+5 XP · 하트 +1) → 라디오 ‘오키나와의 아름다운 자연’ <b>나중에 하기</b> → <b>Practice 레슨</b> 12문항 중 1문항 오답까지 갔으나 마감으로 미완료(기록 저장 안 됨).<br>다음 회차 순서는 <b>Practice(처음부터) → 유닛 복습 → 유닛 127</b>이에요. 하트는 3/5라 회차 초반에 하트 연습을 한 번 더 하면 좋아요.</p>',
    '<p class="note">유닛 126 ‘날씨 예보하기’ <b>전체 완료</b> — 05시 회차에 <b>Practice 완료</b>(+13 XP, 1문항 오답으로 하트 2/5) → <b>하트 연습 16문항 완벽</b>(+5 XP · 하트 3/5) → <b>유닛 복습 15문항 만점</b>(+40 XP)로 마쳤어요.<br>다음 순서는 <b>유닛 127 ‘위험한 기상 상황 알리기’ Lesson 1</b> → 스토리예요. 하트가 3/5라 오답이 두 번 나오면 하트 연습을 끼워 넣어요.</p>')

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 18,189개 · 12-05 04:43 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 18,189개 · 12-05 05:25 기준</p>')

# ── 올빼미 대사 ─────────────────────────────────────────────
rep("'리그 1위 5,881 XP · +113 차!',",
    "'리그 1위 5,939 XP · +171 차!',")
rep("['owl', '811일 연속 스트릭 갱신! 리그는 5,881 XP로 1위예요 🥇', 42],",
    "['owl', '811일 연속 스트릭 갱신! 리그는 5,939 XP로 1위예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:80])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("no change")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("ok", len(edits), "edits")
