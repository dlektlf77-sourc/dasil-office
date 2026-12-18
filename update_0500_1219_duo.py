#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 05:00 정기 회차(영어 점프 5회 통과, 05:32 리더보드 확인)
import io
import re

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
miss = []


def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        miss.append(old[:90])
        return False
    s = s.replace(old, new, count)
    return True


# 1) 히어로 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 13,893 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 14,143 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 04:59 확인 <b>토너먼트 2위</b> · 13,893 XP<br>1위 Margo Bog 20,601(<b>-6,708</b>) · 3위 MTD 7,925(<b>+5,968</b>) · 하트 4/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 05:32 확인 <b>토너먼트 2위</b> · 14,143 XP<br>1위 Margo Bog 22,005(<b>-7,862</b>) · 3위 MTD 7,925(<b>+6,218</b>) · 하트 4/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 05:32 확인 <b>토너먼트 2위 · 14,143 XP</b>'
            '(04:59 13,893 → <b>+250</b> = 영어 점프 테스트 5회 통과 250) · '
            '1위와 <b>-7,862</b> · 3위와 <b>+6,218</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>4/5</b> · 영어 점수 <b>128</b>. '
            '05:00 정기 회차로 <b>유닛 176</b>까지 열었고, 다음은 <b>유닛 177</b>(<code>/lesson/unit/1002/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 13,893 XP</span>', '<span>토너먼트 2위 · 14,143 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 04:59 · 토너먼트 2위 13,893 XP · 825일 · 하트 4/5</small>',
    '<small>12.19 05:32 · 토너먼트 2위 14,143 XP · 825일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>04:59 확인 · 13,893 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>05:32 확인 · 14,143 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>13,893 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>14,143 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,601(<b>-6,708</b>) · 3위 MTD 7,925(<b>+5,968</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-7,862</b>) · 3위 MTD 7,925(<b>+6,218</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (04:30 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">04:30 정기 회차(04:31~04:58 학습 · 04:59 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">05:00 정기 회차(05:05~05:31 학습 · 05:32 리더보드 확인): '
            '영어 무료 점프 테스트 <b>5회 통과</b>(+250 XP · 점프 5×50) — <b>유닛 172</b>(<code>/lesson/unit/997/test</code>) · '
            '<b>유닛 173</b>(<code>/lesson/unit/998/test</code>) · <b>유닛 174</b>(<code>/lesson/unit/999/test</code>) · '
            '<b>유닛 175</b>(<code>/lesson/unit/1000/test</code>) · <b>유닛 176</b>(<code>/lesson/unit/1001/test</code>) → 다음은 '
            '<b>유닛 177</b>(<code>/lesson/unit/1002/test</code>). 오답 8회(172에서 1 · 173에서 2 · 174에서 1 · 175에서 2 · 176에서 2) · '
            '보석 결제 0(617 그대로) · 하트 4/5 유지 · <b>825일 연속</b> 유지 · 영어 점수 128 유지 · 점프 뒤 일본어 코스 복귀 확인 · '
            '<b>토너먼트 2위 14,143 XP</b>(13,893 → +250)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('04:30 회차 줄 앵커')

