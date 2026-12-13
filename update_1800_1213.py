#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-13 17:30 회차(18:00 확인) 동기화: 3위 8,184 XP · 하트 3/5 · 보석 1,469"""
import io, sys

P = "index.html"
s = io.open(P, encoding="utf-8").read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n == 0:
        print("MISS:", old[:70])
        return
    s = s.replace(old, new, count)

# 1) 상단 칩 / 스냅샷 숫자
rep('<span class="chip p"><i></i>리그 3위 · 8,089 XP</span>',
    '<span class="chip p"><i></i>리그 3위 · 8,184 XP</span>')

# 2) 리그 스탯 카드
rep('<div class="m">8,089 XP · 4위 +489 · 5위 +897<br>하트 1/5 · 보석 1,669 · 819일 연속</div>',
    '<div class="m">8,184 XP · 4위 +584 · 5위 +992<br>하트 3/5 · 보석 1,469 · 819일 연속</div>')

# 3) 오늘의 핵심 문단
old_core = s[s.find('🦉 <b>오늘의 핵심</b>'):]
old_core = old_core[:old_core.find('</p>')]
new_core = ('🦉 <b>오늘의 핵심</b> · 저녁 <b>19:00 리그 마감</b>까지 약 1시간이에요. 3위 '
            '<b>8,184 XP</b>로 4위 Холерик(7,600)에 <b>+584</b>, 5위 LACRO-POLE(7,192)에 '
            '<b>+992</b> 앞서 있어요. 17:30 회차(18:00 확인)에 <b>무료 하트 연습 2회</b>(각 16문항, '
            '<b>+10 XP</b>)로 하트를 3/5까지 회복한 뒤 <b>문제형 레전드 2회</b>(유닛 175 · 174, 각 '
            '<b>+40 XP</b>·보석 100, 174는 <b>오답 0 · 완벽한 레슨</b>)를 완주해 회차 합계 '
            '<b>+95 XP</b>를 더했어요. 4위는 16:48 확인 이후 <b>7,600</b> 그대로라 격차는 '
            '<b>+489 → +584</b>로 더 벌어졌어요.')
s = s.replace(old_core, new_core)

# 4) kv / streak 카드
rep('<span>3위 · 8,089 XP</span>', '<span>3위 · 8,184 XP</span>')
rep('<span>819일 연속 · 보석 1,669</span>', '<span>819일 연속 · 보석 1,469</span>')
rep('<div class="cap">연속 스트릭 · 12-13 15:51 확인</div>',
    '<div class="cap">연속 스트릭 · 12-13 18:00 확인</div>')
rep('<span class="chip p"><i></i>하트 1/5</span>', '<span class="chip p"><i></i>하트 3/5</span>')
rep('<span class="chip g"><i></i>보석 1,669</span>', '<span class="chip g"><i></i>보석 1,469</span>')

# 5) 인앱 요약 카드 / 리더보드 행
rep('<span class="desc">819일 연속 · 리그 3위 8,089 XP (-1,931)</span>',
    '<span class="desc">819일 연속 · 리그 3위 8,184 XP (-1,836)</span>')
rep('<div class="xp">8089<small>-1,931</small></div>', '<div class="xp">8184<small>-1,836</small></div>')
rep('<div class="xp">7600<small>+489</small></div>', '<div class="xp">7600<small>+584</small></div>')
rep('<div class="xp">7192<small>+842</small></div>', '<div class="xp">7192<small>+992</small></div>')
rep('<div class="xp">6091<small>+1,943</small></div>', '<div class="xp">6352<small>+1,832</small></div>')
rep('<div class="xp">5565<small>+2,469</small></div>', '<div class="xp">5565<small>+2,619</small></div>')
rep('<div class="xp">7192<small>+897</small></div>', '<div class="xp">4679<small>+3,505</small></div>')

# 6) 푸터
rep('무료 계정 · 하트 1/5 · 보석 1,669개 · 오늘 128 XP(표시값) · 12-13 17:02 기준',
    '무료 계정 · 하트 3/5 · 보석 1,469개 · 오늘 128 XP(표시값) · 12-13 18:00 기준')

# 7) 올빼미 대사 / 시드 메시지
rep("'리그 3위 8,089 XP · 4위에 +489 앞서요! (17:02 확인분)'",
    "'리그 3위 8,184 XP · 4위에 +584 앞서요! (18:00 확인분)'")
rep("'819일 연속 스트릭! 리그는 8,089 XP로 3위예요. 4위와 489점 차로 앞서 있어요 🦉'",
    "'819일 연속 스트릭! 리그는 8,184 XP로 3위예요. 4위와 584점 차로 앞서 있어요 🦉'")

# 8) 셋톡 요약 @꿍이 줄
rep('<li><b>@꿍이</b> — 17:02 기준 <b>3위 8,089 XP</b> · 4위 +489 · 5위 +897 · 하트 1/5 · 보석 1,669 · 819일 · 17:00 회차(16:30 통합) 무료 연습 1회(+5) + 문제형 레전드 1회(176, +40) = +45 XP · 리그 마감 오늘 19:00</li>',
    '<li><b>@꿍이</b> — 18:00 기준 <b>3위 8,184 XP</b> · 4위 +584 · 5위 +992 · 하트 3/5 · 보석 1,469 · 819일 · 17:30 회차 무료 연습 2회(+10) + 문제형 레전드 2회(175 · 174, +80) = +95 XP · 리그 마감 오늘 19:00</li>')

# 9) 회차 기록 노트 추가 (17:00 노트 앞)
anchor = '<p class="note">12-13 <b>17:00 회차</b>'
new_note = ('<p class="note">12-13 <b>17:30 회차</b>(18:00 확인)는 하트 1/5 · 보석 1,669 · '
            '3위 8,089 XP(4위 +489)에서 시작했어요. <code>/practice</code> 무료 하트 연습을 '
            '<b>2회</b> 16문항씩 끝내 하트를 <b>3/5</b>까지 올리고(<b>+10 XP</b>), URL 직접 진입으로 '
            '<b>문제형 레전드 2회</b>를 완주했어요 — <code>/lesson/unit/175/legendary/1</code>'
            '(«입구와»를 빠뜨려 오답 1, <b>+40 XP</b>·보석 100) · '
            '<code>/lesson/unit/174/legendary/1</code>(20문항 <b>오답 0 · 완벽한 레슨</b>, '
            '<b>+40 XP</b>·보석 100). 회차 합계 <b>+95 XP</b>로 <b>3위 8,184 XP</b>가 됐고, '
            '4위 Холерик은 16:48 확인분 <b>7,600</b>에서 1시간 넘게 움직이지 않아 격차가 '
            '<b>+489 → +584</b>로 벌어졌어요. 5위 LACRO-POLE 7,192(+992) · 6위 Надя '
            '6,352(+1,832) · 1위 Khao Zeus 10,020(-1,836) · 2위 Keith G10 9,456(-1,272). '
            '보석 <b>1,469</b>(레전드 2회분 200) · 하트 <b>3/5</b> · <b>819일 연속</b>, '
            '마감(19:00)까지 <b>약 1시간</b>이에요.</p>\n      ')
if anchor in s:
    s = s.replace(anchor, new_note + anchor, 1)
else:
    print("MISS anchor 17:00 note")

# 10) 상태 버전
rep("var STATUS_VER = '20261213_1702';", "var STATUS_VER = '20261213_1800';")

io.open(P, "w", encoding="utf-8").write(s)
print("done")
