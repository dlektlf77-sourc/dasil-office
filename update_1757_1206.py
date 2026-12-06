#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 17:30 보강 회차 스냅샷 반영 — 일본어 유닛 132 점프 테스트 통과(+50 XP) → 6,829 XP · 2위(-1,602)"""
import io
import sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.06 16:17</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.06 17:57</div>')
rep("var STATUS_VER = '20261206_1617';",
    "var STATUS_VER = '20261206_1757';")

# ── 방 목록 시각 ─────────────────────────────────────────────
rep('<span>5개 방 · 12.06 16:17 기준</span>',
    '<span>5개 방 · 12.06 17:57 기준</span>')

# ── 히어로 칩 · 요약 줄 ─────────────────────────────────────
rep('<span class="chip p"><i></i>리그 2위 · 6,779 XP</span>',
    '<span class="chip p"><i></i>리그 2위 · 6,829 XP</span>')
rep('<span class="desc">812일 연속 · 리그 2위 6,779 XP (-1,442)</span>',
    '<span class="desc">812일 연속 · 리그 2위 6,829 XP (-1,602)</span>')

# ── 리그 카드 ───────────────────────────────────────────────
rep('<div class="xp">6,779<small>-1,442</small></div>',
    '<div class="xp">6,829<small>-1,602</small></div>')
rep('<div class="tm" style="font-size:12px">2위 · 1위 -1,442 추격</div>',
    '<div class="tm" style="font-size:12px">2위 · 1위 -1,602 추격</div>')

# ── 리더보드 노트 (전체 교체) ────────────────────────────────
old_note_start = '<p class="note">16:00 회차 후(16:17 리더보드) 기준'
i = html.find(old_note_start)
if i < 0:
    print("MISS leaderboard note start")
    sys.exit(1)
j = html.find('</p>', i) + 4
old_note = html[i:j]
new_note = ('<p class="note">17:30 보강 회차 후(17:57 리더보드) 기준 <b>2위 6,829 XP</b> · 1위 jaclin vats(8,431)와 <b>-1,602점</b> 차'
            '(3위 onur 5,833 · 우리보다 +996, 4위 Pon5 4,323, 5위 Pieter Bakarbessy 4,268, 6위 kent 4,071, 7위 NAKAYA 3,947, 8위 Benjamin 3,770, 9위 Heather Rodriguez 3,688, 10위 Mochi Đào cute 2k17 3,069)예요. '
            '17:34 다실 님의 <b>“점프미션도해”</b> 지시로 점프 테스트 금지가 해제돼, 17:30 보강 회차는 <b>일본어 유닛 132 점프 테스트</b>를 통과해 <b>+50 XP</b>(6,779 → 6,829)를 쌓고 <b>유닛 132를 잠금 해제</b>했어요. '
            '문항은 「방범(防犯)」·「감시 카메라(監視カメラ)」·「장점(長所)」 어휘 고르기, 「현관문도 개조해서 새로워졌어」·「CCTV 덕분에 예전보다 더 안심돼」·「현관 리모델링」·「이 아파트는 CCTV가 새로 교체됐어」·「이번 리모델링은 방범 대책이 중심이었어」 작문이었고, '
            '점프 테스트는 하트를 쓰지 않아 <b>하트 5/5</b>·보석 <b>18,227</b> 그대로, 스트릭 <b>812일</b>이에요. 체스 PvP(오스카 대결)와 힌트는 계속 쓰지 않았고 <b>17:58 browser_close</b>로 18:00 회차와 겹치지 않게 정리했어요. '
            '리그 마감 <b>오늘 12-06 일요일 19:00</b>(약 1시간)까지 1위 jaclin vats는 16:17 8,221 → 17:57 <b>8,431</b>(+210)로 올라 격차는 -1,442 → <b>-1,602</b>로 벌어졌어요.</p>')
rep(old_note, new_note)

