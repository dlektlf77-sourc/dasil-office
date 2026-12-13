#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-13 19:30 회차 동기화: 토너먼트 5위·150 XP, 하트 1/5·보석 869, 순위표 교체"""
import io
import re

P = "index.html"
s = io.open(P, encoding="utf-8").read()
MISS = []


def rep(old, new, count=1):
    global s
    if s.count(old) == 0:
        MISS.append(old[:70])
        print("MISS:", old[:70])
        return
    s = s.replace(old, new, count)


# 1) 스냅샷 시각
rep('SNAPSHOT · 12.13 20:40', 'SNAPSHOT · 12.13 19:57')

# 2) 오피스 히어로 · 저녁 브리핑 요약
rep('<b>다이아몬드 토너먼트</b> 14위 · 10 XP(12-20 마감) · 하트 0/5 · 보석 1,169 · 819일',
    '<b>다이아몬드 토너먼트</b> 5위 · 150 XP(12-20 마감) · 하트 1/5 · 보석 869 · 819일')
rep('<span>819일 연속 · 보석 1,169</span>', '<span>819일 연속 · 보석 869</span>')

# 3) 듀오링고 탭 칩·헤더
rep('<span class="chip p"><i></i>하트 0/5</span>', '<span class="chip p"><i></i>하트 1/5</span>')
rep('<span class="chip g"><i></i>보석 1,169</span>', '<span class="chip g"><i></i>보석 869</span>')
rep('<div class="head-note">14위 · 10 XP 🦉</div>', '<div class="head-note">5위 · 150 XP 🦉</div>')
rep('현재 <b>14위 10 XP</b>.', '현재 <b>5위 150 XP</b>.')
rep('<div class="tm" style="font-size:12px">토너먼트 14위 · 10 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 5위 · 150 XP</div>')
rep('<p class="foot">무료 계정 · 하트 0/5 · 보석 1,169개 · 오늘 128 XP(표시값) · 12-13 20:40 기준</p>',
    '<p class="foot">무료 계정 · 하트 1/5 · 보석 869개 · 오늘 128 XP(표시값) · 12-13 19:57 기준</p>')

# 4) 오늘의 핵심 문장 갱신
rep('하트가 0/5라 <b>무료 연습으로 하트부터</b> 회복하면 돼요(브라우저 2개 동시 접속은 피하기).',
    '19:30 회차에 <b>무료 연습 3회</b>로 하트를 <b>1/5</b>까지 회복하고 <b>레전드 3회</b>(유닛 170·169·168)를 완주해 토너먼트 <b>5위 · 150 XP</b>가 됐어요(상위 10위 준결승, 6일 남음).')

# 5) 셋톡 요약 줄
rep('새 주간 12-13 19:00~12-20 19:00 토너먼트 <b>14위 10 XP</b>(20:40) · 하트 0/5 · 보석 1,169 · 819일',
    '새 주간 12-13 19:00~12-20 19:00 토너먼트 <b>5위 150 XP</b>(19:57) · 하트 1/5 · 보석 869 · 819일')

# 6) 올빼미 말풍선
rep("'새 주간 0 XP · 하트 0/5라 연습부터 시작해요',", "'토너먼트 5위 150 XP! 레전드 3회 완주했어요 · 하트 1/5',")

# 7) 순위표 교체
rows = [
    ("1", "Lena Filyanova", 100, "571", "XP"),
    ("2", "Kei Kei", 68, "390", "XP"),
    ("3", "shizuka", 63, "360", "XP"),
    ("4", "けっけ", 62, "354", "XP"),
    ("5", "다율", 26, "150", "XP"),
    ("6", "naorion", 11, "63", "XP"),
    ("7", "sumaiya mahdia", 9, "52", "XP"),
    ("8", "Jenny He", 9, "50", "XP"),
    ("9", "Sneha Dey", 9, "50", "XP"),
    ("10", "조성호 · 준결승 마지노선", 7, "40", "XP"),
]
block = ['<div class="lb">']
for rk, name, w, xp, unit in rows:
    cls = "lb-row me" if name == "다율" else "lb-row"
    block.append('          <div class="%s">' % cls)
    block.append('            <div class="rk">%s</div>' % rk)
    block.append('            <div class="who">')
    block.append('              <div class="nm">%s</div>' % name)
    block.append('              <div class="bar"><i style="width:%d%%"></i></div>' % w)
    block.append('            </div>')
    block.append('            <div class="xp">%s<small>%s</small></div>' % (xp, unit))
    block.append('          </div>')
block.append('        </div>')
new_block = "\n".join(block)

pat = re.compile(r'<div class="lb">.*?\n        </div>\n        <p class="note">🆕', re.S)
if pat.search(s):
    s = pat.sub(lambda m: new_block + '\n        <p class="note">🆕', s, count=1)
else:
    MISS.append("leaderboard table")
    print("MISS: leaderboard table")

# 8) 새 회차 메모 추가 (🆕 노트 앞)
new_note = ('        <p class="note">🆕 <b>19:30 회차</b>(19:57 확인) — 토너먼트 <b>14위 10 XP → 5위 150 XP</b>로 올랐어요. 하트 0/5에서 <code>/practice</code> <b>무료 연습 3회</b>를 완주해 하트 <b>1/5</b>까지 회복(<b>+15 XP</b>)하고, URL 직접 진입으로 <b>문제형 레전드 3회</b>를 모두 완주했어요 — '
            '<code>/lesson/unit/170/legendary/1</code>(20문항 <b>오답 0 · 완벽한 레슨</b>, <b>+40 XP</b>) · <code>/lesson/unit/169/legendary/1</code>(중간 +20 → 완주 +20, <b>+40 XP</b>) · <code>/lesson/unit/168/legendary/1</code>(중간 +20 → 완주 +20, <b>+40 XP</b>). 보석은 레전드 3회분 <b>300개</b>만 사용했고 <b>450보석 하트 리필은 쓰지 않았어요</b>. '
            '함정 확인: «べんりじゃなくなりました»는 «편의점이 문을 닫은 뒤로 <b>불편해졌습니다</b>»(«근처에» 타일을 넣으면 오답, 2회 연속 실수) · «본가»는 <b>実家</b>(本社 아님) · «이 근처»는 この<b>あたり</b>. '
            '현재 5위(6위 naorion 63과 <b>+87</b>)로 상위 10위 준결승권이고, 4위 けっけ 354까지 <b>+204</b> · 1위 Lena 571까지 <b>+421</b>이에요. 하트 <b>1/5</b> · 보석 <b>869</b> · <b>819일 연속</b>.</p>\n')
rep('        <p class="note">🆕 12-13 19:00~ <b>다이아몬드 토너먼트</b> 첫 진입',
    new_note + '        <p class="note">🆕 12-13 19:00~ <b>다이아몬드 토너먼트</b> 첫 진입')

# 9) STATUS_VER
rep("var STATUS_VER = '20261213_2040';", "var STATUS_VER = '20261213_1957';")

io.open(P, "w", encoding="utf-8").write(s)
print("done · miss:", len(MISS))
