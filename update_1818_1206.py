#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 18:00 주말 회차 최종 스냅샷 — 일본어 유닛 134·135·136 점프 테스트 3회 통과(+150 XP) → 7,029 XP · 2위(-1,452) · 18:18 기준"""
import io
import sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 (17:49 → 18:18) ──────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.06 17:49</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.06 18:18</div>')
rep("var STATUS_VER = '20261206_1749';",
    "var STATUS_VER = '20261206_1818';")
rep('<span>5개 방 · 12.06 17:49 기준</span>',
    '<span>5개 방 · 12.06 18:18 기준</span>')

# ── XP·격차 ────────────────────────────────────────────────
rep('<span class="chip p"><i></i>리그 2위 · 6,879 XP</span>',
    '<span class="chip p"><i></i>리그 2위 · 7,029 XP</span>')
rep('<span class="t">🦉 듀오링고 2위 · -1,552 추격 중</span>',
    '<span class="t">🦉 듀오링고 2위 · -1,452 추격 중</span>')
rep('<span class="desc">812일 연속 · 리그 2위 6,879 XP (-1,552)</span>',
    '<span class="desc">812일 연속 · 리그 2위 7,029 XP (-1,452)</span>')

# ── 코스 라벨 ──────────────────────────────────────────────
rep('<span class="chip">일본어</span>',
    '<span class="chip">🇯🇵 일본어</span>')

# ── 리더보드 표 ────────────────────────────────────────────
rep('<div class="xp">8,431<small>XP</small></div>',
    '<div class="xp">8,481<small>XP</small></div>')
rep('<div class="bar"><i style="width:82%"></i></div>',
    '<div class="bar"><i style="width:83%"></i></div>')
rep('<div class="xp">6,879<small>-1,552</small></div>',
    '<div class="xp">7,029<small>-1,452</small></div>')
rep('<div class="bar"><i style="width:71%"></i></div>',
    '<div class="bar"><i style="width:69%"></i></div>')
rep('<div class="tm" style="font-size:12px">2위 · 1위 -1,552 추격</div>',
    '<div class="tm" style="font-size:12px">2위 · 1위 -1,452 추격</div>')

# ── 리더보드 노트 전체 교체 ─────────────────────────────────
i = html.find('<p class="note">17:30 보강 회차 후(17:49 리더보드)')
if i < 0:
    print("MISS leaderboard note")
    sys.exit(1)
j = html.find('</p>', i) + 4
old_note = html[i:j]
new_note = ('<p class="note">18:00 주말 회차 후(18:18 리더보드) 기준 <b>2위 7,029 XP</b> · 1위 jaclin vats(8,481)와 <b>-1,452점</b> 차'
            '(3위 onur 5,833 · 우리보다 +1,196, 4위 Pon5 4,323, 5위 Pieter Bakarbessy 4,268, 6위 kent 4,071, 7위 NAKAYA 3,947, 8위 Benjamin 3,770, 9위 Heather Rodriguez 3,688, 10위 Mochi Đào cute 2k17 3,069)예요. '
            '다실 님의 <b>“점프미션도해”</b> 기준대로 이번 회차는 <b>일본어 점프 테스트 세 개를 연속 통과</b>해 <b>+150 XP</b>(6,879 → 7,029)를 쌓았어요 — '
            '18:01~18:06 <b>유닛 134 점프 테스트(+50 XP)</b>, 18:07~18:13 <b>유닛 135 「방청한 재판에 대해 설명하기」 점프 테스트(+50 XP)</b>, 18:13~18:18 <b>유닛 136 「입시 조언 나누기」 점프 테스트(+50 XP)</b>이고 세 유닛 모두 잠금 해제됐어요. '
            '문항은 재판·재판관·판사·알리바이·지문·증거·변호사·법원·명령·총 어휘 4지선다와 작문(「사이타마에 살고 있다고 했어요」·「사이타마 경찰도 조사하고 있다고 했어」·「이 재판은 사흘이나 계속된 거야」·「머리에서 피가 나는 사람을 봤습니다」 등)이었어요. '
            '점프 테스트는 하트를 쓰지 않아 <b>하트 5/5</b>·보석 <b>18,227</b> 그대로, 스트릭 <b>812일</b>이에요. 체스 PvP(오스카 대결)와 힌트는 쓰지 않았고, 18:20 이후에는 새 테스트를 시작하지 않고 <b>18:19 browser_close</b>로 18:30 회차와 겹치지 않게 정리했어요. '
            '리그 마감 <b>오늘 12-06 일요일 19:00</b>(41분 전)까지 1위 jaclin vats는 17:49 8,431 → 18:18 <b>8,481</b>(+50)로, 격차는 -1,552 → <b>-1,452</b>로 조금 줄었어요. 다음 점프 링크는 <b>유닛 137·138</b>이 열려 있어요.</p>')
rep(old_note, new_note)