# ── 오늘의 루틴 (♟️ 체스 라벨 유지 + 이번 회차는 일본어 점프) ──
rep('<div class="rt"><div class="em">♟️</div><div class="h">체스</div><div class="sp"></div><div class="nm">체스 /practice 세 세트 100% 완주(+30 XP, 16:00 회차) · 힌트 켠 세트는 0 XP · 남은 노드는 PvP(제외)</div></div>',
    '<div class="rt"><div class="em">♟️</div><div class="h">체스</div><div class="sp"></div><div class="nm">17:30 보강 회차는 17:34 “점프미션도해” 지시로 일본어 유닛 132 점프 테스트 통과(+50 XP, 유닛 132 잠금 해제) · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div></div>')

k = html.find('<p class="note">16:00 회차(주말 30분 간격)는')
if k < 0:
    print("MISS routine note")
    sys.exit(1)
l = html.find('</p>', k) + 4
old_routine = html[k:l]
new_routine = ('<p class="note">17:30 보강 회차(주말 30분 간격, 16:13~17:32 크레딧 공백 보완)는 17:34 다실 님의 <b>“점프미션도해”</b> 지시로 바뀐 기준을 적용했어요. '
               '체스 /practice 세트를 1문항 시작한 시점에 일본어로 전환해 <b>유닛 132 점프 테스트</b>를 12문항 풀어 <b>통과(+50 XP)</b>하고 <b>유닛 132를 잠금 해제</b>했어요. '
               '어휘는 방범·감시 카메라·장점, 작문은 「현관문도 개조해서 새로워졌어」·「CCTV 덕분에 예전보다 더 안심돼」·「현관 리모델링」·「이 아파트는 CCTV가 새로 교체됐어」·「이번 리모델링은 방범 대책이 중심이었어」였고, '
               '4지선다는 번호+Enter, 작문은 타일을 순서대로 눌러 풀었어요. 점프 테스트는 하트를 쓰지 않아 <b>하트 5/5</b> 유지, <b>17:58에 browser_close</b>해 18:00 회차와 겹치지 않았어요. '
               '체스 PvP·힌트 금지 규칙은 그대로예요.</p>')
rep(old_routine, new_routine)

# ── 푸터 시각 ───────────────────────────────────────────────
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.06 16:17 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.06 17:57 기준</p>', 3)
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,227개 · 12-06 16:17 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,227개 · 12-06 17:57 기준</p>')

# ── 셋톡 요약 (꿍이 줄) ─────────────────────────────────────
rep('<li><b>@꿍이</b> — 듀오링고 <b>812일 · 6,779 XP</b> 2위(1위 jaclin vats 8,221, -1,442) · 체스 /practice 3세트 100% 완주(+30 XP) · 하트 5/5 · 16:00 회차·오피스 반영</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>812일 · 6,829 XP</b> 2위(1위 jaclin vats 8,431, -1,602) · 일본어 유닛 132 점프 테스트 통과(+50 XP, 점프 재허용 17:34) · 하트 5/5 · 17:30 보강 회차·오피스 반영</li>')

# ── 말풍선·시드 메시지 ──────────────────────────────────────
rep("'리그 2위 6,779 XP · 1위와 -1,442 차!',",
    "'리그 2위 6,829 XP · 1위와 -1,602 차!',")
rep("['owl', '812일 연속 스트릭! 리그는 6,779 XP로 2위, 1위와 -1,442점 차예요 🥈', 42],",
    "['owl', '812일 연속 스트릭! 리그는 6,829 XP로 2위, 1위와 -1,602점 차예요 🥈', 42],")

# ── 적용 ────────────────────────────────────────────────────
fail = 0
for old, new, count in edits:
    n = html.count(old)
    if n != count:
        print("MISS(%d/%d): %s" % (n, count, old[:70]))
        fail += 1
        continue
    html = html.replace(old, new)
if fail:
    sys.exit(1)

# 남은 옛 수치 정리
html = html.replace("6,779", "6,829").replace("1,442", "1,602")
html = html.replace("8,221", "8,431").replace("4,056", "4,071")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK applied", len(edits), "edits")
for probe in ["20261206_1757", "SNAPSHOT · 12.06 17:57", "17:57 기준", "♟️", "6,829", "1,602", "8,431"]:
    print(probe, html.count(probe))
print("stale 6,779:", html.count("6,779"), "stale 20261206_1617:", html.count("20261206_1617"),
      "stale 1,442:", html.count("1,442"))
