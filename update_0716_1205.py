#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 07:00 듀오링고 회차 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 06:53</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 07:16</div>')
rep("var STATUS_VER = '20261205_0653';",
    "var STATUS_VER = '20261205_0716';")

# ── 오피스 히어로 칩 · 지도 ───────────────────────────────────
rep('<span class="chip p"><i></i>리그 1위 · 6,005 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 6,015 XP</span>')
rep('<span class="desc">811일 연속 · 리그 1위 6,005 XP (+237)</span>',
    '<span class="desc">811일 연속 · 리그 1위 6,015 XP (+247)</span>')

# ── 등급·하트 칩 ──────────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 1/5</span>',
    '<span class="chip p"><i></i>하트 3/5</span>')
rep('<span class="chip g"><i></i>보석 18,204</span>',
    '<span class="chip g"><i></i>보석 18,194</span>')

# ── 리더보드 XP ──────────────────────────────────────────────
rep('<div class="xp">6,005<small>XP</small></div>',
    '<div class="xp">6,015<small>XP</small></div>')
rep('<div class="xp">5,768<small>-237</small></div>',
    '<div class="xp">5,768<small>-247</small></div>')
rep('<div class="xp">5,098<small>-907</small></div>',
    '<div class="xp">5,098<small>-917</small></div>')

# ── 리더보드 설명 ────────────────────────────────────────────
old_note = [l for l in html.split("\n") if '막대 길이는 1위 XP 기준 비율 · 12-05 06:47' in l][0]
new_note = ('        <p class="note">막대 길이는 1위 XP 기준 비율 · 12-05 07:14 리더보드에서 2위 jaclin vats와 '
            '<b>+247점</b> 차(3위 onur -917, 4위 Pon5 3,870)로 1위예요. 2·3위 XP는 06:47 기준에서 그대로인데 '
            '우리가 <b>+10 XP</b>를 더해 격차가 237 → <b>247점</b>이 됐어요. 07시 회차는 하트가 <b>1/5</b>이라 '
            '<b>하트 연습(/practice) 2회</b>(각 +5 XP · 정확도 94%)로 <b>하트를 3/5로 회복</b>하는 데 썼어요. '
            '12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')
rep(old_note, new_note)

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 127 라디오 → Practice</div>',
    '<div class="nm">섹션 8 · 유닛 127 라디오(시작 대기) → Practice</div>')

old_rt = [l for l in html.split("\n") if '유닛 127 ‘위험한 기상 상황 알리기’ <b>스토리 ‘非常用バッグ’ 완주</b>' in l][0]
new_rt = ('        <p class="note">07시 회차는 <b>하트 회복 우선</b> — <b>/practice 하트 연습 2회</b>(각 <b>+5 XP</b> · 정확도 94%)로 '
          '하트를 <b>1/5 → 3/5</b>로 올렸어요(하트 하나 획득 안내 확인). 지난 오답 복습(財布は家に置いたままだよ)까지 마쳤고 '
          '회차 합계 <b>+10 XP</b>예요.<br>'
          '다음 순서는 <b>유닛 127 라디오(시작 대기) → Practice → 유닛 복습</b>이고, 그다음 유닛 128 ‘계절별 자연재해 위험 안내하기’예요. '
          '점프 테스트는 쓰지 않고 차근차근 진행해요. 하트 3/5라 다음 회차는 레슨을 이어갈 수 있어요.</p>')
rep(old_rt, new_rt)

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 1/5 · 보석 18,204개 · 12-05 06:53 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 18,194개 · 12-05 07:16 기준</p>')

# ── 올빼미 대사 ──────────────────────────────────────────────
rep("'리그 1위 6,005 XP · +237 차!',",
    "'리그 1위 6,015 XP · +247 차!',")
rep("['owl', '811일 연속 스트릭 갱신! 리그는 6,005 XP로 1위예요 🥇', 42],",
    "['owl', '811일 연속 스트릭 갱신! 리그는 6,015 XP로 1위예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:80])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("NO CHANGE")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK updated")