# 8) 상세 노트 추가 (04:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 05:00 정기 회차</b>(05:05~05:31 학습 · 05:32 리더보드 확인) — 토요일 새벽 05시 회차예요. '
          '영어 무료 점프 테스트 <b>5회를 통과</b>해 <b>+250 XP</b>(점프 5×50 · 보너스 없음)를 냈어요. '
          '① <b>유닛 172</b>(<code>/lesson/unit/997/test</code>) → '
          '② <b>유닛 173</b>(<code>/lesson/unit/998/test</code>) → '
          '③ <b>유닛 174</b>(<code>/lesson/unit/999/test</code> · 「Bad Day: Describe car troubles」) → '
          '④ <b>유닛 175</b>(<code>/lesson/unit/1000/test</code> · 「Bad Day: Share a frustrating experience」) → '
          '⑤ <b>유닛 176</b>(<code>/lesson/unit/1001/test</code> · 「Graduation: Congratulate someone\'s success」) 모두 '
          '「고득점하셨습니다! 이 레슨에서 50 XP를 획득했습니다.」·「유닛 176을(를) 잠금 해제했습니다!」 완료 화면까지 가서 통과했고, '
          '다음은 <b>유닛 177</b>(<code>/lesson/unit/1002/test</code> · 「Graduation: Express determination and effort」)예요. '
          '<b><code>/shop</code>·<code>/quests</code>를 직접 확인</b> 결과 웹 상점에는 무료·보석 2배 XP 부스트 상품이 없어 <b>보석 결제 0</b>(617 그대로)으로 진행했어요. '
          '점프 중 오답은 모두 8회 — 172에서 1(«이미 가던 중에 내 바지가 찢어져 있는 걸 봤다»를 «I was already on my way when I noticed my pants were ripped.»로 · 정답 «…when I saw that my pants were torn.») · '
          '173에서 2(«돌에 걸려 넘어져 내 옷에 커피를 쏟았다»를 «…a stone …coffee…»로 · 정답 «I tripped over a rock and spilled my coffee on my clothes.» · '
          '«너한테 그 상자에 걸려 넘어질 거라고 말했잖아!»를 «I told you you were going to…»로 · 정답 «I told you I was going to trip over that box!») · '
          '174에서 1(«내 계기판에 빨간 불이 온통 켜져 있었어!»를 «My dashboard was all lit up with red lights!»로 · 정답 «There were red lights all over my dashboard!») · '
          '175에서 2(«The motor was being ___ by a mechanic.» 정답 «repaired»를 «repairing»으로 · '
          '«내 차가 이상한 소리를 내서 갓길에 차를 세워야 했다»를 «strange noise»로 · 정답 «…a weird noise, so I had to pull over.») · '
          '176에서 2(«My van broke down two days in a row!»를 «연속으로 이틀» 순서로 · 정답 «내 밴이 이틀 연속으로 고장이 났어!» · '
          '«오늘은 모든 일이 죄다 꼬이는 그런 날 중 하나였어.»를 «Today was…»로 · 정답 «It\'s been one of those days when everything goes wrong.»). '
          '«한마디로, 가능한 한 빨리 도착했어.»는 «got there»로 적어 「오타가 있습니다(here→there)」 안내와 함께 정답 처리됐어요. '
          '헤더 하트는 <b>4/5</b>로 유지됐어요. 오늘의 퀘스트는 «50 XP 획득하기»(50/50)·«레슨 3개에서 90% 이상 점수 받기»(3/3) 완료, '
          '«레슨 4개에서 연속 10개 정답 맞히기»는 <b>2/4</b> 그대로였어요. '
          '05:32 리더보드 확인 결과 <b>2위 14,143 XP</b>(04:59 13,893 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(20,601 → +1,404 · <b>-7,862</b>) · '
          '3위 <b>MTD</b> 7,925(<b>+6,218</b> · 그대로) · 4위 <b>Lena Filyanova</b> 5,760(그대로) · 5위 <b>shizuka</b> 3,734 · '
          '6위 조성호 1,915 · 7위 けっけ 1,885 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,648 · 10위 Jenny He 851 · '
          '11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 · 13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 186 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> 유지 · '
          '일본어 코스 복귀 확인(사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0500.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 04:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 04:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 13,893 XP 🦉</div>', '<div class="head-note">2위 · 14,143 XP 🦉</div>')
rep('현재 <b>2위 13,893 XP</b>(1위 Margo Bog 20,601와 <b>-6,708</b>, 3위 MTD 7,925와 <b>+5,968</b>)',
    '현재 <b>2위 14,143 XP</b>(1위 Margo Bog 22,005와 <b>-7,862</b>, 3위 MTD 7,925와 <b>+6,218</b>)')

# 10) 리더보드 표: 1위 Margo / 내 행
rep('            <div class="xp">20,601<small>XP</small></div>',
    '            <div class="xp">22,005<small>XP</small></div>')
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:67%"></i></div>
            </div>
            <div class="xp">13,893<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:64%"></i></div>
            </div>
            <div class="xp">14,143<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 13,893 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 14,143 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 13,893 XP · 1위와 -6,708</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 14,143 XP · 1위와 -7,862</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 13,893 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 14,143 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 13,893 XP · 1위와 6,708 차 🦉'", "'토너먼트 2위 14,143 XP · 1위와 7,862 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 04:59 확인</div>', '<div class="cap">연속 스트릭 · 12-19 05:32 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 유닛 172 점프</b>(<code>/lesson/unit/997/test</code>)</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 유닛 177 점프</b>(<code>/lesson/unit/1002/test</code>)</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 13,893 XP · 825일 · 12-19 04:59 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 14,143 XP · 825일 · 12-19 05:32 기준</p>')

# 17) STATUS_VER
rep("var STATUS_VER = '20261219_0459';", "var STATUS_VER = '20261219_0532';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('14,143:', s.count('14,143'), '| 13,893:', s.count('13,893'))
print('-7,862:', s.count('-7,862'), '| -6,708:', s.count('-6,708'))
print('+6,218:', s.count('+6,218'), '| +5,968:', s.count('+5,968'))
print('1002/test:', s.count('1002/test'), '| 997/test:', s.count('997/test'))
print('05:32:', s.count('05:32'), '| 04:59:', s.count('04:59'))
print('22,005:', s.count('22,005'), '| 20,601:', s.count('20,601'))
