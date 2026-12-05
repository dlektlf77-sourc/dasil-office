#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 14:30 회차(보상 상자 → Practice → 유닛 130 복습 완료, 하트 연습) 스냅샷 반영 (다실 오피스)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.05 14:20</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.05 14:52</div>')
rep("var STATUS_VER = '20261205_1420';",
    "var STATUS_VER = '20261205_1452';")

# ── 홈 방 목록 · 히어로 칩 ─────────────────────────────────────
rep('<span class="desc">811일 연속 · 리그 1위 6,368 XP (+600)</span>',
    '<span class="desc">811일 연속 · 리그 1위 6,423 XP (+655)</span>')
rep('<span class="chip p"><i></i>리그 1위 · 6,368 XP</span>',
    '<span class="chip p"><i></i>리그 1위 · 6,423 XP</span>')

# ── 하트 · 보석 칩 ──────────────────────────────────────────
rep('<span class="chip p"><i></i>하트 2/5</span>',
    '<span class="chip p"><i></i>하트 1/5</span>')
rep('<span class="chip g"><i></i>보석 18,204</span>',
    '<span class="chip g"><i></i>보석 18,209</span>')

# ── 리더보드 ────────────────────────────────────────────────
rep('<div class="xp">6,368<small>XP</small></div>',
    '<div class="xp">6,423<small>XP</small></div>')
rep('<div class="xp">5,768<small>-600</small></div>',
    '<div class="xp">5,768<small>-655</small></div>')
rep('<div class="xp">5,098<small>-1,270</small></div>',
    '<div class="xp">5,098<small>-1,325</small></div>')
rep('<div class="nm">jaclin vats</div>\n              <div class="bar"><i style="width:94%"></i></div>',
    '<div class="nm">jaclin vats</div>\n              <div class="bar"><i style="width:90%"></i></div>')
rep('<div class="nm">onur</div>\n              <div class="bar"><i style="width:84%"></i></div>',
    '<div class="nm">onur</div>\n              <div class="bar"><i style="width:79%"></i></div>')

rep('<p class="note">14:00 회차 후(14:18 리더보드) 기준 1위 <b>6,368 XP</b> · 2위 jaclin vats(5,768)와 <b>+600점</b> 차(3위 onur -1,270, 4위 NAKAYA 3,947)예요. 이번 회차는 유닛 130 「자연 풍경 묘사하기」의 <b>스토리 ‘ハチと瞑想’를 오답 없이 완주(+28 XP)</b>하고, 이어 열린 <b>두 번째 Lesson을 15문항 연속 정답으로 완주(+15 XP)</b>해 합계 <b>+43 XP</b>를 더했어요. 하트는 <b>2/5</b> 그대로, 보석 18,204개·크라운 125예요. <b>유닛 130의 Lesson·스토리를 모두 마쳐</b> 이제 보상 상자 → 라디오 → Practice → 유닛 복습만 남았어요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>',
    '<p class="note">14:30 회차 후(14:43 리더보드) 기준 1위 <b>6,423 XP</b> · 2위 jaclin vats(5,768)와 <b>+655점</b> 차(3위 onur -1,325, 4위 NAKAYA 3,947)예요. 이번 회차는 <b>보상 상자(+보석 5) → 라디오 ‘学校のうさぎたち’ 나중에 하기 → 유닛 130 Practice(정확도 100%) → 유닛 130 유닛 복습 15문항 연속 정답</b>으로 <b>유닛 130을 완전히 마쳤고</b>, 회차 XP는 <b>+55</b>예요. 이어 유닛 131 「아파트 방범 시설을 설명하기」 Lesson 1을 시작했지만 문장 조립 2문항을 틀려 <b>하트가 2/5 → 0/5</b>가 되어 레슨은 완료하지 못했어요(보석 450 충전은 거절). 그 뒤 <b>하트 연습 16문항</b>을 모두 맞혀 <b>하트 1개를 회복(1/5)</b>했어요. 보석은 상자 보상으로 18,209개, 크라운 125예요. 12-06 일요일 19:00 마감까지 이 격차를 지켜요.</p>')

