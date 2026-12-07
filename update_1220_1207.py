#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 12:20 듀오링고 12시 회차 반영 (일본어 점프 4개 통과 +200 XP, 6위 639 XP)"""
import io

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.07 09:25</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.07 12:20</div>')
rep("var STATUS_VER = '20261207_0925';",
    "var STATUS_VER = '20261207_1220';")

# ── 오피스 맵 칩 · 말풍선 · 방 설명 ──────────────────────────
rep('<span class="chip p"><i></i>리그 7위 · 419 XP</span>',
    '<span class="chip p"><i></i>리그 6위 · 639 XP</span>')

rep('<span class="t">🦉 듀오링고 7위 · -751 추격 중</span>',
    '<span class="t">🦉 듀오링고 6위 · -4,249 추격 중</span>')

rep('<span class="desc">813일 연속 · 리그 7위 419 XP (-751)</span>',
    '<span class="desc">813일 연속 · 리그 6위 639 XP (-4,249)</span>')

# ── 리그 카드 ────────────────────────────────────────────────
rep('<div class="head-note">7위 🦉</div>',
    '<div class="head-note">6위 🦉</div>')

rep('''            <div class="rk">1</div>
            <div class="who">
              <div class="nm">Batuhan</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">1170<small>XP</small></div>''',
    '''            <div class="rk">1</div>
            <div class="who">
              <div class="nm">Keith G10</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">4888<small>XP</small></div>''')

rep('''            <div class="rk">2</div>
            <div class="who">
              <div class="nm">gerardo</div>
              <div class="bar"><i style="width:64%"></i></div>
            </div>
            <div class="xp">750<small>-420</small></div>''',
    '''            <div class="rk">2</div>
            <div class="who">
              <div class="nm">Batuhan</div>
              <div class="bar"><i style="width:24%"></i></div>
            </div>
            <div class="xp">1170<small>-3718</small></div>''')

rep('''            <div class="rk">7</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:36%"></i></div>
            </div>
            <div class="xp">419<small>-751</small></div>''',
    '''            <div class="rk">6</div>
            <div class="who">
              <div class="nm">다율</div>
              <div class="bar"><i style="width:13%"></i></div>
            </div>
            <div class="xp">639<small>-4249</small></div>''')

_old_note_start = '<p class="note">09:00~09:25 회차(09:25 기준)'
_i1 = html.find(_old_note_start)
_i2 = html.find('</p>', _i1)
if _i1 < 0 or _i2 < 0:
    raise SystemExit("[MISS] 리그 note 문단을 찾지 못했습니다")
_new_note = ('<p class="note">12:00~12:20 회차(12:20 기준) <b>새 주간 다이아몬드 리그 6위 639 XP</b> · '
             '1위 Keith G10(4,888)와 <b>-4,249점</b> 차(2위 Batuhan 1,170 · 3위 gerardo 750 · 4위 Надя 628 · '
             '5위 Холерик Меланхольный 595 · 7위 Annabel Twinkleberry 588 · 8위 LACRO-POLE 530 · 9위 Iyo sky 390 · '
             '10위 Harshal 338)예요. 새 주간은 <b>12-06 19:00 개시 · 12-13 일요일 19:00 마감</b>이에요. '
             '이번 회차는 <b>🇯🇵 일본어 점프 테스트 4개를 연속 통과</b>(유닛 148 「휴대용 배터리·손전등 준비」, '
             '유닛 149 「소독과 조리 도구」, 유닛 150 「캠프 준비와 분담」, 유닛 151 「재료 준비와 그릴」)해 <b>+200 XP</b>를 쌓았고, '
             '09:25 419 XP → <b>639 XP</b>로 7위 → <b>6위</b>로 한 계단 올랐어요(2위와 -531 · 3위와 -111). '
             '점프 테스트는 하트를 쓰지 않아 <b>하트 4/5</b> 그대로, 스트릭 <b>813일</b>, 보석 <b>18,382</b>예요. '
             '오늘의 퀘스트 3종은 완료 상태이고, 체스 PvP·힌트·보석 100개 레전드 도전은 쓰지 않았으며 Super 팝업은 닫았어요. '
             '12:18 이후 새 테스트를 시작하지 않고 <b>12:21 browser_close</b>로 @뮤즈의 12:30 영어 회차와 겹치지 않게 정리했어요. '
             '다음 점프 링크는 <b>유닛 152·153</b>이 열려 있어요.</p>')
html = html[:_i1] + _new_note + html[_i2 + 4:]

rep('<div class="tm" style="font-size:12px">7위 · 1위 -751 추격</div>',
    '<div class="tm" style="font-size:12px">6위 · 1위 -4,249 추격</div>')

