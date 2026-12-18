#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 01:00 정기 회차(영어 점프 5회 통과, 01:27 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 12,363 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 12,613 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 00:57 확인 <b>토너먼트 2위</b> · 12,363 XP<br>1위 Margo Bog 20,419(<b>-8,056</b>) · 3위 MTD 7,925(<b>+4,438</b>) · 하트 3/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 01:27 확인 <b>토너먼트 2위</b> · 12,613 XP<br>1위 Margo Bog 20,419(<b>-7,806</b>) · 3위 MTD 7,925(<b>+4,688</b>) · 하트 3/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 01:27 확인 <b>토너먼트 2위 · 12,613 XP</b>'
            '(00:57 12,363 → <b>+250</b> = 영어 점프 테스트 5회 통과) · '
            '1위와 <b>-7,806</b> · 3위와 <b>+4,688</b>예요. 1위 Margo Bog 20,419 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,289 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>3/5</b> · 영어 점수 <b>127</b>. '
            '01:00 정기 회차로 <b>섹션 8 유닛 146</b>까지 열었고, 다음은 <b>유닛 147</b>(<code>/lesson/unit/972/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 12,363 XP</span>', '<span>토너먼트 2위 · 12,613 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 00:57 · 토너먼트 2위 12,363 XP · 825일 · 하트 3/5</small>',
    '<small>12.19 01:27 · 토너먼트 2위 12,613 XP · 825일 · 하트 3/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>00:57 확인 · 12,363 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>01:27 확인 · 12,613 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>12,363 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>12,613 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,419(<b>-8,056</b>) · 3위 MTD 7,925(<b>+4,438</b>) · 4위 Lena Filyanova 5,289 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,419(<b>-7,806</b>) · 3위 MTD 7,925(<b>+4,688</b>) · 4위 Lena Filyanova 5,289 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (00:30 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">00:30 정기 회차(00:30~00:57 학습 · 00:57 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">01:00 정기 회차(01:00~01:27 학습 · 01:27 리더보드 확인): '
            '영어 무료 점프 테스트 <b>5회 통과</b>(+250 XP) — 섹션 8 <b>유닛 142</b>(<code>/lesson/unit/967/test</code>) · '
            '<b>유닛 143</b>(<code>/lesson/unit/968/test</code>) · <b>유닛 144</b>(<code>/lesson/unit/969/test</code>) · '
            '<b>유닛 145</b>(<code>/lesson/unit/970/test</code>) · <b>유닛 146</b>(<code>/lesson/unit/971/test</code>) → 다음은 '
            '<b>유닛 147</b>(<code>/lesson/unit/972/test</code>). 보너스 없이 <b>+250 XP</b> · 오답 11회 · 보석 결제 0(617 그대로) · '
            '하트 <b>3/5</b> 유지 · <b>825일 연속</b> 유지 · 점프 뒤 일본어 코스 복귀 확인 · <b>토너먼트 2위 12,613 XP</b>(12,363 → +250)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('00:30 회차 줄 앵커')

