#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-13 18:30 회차(18:47 확인) 동기화: 3위 8,289 XP · 하트 0/5 · 보석 1,169"""
import io

P = "index.html"
s = io.open(P, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    if s.count(old) == 0:
        print("MISS:", old[:70])
        return
    s = s.replace(old, new, count)


# 1) 스냅샷 시각
rep('SNAPSHOT · 12.13 18:17', 'SNAPSHOT · 12.13 18:47')

# 2) 상단 칩
rep('<span class="chip p"><i></i>리그 3위 · 8,264 XP</span>',
    '<span class="chip p"><i></i>리그 3위 · 8,289 XP</span>')

# 3) 리그 스탯 카드
rep('<div class="m">8,264 XP · 4위 +664 · 5위 +1,072<br>하트 1/5 · 보석 1,269 · 819일 연속</div>',
    '<div class="m">8,289 XP · 4위 +689 · 5위 +1,097<br>하트 0/5 · 보석 1,169 · 819일 연속</div>')

# 4) 오늘의 핵심 문단
old_core = s[s.find('🦉 <b>오늘의 핵심</b>'):]
old_core = old_core[:old_core.find('</p>')]
new_core = ('🦉 <b>오늘의 핵심</b> · 저녁 <b>19:00 리그 마감</b>까지 <b>약 12분</b>이에요. 3위 '
            '<b>8,289 XP</b>로 4위 Холерик(7,600)에 <b>+689</b>, 5위 LACRO-POLE(7,192)에 '
            '<b>+1,097</b> 앞서 있어요. 18:30 회차(18:47 확인)에는 <b>무료 하트 연습 1회</b>'
            '(16문항 만점, <b>+5 XP</b>)로 하트를 2/5로 올린 뒤 <b>문제형 레전드 유닛 171</b>에 '
            '들어갔는데, <b>중간 보상 +20 XP</b>를 받은 18/20 문항에서 하트가 0이 되어 완주하지 '
            '못했어요(보석 100 소모). 회차 합계 <b>+25 XP</b>예요. 4위는 16:48 확인 이후 '
            '<b>7,600</b> 그대로라 3위 자리는 안전해요.')
s = s.replace(old_core, new_core)

# 5) kv 카드 / 스트릭 카드
rep('<span>3위 · 8,264 XP</span>', '<span>3위 · 8,289 XP</span>')
rep('<span>819일 연속 · 보석 1,269</span>', '<span>819일 연속 · 보석 1,169</span>')
rep('<div class="cap">연속 스트릭 · 12-13 18:17 확인</div>',
    '<div class="cap">연속 스트릭 · 12-13 18:47 확인</div>')
rep('<span class="chip p"><i></i>하트 1/5</span>', '<span class="chip p"><i></i>하트 0/5</span>')
rep('<span class="chip g"><i></i>보석 1,269</span>', '<span class="chip g"><i></i>보석 1,169</span>')

# 6) 인앱 요약 카드 / 리더보드 행
rep('<span class="desc">819일 연속 · 리그 3위 8,264 XP (-1,756)</span>',
    '<span class="desc">819일 연속 · 리그 3위 8,289 XP (-1,731)</span>')
rep('<div class="xp">8264<small>-1,756</small></div>', '<div class="xp">8289<small>-1,731</small></div>')
rep('<div class="xp">7600<small>+664</small></div>', '<div class="xp">7600<small>+689</small></div>')
rep('<div class="xp">7192<small>+1,072</small></div>', '<div class="xp">7192<small>+1,097</small></div>')
rep('<div class="xp">6432<small>+1,832</small></div>', '<div class="xp">6432<small>+1,857</small></div>')
rep('<div class="xp">5565<small>+2,699</small></div>', '<div class="xp">5565<small>+2,724</small></div>')
rep('<div class="xp">4679<small>+3,585</small></div>', '<div class="xp">4679<small>+3,610</small></div>')

# 7) 상세 note 교체 (18:17 note 자리에 새 note)
old_note = s[s.find('<p class="note">18:17 순위 확인'):]
old_note = old_note[:old_note.find('</p>')]
new_note = ('<p class="note">18:47 순위 확인 <b>다이아몬드 리그 3위 8,289 XP</b>(18:17 8,264 → 18:30 회차 '
            '<b>+25</b>)예요. 하트 1/5에서 <code>/practice</code> <b>무료 하트 연습 1회</b>를 16문항 '
            '만점으로 끝내 하트 2/5(<b>+5 XP</b>)로 올린 뒤 <code>/lesson/unit/171/legendary/1</code> '
            '<b>문제형 레전드</b>에 들어갔어요. 10/20 문항에서 <b>중간 보상 +20 XP</b>를 받았고, '
            '18/20 문항(«아름다운 풍경을 보고 쉬지 않겠어요?»에서 «か»를 빠뜨림)에서 <b>하트 0</b>이 '
            '되어 완주하지 못했어요(보석 100 소모, 완료 +20 XP 미지급). 하트 회복용 연습을 한 번 더 '
            '돌다 지난 오답 복습 구간에서 회차를 마쳤어요. 4위 Холерик 7,600과 <b>+689점</b>, '
            '5위 LACRO-POLE 7,192와 <b>+1,097점</b> 앞서요. 1위 Khao Zeus 10,020(-1,731) · '
            '2위 Keith G10 9,456(-1,167) · 6위 Надя 6,432(+1,857) · 7위 Simon 5,565(+2,724). '
            '보석 <b>1,169</b>(-100) · <b>819일 연속</b> · 하트 <b>0/5</b>, 리그 마감 12-13(일) '
            '19:00까지 <b>약 12분</b>이에요. 하트 리필은 450보석이라 결제하지 않았어요.</p>')
s = s.replace(old_note, new_note)

# 8) 히어로 카드 타임라인 요약
rep('<div class="tm" style="font-size:12px">3위 · 1위 -1,756 · 4위 +664</div>',
    '<div class="tm" style="font-size:12px">3위 · 1위 -1,731 · 4위 +689</div>')

# 9) 푸터
rep('무료 계정 · 하트 1/5 · 보석 1,269개 · 오늘 128 XP(표시값) · 12-13 18:17 기준',
    '무료 계정 · 하트 0/5 · 보석 1,169개 · 오늘 128 XP(표시값) · 12-13 18:47 기준')

# 10) 셋톡 목록 @꿍이 행
rep('<li><b>@꿍이</b> — 18:17 기준 <b>3위 8,264 XP</b> · 4위 +664 · 5위 +1,072 · 하트 1/5 · 보석 1,269 · 819일 · 18:00 회차 문제형 레전드 2회(173 · 172, +80) = +80 XP · 리그 마감 오늘 19:00</li>',
    '<li><b>@꿍이</b> — 18:47 기준 <b>3위 8,289 XP</b> · 4위 +689 · 5위 +1,097 · 하트 0/5 · 보석 1,169 · 819일 · 18:30 회차 연습 1회 + 레전드 171 중간 +20(완주 실패) = +25 XP · 리그 마감 오늘 19:00</li>')

# 11) 올빼미 대사 / 시드 메시지
rep("'리그 3위 8,264 XP · 4위에 +664 앞서요! (18:17 확인분)'",
    "'리그 3위 8,289 XP · 4위에 +689 앞서요! (18:47 확인분)'")
rep("['owl', '819일 연속 스트릭! 리그는 8,264 XP로 3위예요. 4위와 664점 차로 앞서 있어요 🦉', 42],",
    "['owl', '819일 연속 스트릭! 리그는 8,289 XP로 3위예요. 4위와 689점 차로 앞서 있어요 🦉', 42],")

# 12) 상태 버전
rep("var STATUS_VER = '20261213_1817';", "var STATUS_VER = '20261213_1847';")

io.open(P, "w", encoding="utf-8").write(s)
print("done")