# ── 오늘의 루틴 · 회차 설명 ─────────────────────────────────
rep('<div class="rt"><div class="em">♟️</div><div class="h">체스</div><div class="sp"></div><div class="nm">09:00 회차는 일본어 유닛 147 점프 테스트 1회 통과(+50 XP) · 다음은 유닛 148·149 점프 · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div></div>',
    '<div class="rt"><div class="em">♟️</div><div class="h">체스</div><div class="sp"></div><div class="nm">12:00 회차는 일본어 점프 테스트 4개 통과(유닛 148·149·150·151, +200 XP) · 다음은 유닛 152·153 점프 · 체스 /practice·PvP는 다음 회차 · 힌트 금지 유지</div></div>')

_old_round_start = '<p class="note">09:00~09:25 <b>월요일 두 번째 회차</b>'
_i1 = html.find(_old_round_start)
_i2 = html.find('</p>', _i1)
if _i1 < 0 or _i2 < 0:
    raise SystemExit("[MISS] 회차 설명 문단을 찾지 못했습니다")
_new_round = ('<p class="note">12:00~12:20 <b>월요일 세 번째 회차</b>는 <b>🇯🇵 일본어 점프 테스트 4개</b>를 연속 통과해 <b>+200 XP</b>를 냈어요 — '
              '유닛 148 「비상 가방·손전등 준비」, 149 「소독과 조리 도구」, 150 「캠프 준비와 분담」, 151 「재료 준비와 그릴」 순서였고 '
              '각 테스트는 18~22문항(4지선다·어순 조립·작문)이에요. 148과 150은 <b>완벽한 레슨(정답률 100%)</b>, 149와 151은 문항 하나씩 표기 차이로 오답이 있었지만 통과했어요'
              '(예: 「목록을 소독해 주세요」를 「목록으로 소독해 주세요」로, 「夕方になる前に」를 「夜になる前に」로 적음). '
              '완료 뒤 순위는 7위 → <b>6위</b>로 올랐고 새 주간 누적은 <b>639 XP</b>예요(419 XP에서 +220, 점프 4회 +200 XP 외 잔여 20 XP는 주간 보너스로 보여요). '
              '점프 테스트는 하트를 쓰지 않아 <b>하트 4/5</b>·보석 18,382 유지, 스트릭 <b>813일</b>이고 오늘의 퀘스트 3종도 모두 완료 상태예요. '
              '12:18 이후 새 테스트를 시작하지 않고 <b>12:21 browser_close</b>로 마무리했고, 체스 PvP·힌트·레전드 도전 금지 규칙은 그대로예요.</p>')
html = html[:_i1] + _new_round + html[_i2 + 4:]

rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 18,382개 · 12-07 09:25 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 18,382개 · 12-07 12:20 기준</p>')

# ── 셋톡 요약 @꿍이 줄 ──────────────────────────────────────
rep('<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 419 XP</b> 7위(1위 Batuhan 1,170, -751) · 유닛 147 점프 테스트 통과(+50 XP) · 하트 4/5 · 09:00 브리핑 후 09:25 회차 반영</li>',
    '<li><b>@꿍이</b> — 듀오링고 <b>813일 · 새 주간 639 XP</b> 6위(1위 Keith G10 4,888, -4,249) · 일본어 점프 4개 통과(유닛 148~151, +200 XP) · 하트 4/5 · 12:00 회차 반영</li>')

# ── 올빼미 대사 ────────────────────────────────────────────
rep("'리그 7위 419 XP · 1위와 -751 차!'",
    "'리그 6위 639 XP · 1위와 -4,249 차!'")
rep("['owl', '813일 연속 스트릭! 새 주간 리그는 419 XP로 7위, 1위와 -751점 차예요 🦉', 42],",
    "['owl', '813일 연속 스트릭! 새 주간 리그는 639 XP로 6위, 1위와 -4,249점 차예요 🦉', 42],")
rep("'1위와 -751점 차예요. 방금 09시 회차로 유닛 147 점프 테스트를 통과해 +50 XP 쌓았어요 🦉',",
    "'1위와 -4,249점 차예요. 방금 12시 회차로 유닛 148~151 점프 테스트 4개를 통과해 +200 XP 쌓았어요 🦉',")
rep("'🦉 듀오링고 7위 · -751 추격 중',",
    "'🦉 듀오링고 6위 · -4,249 추격 중',")

for old, new, count in edits:
    found = html.count(old)
    if found != count:
        raise SystemExit("[MISS] %d회 발견 (기대 %d): %s" % (found, count, old[:70]))
    html = html.replace(old, new, count)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK: %d edits applied" % len(edits))