# 8) 상세 노트 추가 (00:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 01:00 정기 회차</b>(01:00~01:27 학습 · 01:27 리더보드 확인) — 토요일 새벽 01시 회차로, '
          '영어 무료 점프 테스트 <b>5회를 통과</b>해 <b>+250 XP</b>(각 +50 · 콤보·퀘스트 보너스 없음)를 냈어요. '
          '① <b>유닛 142</b>(<code>/lesson/unit/967/test</code> · Outdoors: Talk about necessary gear) → '
          '② <b>유닛 143</b>(<code>/lesson/unit/968/test</code>) → ③ <b>유닛 144</b>(<code>/lesson/unit/969/test</code> · Outdoors: Share opinions about hiking) → '
          '④ <b>유닛 145</b>(<code>/lesson/unit/970/test</code> · Outdoors: Talk about outdoor plans) → '
          '⑤ <b>유닛 146</b>(<code>/lesson/unit/971/test</code> · Olympics: Describe athlete achievements) 모두 '
          '「고득점하셨습니다! 이 레슨에서 50 XP를 획득했습니다.」·「유닛 146을(를) 잠금 해제했습니다!」 완료 화면까지 가서 통과했고, '
          '다음은 <b>유닛 147</b>(<code>/lesson/unit/972/test</code> · Olympics: Predict who will win medals)예요. '
          '01:00 시작 시 <code>/learn</code>이 일본어 코스였고, <code>/courses</code>에서 영어로 전환한 뒤 「유닛 142(으)로 건너뜁니다」 링크로 진입했어요. '
          '<b><code>/shop</code>·<code>/quests</code>를 직접 확인</b> 결과 웹 상점에는 보석 2배 XP 부스트 상품이 없어 <b>보석 결제 0</b>(617 그대로)으로 진행했어요. '
          '점프 중 오답 11회(142에서 1 · 143에서 2 · 144에서 3 · 145에서 3 · 146에서 2) — '
          '«Well, how about Julia driving instead of Kevin?»(정답 «Um, how about we let Julia drive instead of Kevin?»), '
          '«Bring lots of food as long as it\'s not too heavy.»(띄어쓰기 표시로 오답), '
          '«We don\'t have the right equipment for hiking.»(정답 «I don\'t have the right gear to go hiking.»), '
          '«Emma is coming too, and Julia says she\'ll try that.»(정답 «Emma is coming along, and Julia says she\'ll try to.»), '
          '«You should be careful in these conditions.»(영작 오답), '
          '«Okay, we can rent a car as long as I don\'t have to drive.»(정답 «so long as» 문장), '
          '«아직 해가 있는 동안»(단어 «떠» 누락 · 정답 «해가 아직 떠 있는 동안»), '
          '«It\'s too complicated to get there by bus, right?»(정답 «It\'d be too complicated…»), '
          '«There won\'t be much sunlight at eight in the evening.»(정답 «There won\'t be much daylight at 8 p.m.»), '
          '«I should be careful of leopards!»(오타 표시로 오답), '
          '«Have I ever told you about my strange fear of leopards?»(정답 «Have I mentioned my weird fear of leopards?») — '
          '헤더 하트는 <b>3/5</b>로 유지됐어요. '
          '오늘의 퀘스트는 «50 XP 획득하기»·«레슨 3개에서 90% 이상 점수 받기»가 완료 상태이고 «레슨 4개에서 연속 10개 정답 맞히기»는 0/4 그대로예요. '
          '01:27 리더보드 확인 결과 <b>2위 12,613 XP</b>(00:57 12,363 → <b>+250</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 20,419(<b>-7,806</b> · 그대로) · '
          '3위 <b>MTD</b> 7,925(<b>+4,688</b> · 그대로) · 4위 <b>Lena Filyanova</b> 5,289 · 5위 <b>shizuka</b> 3,734 · 6위 조성호 1,915 · '
          '7위 けっけ 1,885 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,543 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>3/5</b> · 영어 점수 <b>127</b> · '
          '일본어 코스 복귀 확인(사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0100.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 00:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 00:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 12,363 XP 🦉</div>', '<div class="head-note">2위 · 12,613 XP 🦉</div>')
rep('현재 <b>2위 12,363 XP</b>(1위 Margo Bog 20,419와 <b>-8,056</b>, 3위 MTD 7,925와 <b>+4,438</b>)',
    '현재 <b>2위 12,613 XP</b>(1위 Margo Bog 20,419와 <b>-7,806</b>, 3위 MTD 7,925와 <b>+4,688</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:60%"></i></div>
            </div>
            <div class="xp">12,363<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:62%"></i></div>
            </div>
            <div class="xp">12,613<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 12,363 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 12,613 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 12,363 XP · 1위와 -8,056</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 12,613 XP · 1위와 -7,806</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 12,363 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 12,613 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 12,363 XP · 1위와 8,056 차 🦉'", "'토너먼트 2위 12,613 XP · 1위와 7,806 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 00:57 확인</div>', '<div class="cap">연속 스트릭 · 12-19 01:27 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<b>다음은 섹션 8 유닛 142 점프</b>(<code>/lesson/unit/967/test</code>)',
    '<b>다음은 섹션 8 유닛 147 점프</b>(<code>/lesson/unit/972/test</code>)')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 617개 · 토너먼트 2위 12,363 XP · 825일 · 12-19 00:57 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 617개 · 토너먼트 2위 12,613 XP · 825일 · 12-19 01:27 기준</p>')

# 17) STATUS_VER
rep("var STATUS_VER = '20261219_0057';", "var STATUS_VER = '20261219_0127';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('12,613:', s.count('12,613'), '| 12,363 left:', s.count('12,363'))
print('-7,806:', s.count('-7,806'), '| -8,056 left:', s.count('-8,056'))
print('+4,688:', s.count('+4,688'), '| +4,438 left:', s.count('+4,438'))
print('972/test:', s.count('972/test'), '| 967/test left:', s.count('967/test'))
print('00:57 left:', s.count('00:57'), '| 01:27:', s.count('01:27'))
