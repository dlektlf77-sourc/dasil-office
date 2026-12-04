#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 07:30 듀오링고 회차 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 07:16</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 07:45</div>')
rep("var STATUS_VER = '20261205_0716';",
    "var STATUS_VER = '20261205_0745';")

# ── 히어로 칩 ────────────────────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 6,015 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 6,015 XP (07:16)</span>')

# ── 하트 칩 ─────────────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 3/5</span>',
    '<span class="chip p"><i></i>하트 2/5</span>')

# ── 리더보드 설명 ────────────────────────────────────────────
old_note = [l for l in html.split("\n") if '막대 길이는 1위 XP 기준 비율' in l][0]
new_note = ('        <p class="note">막대 길이는 1위 XP 기준 비율 · 마지막으로 확인한 12-05 07:14 리더보드에서 2위 jaclin vats와 '
            '<b>+247점</b> 차(3위 onur -917, 4위 Pon5 3,870)로 1위였어요. 07:30 회차에서 <b>Practice 레슨을 완주</b>했는데, '
            '끝난 직후 07:44부터 <b>duolingo.com이 502 Bad Gateway</b>로 막혀 이번 회차 XP와 리더보드 숫자는 확인하지 못했어요. '
            '표시된 6,015 XP는 <b>07:16 기준</b>이고, 획득 XP는 <b>08:00 회차에서 확인해 바로 잡을게요</b>. 12-06 일요일 19:00 마감까지 1위를 지켜요.</p>')
rep(old_note, new_note)

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 127 라디오(시작 대기) → Practice</div>',
    '<div class="nm">섹션 8 · 유닛 127 Practice 완료 · 유닛 복습 잠김</div>')

old_rt = [l for l in html.split("\n") if '07시 회차는 <b>하트 회복 우선</b>' in l][0]
new_rt = ('        <p class="note">07:30 회차는 <b>유닛 127 라디오를 ‘나중에 하기’로 넘기고 Practice(맞춤형 연습 +10 XP)를 완주</b>했어요. '
          '16문제 중 1문제(좋아하는 전문 분야)만 틀리고 이후 <b>15문제 연속 정답</b>이었고, 하트는 <b>3/5 → 2/5</b>, 보석은 18,194개 그대로예요.<br>'
          '<b>유닛 복습은 잠겨 있어요</b> — 라디오와 Practice를 마쳐야 열리는데 라디오는 ‘나중에 하기’로 미뤄 둔 상태예요. '
          '하트가 2/5라 다음 회차는 <b>하트 연습(/practice) 1회</b>로 하트를 먼저 채운 뒤 진행하는 게 좋아요. '
          '07:44부터 듀오링고 웹이 502로 막혀 XP·리더보드 확인은 08:00 회차로 넘겼어요. 점프 테스트는 쓰지 않고 차근차근 진행해요.</p>')
rep(old_rt, new_rt)

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 18,194개 · 12-05 07:16 기준</p>',
    '<p class="foot">무료 계정 · 하트 2/5 · 보석 18,194개 · 12-05 07:45 기준</p>')

# ── 올빼미 대사 ──────────────────────────────────────────────
rep("'리그 1위 6,015 XP · +247 차!',",
    "'리그 1위 6,015 XP · +247 차 (07:16)',")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:80])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("NO CHANGE")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK updated")
