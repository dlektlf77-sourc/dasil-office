#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 06:00 듀오링고 회차 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


def rep_any(olds, new):
    for o in olds:
        if html.count(o) >= 1:
            rep(o, new)
            return
    raise SystemExit("NOT FOUND(any): " + olds[0][:70])


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 05:30</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 06:20</div>')
rep("var STATUS_VER = '20261205_0530';",
    "var STATUS_VER = '20261205_0620';")

# ── 오피스 히어로 칩 · 지도 ───────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 5,954 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 5,964 XP</span>')
rep('<span class="desc">811일 연속 · 리그 1위 5,954 XP (+186)</span>',
    '<span class="desc">811일 연속 · 리그 1위 5,964 XP (+196)</span>')

# ── 등급·하트 칩 ──────────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 1/5</span>',
    '<span class="chip p"><i></i>하트 3/5</span>')
rep('<span class="chip g"><i></i>보석 18,174</span>',
    '<span class="chip g"><i></i>보석 18,189</span>')

# ── 리더보드 XP ──────────────────────────────────────────────
rep('<div class="xp">5,954<small>XP</small></div>',
    '<div class="xp">5,964<small>XP</small></div>')
rep('<div class="xp">5,768<small>-186</small></div>',
    '<div class="xp">5,768<small>-196</small></div>')
rep('<div class="xp">5,098<small>-856</small></div>',
    '<div class="xp">5,098<small>-866</small></div>')

# ── 리더보드 설명 ────────────────────────────────────────────
old_note = [l for l in html.split("\n") if '막대 길이는 1위 XP 기준 비율 · 12-05 05:42' in l][0]
new_note = ('        <p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 06:15 리더보드에서 2위 jaclin vats와 '
            '<b>+196점</b> 차(3위 onur -866, 4위 Pon5 3,870)로 1위예요. 2·3위는 05:42 이후 XP가 그대로인데 '
            '우리만 +10 XP를 더해 격차가 186 → <b>196점</b>으로 벌어졌어요. 06시 회차는 마감·하트 규칙 때문에 '
            '스토리(35 XP)는 건너뛰고 <b>하트 연습 2회</b>만 돌았어요 — 1회차 16문항 <b>전부 정답</b>(+5 XP · 하트 2/5), '
            '2회차 19문항 중 1개만 오답(+5 XP · 하트 3/5)으로 <b>+10 XP</b>와 하트 1 → 3을 만들었어요. '
            '12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')
rep(old_note, new_note)

# ── 오늘의 루틴 ──────────────────────────────────────────────
old_rt = [l for l in html.split("\n") if '유닛 127 ‘위험한 기상 상황 알리기’ <b>Lesson 1 완료</b>' in l][0]
new_rt = ('        <p class="note">유닛 127 ‘위험한 기상 상황 알리기’ <b>Lesson 1 완료</b> — 05시 30분 회차에 15문항 '
          '<b>전부 정답</b>(+15 XP)으로 마쳤어요. 06시 회차는 <b>하트 1/5 → 3/5</b> 회복에 집중해 '
          '<b>/practice 하트 연습 2회</b>(16문항 만점, 19문항 중 1오답)로 +10 XP를 쌓았어요. '
          '스토리는 오디오 장면이 길어 06:12 이후 시작 금지 규칙에 걸려 <b>다음 회차로 넘겼어요</b>.<br>'
          '다음 순서는 <b>스토리 ‘非常用バッグ’(처음부터) → Lesson → 라디오(나중에 하기) → Practice</b>예요. '
          '스토리는 30분 회차에서는 <b>회차 초반</b>에 넣어야 마감 안에 끝나요.</p>')
rep(old_rt, new_rt)

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 1/5 · 보석 18,189개 · 12-05 05:30 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 18,189개 · 12-05 06:20 기준</p>')

# ── 올빼미 대사 ──────────────────────────────────────────────
rep("'리그 1위 5,954 XP · +186 차!',",
    "'리그 1위 5,964 XP · +196 차!',")
rep("['owl', '811일 연속 스트릭 갱신! 리그는 5,954 XP로 1위예요 🥇', 42],",
    "['owl', '811일 연속 스트릭 갱신! 리그는 5,964 XP로 1위예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:80])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("no change")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("ok", len(edits), "edits")