# ── 루틴 카드·노트 ─────────────────────────────────────────
rep('<div class="rt"><div class="em">♟️</div><div class="h">체스</div><div class="sp"></div><div class="nm">17:30 보강 회차는 17:34 “점프미션도해” 지시로 일본어 점프 테스트 2회 통과(+100 XP, 유닛 132·133 잠금 해제) · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div></div>',
    '<div class="rt"><div class="em">♟️</div><div class="h">체스</div><div class="sp"></div><div class="nm">18:00 회차는 일본어 점프 테스트 3회 통과(+150 XP, 유닛 134·135·136 잠금 해제) · 오늘의 코스는 🇯🇵 일본어 · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div></div>')

k = html.find('<p class="note">17:30 보강 회차(주말 30분 간격')
if k < 0:
    print("MISS routine note")
    sys.exit(1)
l = html.find('</p>', k) + 4
old_routine = html[k:l]
new_routine = ('<p class="note">18:00 주말 회차(30분 간격)도 <b>“점프미션도해”</b> 기준대로 <b>🇯🇵 일본어</b> 점프 테스트만 연달아 통과했어요 — '
               '18:01~18:06 <b>유닛 134(+50 XP)</b>, 18:07~18:13 <b>유닛 135 「방청한 재판에 대해 설명하기」(+50 XP)</b>, 18:13~18:18 <b>유닛 136 「입시 조언 나누기」(+50 XP)</b>로 합계 <b>+150 XP</b>이고 세 유닛 모두 잠금 해제됐어요. '
               '문항은 4지선다(재판·재판관·판사·알리바이·지문·증거·변호사·법원·명령·총·공정한·정식 등)와 작문(「사이타마에 살고 있다고 했어요」·「사이타마 경찰도 조사하고 있다고 했어」·「이 재판은 사흘이나 계속된 거야」·「큰 의의」·「어제 방송에서 사이타마 뉴스를 봤어」·「머리에서 피가 나는 사람을 봤습니다」·「전문가가 총의 종류를 조사하고 있습니다」 등)이었고, 번호+Enter·키보드 입력으로 풀었어요. '
               '점프 테스트는 하트를 쓰지 않아 <b>하트 5/5</b> 유지, 18:20 이후 새 테스트를 시작하지 않고 <b>18:19에 browser_close</b>해 18:30 회차와 겹치지 않았어요. 체스 PvP·힌트 금지 규칙은 그대로예요.</p>')
rep(old_routine, new_routine)

# ── 푸터 ──────────────────────────────────────────────────
rep('<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.06 17:49 기준</p>',
    '<p class="foot">다실님 전용 · 꿍이 본부<br>2026.12.06 18:18 기준</p>', 3)
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 18,227개 · 12-06 17:49 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 18,227개 · 12-06 18:18 기준</p>')

# ── 셋톡 꿍이 줄 ──────────────────────────────────────────
rep('<li><b>@꿍이</b> — 듀오링고 <b>812일 · 6,879 XP</b> 2위(1위 jaclin vats 8,431, -1,552) · 일본어 점프 테스트 2회 통과(+100 XP, 유닛 132·133 잠금 해제 · 점프 재허용 17:34) · 하트 5/5 · 17:30 보강 회차·오피스 반영</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>812일 · 7,029 XP</b> 2위(1위 jaclin vats 8,481, -1,452) · 일본어 점프 테스트 3회 통과(+150 XP, 유닛 134·135·136 잠금 해제) · 하트 5/5 · 18:00 회차·오피스 반영</li>')

# ── 말풍선·시드 ───────────────────────────────────────────
rep("'리그 2위 6,879 XP · 1위와 -1,552 차!',",
    "'리그 2위 7,029 XP · 1위와 -1,452 차!',")
rep("['owl', '812일 연속 스트릭! 리그는 6,879 XP로 2위, 1위와 -1,552점 차예요 🥈', 42],",
    "['owl', '812일 연속 스트릭! 리그는 7,029 XP로 2위, 1위와 -1,452점 차예요 🥈', 42],")
rep("'1위와 -1,552점 차예요. 방금 일본어 유닛 132 점프 테스트를 통과해서 +50 XP 쌓았어요 🦉',",
    "'1위와 -1,452점 차예요. 방금 일본어 유닛 136 점프 테스트까지 세 개 통과해서 +150 XP 쌓았어요 🦉',")
rep("'🦉 듀오링고 2위 · -1,552 추격 중',",
    "'🦉 듀오링고 2위 · -1,452 추격 중',")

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

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)
print("OK applied", len(edits), "edits")
for probe in ["20261206_1818", "SNAPSHOT · 12.06 18:18", "18:18 기준", "7,029", "-1,452", "+1,196", "유닛 136", "🇯🇵 일본어"]:
    print(probe, html.count(probe))
print("stale 6,879:", html.count("6,879"), "stale 1,552:", html.count("1,552"), "stale 17:49:", html.count("17:49"), "stale 8,431:", html.count("8,431"))
