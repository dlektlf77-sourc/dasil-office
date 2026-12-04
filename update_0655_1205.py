#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 06:30 듀오링고 회차 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 06:20</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 06:55</div>')
rep("var STATUS_VER = '20261205_0620';",
    "var STATUS_VER = '20261205_0655';")

# ── 오피스 히어로 칩 · 지도 ───────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 5,964 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 6,005 XP</span>')
rep('<span class="desc">811일 연속 · 리그 1위 5,964 XP (+196)</span>',
    '<span class="desc">811일 연속 · 리그 1위 6,005 XP (+237)</span>')

# ── 등급·하트 칩 ──────────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 3/5</span>',
    '<span class="chip p"><i></i>하트 1/5</span>')
rep('<span class="chip g"><i></i>보석 18,189</span>',
    '<span class="chip g"><i></i>보석 18,204</span>')

# ── 리더보드 XP ──────────────────────────────────────────────
rep('<div class="xp">5,964<small>XP</small></div>',
    '<div class="xp">6,005<small>XP</small></div>')
rep('<div class="xp">5,768<small>-196</small></div>',
    '<div class="xp">5,768<small>-237</small></div>')
rep('<div class="xp">5,098<small>-866</small></div>',
    '<div class="xp">5,098<small>-907</small></div>')

# ── 리더보드 설명 ────────────────────────────────────────────
old_note = [l for l in html.split("\n") if '막대 길이는 1위 XP 기준 비율 · 12-05 06:15' in l][0]
new_note = ('        <p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 06:47 리더보드에서 2위 jaclin vats와 '
            '<b>+237점</b> 차(3위 onur -907, 4위 Pon5 3,870)로 1위예요. 2·3위는 05:42 이후 XP가 그대로인데 '
            '우리만 <b>+41 XP</b>를 더해 격차가 196 → <b>237점</b>으로 벌어졌어요. 06시 30분 회차는 '
            '<b>스토리 ‘非常用バッグ’ 완주(+28 XP · 정확도 100%)</b>와 유닛 127 <b>Lesson 1</b>(+13 XP)을 마쳤어요. '
            '스토리는 장면 오디오가 길어 회차 초반에 넣어야 30분 안에 끝나요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')
rep(old_note, new_note)

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 127 스토리 차례</div>',
    '<div class="nm">섹션 8 · 유닛 127 라디오 → Practice</div>')

old_rt = [l for l in html.split("\n") if '유닛 127 ‘위험한 기상 상황 알리기’ <b>Lesson 1 완료</b>' in l][0]
new_rt = ('        <p class="note">유닛 127 ‘위험한 기상 상황 알리기’ <b>스토리 ‘非常用バッグ’ 완주</b> — 06시 30분 회차에 '
          '회차 초반에 넣어 <b>정확도 100%</b>(+28 XP)로 끝냈어요. 이어서 <b>Lesson 1</b>를 8분에 마쳐 <b>+13 XP</b>, '
          '회차 합계 <b>+41 XP</b>예요. 유닛 보상 상자도 열어 <b>보석 +15개</b>(18,189 → 18,204)를 받았어요.<br>'
          '다음 순서는 <b>라디오(나중에 하기) → Practice → 유닛 복습</b>이고, 그다음 유닛 128 ‘계절별 자연재해 위험 안내하기’예요. '
          '점프 테스트는 쓰지 않고 차근차근 진행해요. 하트가 <b>1/5</b>이라 다음 회차는 <b>/practice 하트 연습</b>부터 시작해요.</p>')
rep(old_rt, new_rt)

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 18,189개 · 12-05 06:20 기준</p>',
    '<p class="foot">무료 계정 · 하트 1/5 · 보석 18,204개 · 12-05 06:55 기준</p>')

# ── 올빼미 대사 ──────────────────────────────────────────────
rep("'리그 1위 5,964 XP · +196 차!',",
    "'리그 1위 6,005 XP · +237 차!',")
rep("['owl', '811일 연속 스트릭 갱신! 리그는 5,964 XP로 1위예요 🥇', 42],",
    "['owl', '811일 연속 스트릭 갱신! 리그는 6,005 XP로 1위예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:80])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("no change")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("ok", len(edits), "edits")