# ── 오늘의 루틴 ──────────────────────────────────────────────
rep('<div class="nm">섹션 8 · 유닛 130 스토리·Lesson 완료 → 다음은 보상 상자 → 라디오 → Practice</div>',
    '<div class="nm">섹션 8 · 유닛 130 완료 → 다음은 유닛 131 「아파트 방범 시설」 Lesson 1</div>')

rep('<p class="note">14:00 회차에서는 유닛 130 <b>스토리 ‘ハチと瞑想’를 정확도 100%로 완주(+28 XP)</b>하고, 이어 열린 <b>두 번째 Lesson을 15문항 연속 정답으로 완주(+15 XP)</b>해 회차 합계 <b>+43 XP</b>를 더했어요. 스토리 중간에 나온 듣기·문장 완성 문항까지 모두 맞혀 하트는 <b>2/5</b> 그대로예요. 이로써 <b>유닛 130의 Lesson·스토리를 모두 마쳤고</b>, 다음 노드는 <b>보상 상자 → 라디오(나중에 하기) → Practice → 유닛 복습</b>이고 그다음은 유닛 131 「아파트 방범 시설을 설명하기」예요. 14:11 이후 새 레슨 없이 <b>14:19에 마감</b>했어요. 오늘은 주말이라 <b>30분 간격 정시</b>로 돌아요.</p>',
    '<p class="note">14:30 회차에서는 <b>보상 상자를 열어 보석 5개</b>를 받고, 라디오 ‘学校のうさぎたち’는 <b>나중에 하기</b>로 넘겼어요. 이어 <b>유닛 130 Practice</b>를 정확도 100%로 끝내고 <b>유닛 130 유닛 복습</b>을 15문항 연속 정답으로 완주해 <b>유닛 130을 완전히 마쳤어요</b>(회차 +55 XP). 이어 시작한 <b>유닛 131 「아파트 방범 시설을 설명하기」 Lesson 1</b>은 문장 조립에서 조사가 빠진 두 문항을 틀려 하트가 2/5 → 0/5가 되며 완료하지 못했고(보석 450 충전 제안은 거절), 곧바로 <b>하트 연습 16문항을 모두 맞혀 하트 1개를 회복</b>했어요. 14:48 이후 새 레슨 없이 <b>14:51에 마감</b>했어요. 오늘은 주말이라 <b>30분 간격 정시</b>로 돌아요.</p>')

# ── 푸터 ────────────────────────────────────────────────────
rep('<p class="foot">무료 계정 · 하트 2/5 · 보석 18,204개 · 12-05 14:20 기준</p>',
    '<p class="foot">무료 계정 · 하트 1/5 · 보석 18,209개 · 12-05 14:52 기준</p>')

# ── 셋톡 요약 · 올빼미 대사 ───────────────────────────────────
rep('듀오링고 <b>811일 · 6,368 XP</b> 1위 · 유닛 130 스토리·Lesson 완료 · 14시 회차·오피스 반영',
    '듀오링고 <b>811일 · 6,423 XP</b> 1위 · 유닛 130 완료 · 14시 30분 회차·오피스 반영')
rep("'리그 1위 6,368 XP · +600 차!',",
    "'리그 1위 6,423 XP · +655 차!',")
rep("['owl', '811일 연속 스트릭! 리그는 6,368 XP로 1위, 2위와 +600점 차예요 🥇', 42],",
    "['owl', '811일 연속 스트릭! 리그는 6,423 XP로 1위, 2위와 +655점 차예요 🥇', 42],")

for old, new, count in edits:
    if html.count(old) < 1:
        raise SystemExit("NOT FOUND: " + old[:100])
    html = html.replace(old, new, count)

if html == orig:
    raise SystemExit("NO CHANGE")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK updated", len(edits), "edits")
