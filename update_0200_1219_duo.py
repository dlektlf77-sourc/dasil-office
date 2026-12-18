#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 02:00 정기 회차(영어 점프 5회 통과, 02:21 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 12,878 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 13,128 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 01:54 확인 <b>토너먼트 2위</b> · 12,878 XP<br>1위 Margo Bog 20,419(<b>-7,541</b>) · 3위 MTD 7,925(<b>+4,953</b>) · 하트 3/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 02:21 확인 <b>토너먼트 2위</b> · 13,128 XP<br>1위 Margo Bog 20,419(<b>-7,291</b>) · 3위 MTD 7,925(<b>+5,203</b>) · 하트 3/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 02:21 확인 <b>토너먼트 2위 · 13,128 XP</b>'
            '(01:54 12,878 → <b>+250</b> = 영어 점프 테스트 5회 통과 5×50) · '
            '1위와 <b>-7,291</b> · 3위와 <b>+5,203</b>예요. 1위 Margo Bog 20,419 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,403 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>3/5</b> · 영어 점수 <b>128</b>. '
            '02:00 정기 회차로 <b>섹션 8 유닛 156</b>까지 열었고, 다음은 <b>유닛 157</b>(<code>/lesson/unit/982/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 12,878 XP</span>', '<span>토너먼트 2위 · 13,128 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 01:54 · 토너먼트 2위 12,878 XP · 825일 · 하트 3/5</small>',
    '<small>12.19 02:21 · 토너먼트 2위 13,128 XP · 825일 · 하트 3/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>01:54 확인 · 12,878 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>02:21 확인 · 13,128 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>12,878 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>13,128 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,419(<b>-7,541</b>) · 3위 MTD 7,925(<b>+4,953</b>) · 4위 Lena Filyanova 5,289 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,419(<b>-7,291</b>) · 3위 MTD 7,925(<b>+5,203</b>) · 4위 Lena Filyanova 5,403 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (01:30 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">01:30 정기 회차(01:30~01:54 학습 · 01:54 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">02:00 정기 회차(02:00~02:21 학습 · 02:21 리더보드 확인): '
            '영어 무료 점프 테스트 <b>5회 통과</b>(+250 XP · 점프 5×50) — 섹션 8 <b>유닛 152</b>(<code>/lesson/unit/977/test</code>) · '
            '<b>유닛 153</b>(<code>/lesson/unit/978/test</code>) · <b>유닛 154</b>(<code>/lesson/unit/979/test</code>) · '
            '<b>유닛 155</b>(<code>/lesson/unit/980/test</code>) · <b>유닛 156</b>(<code>/lesson/unit/981/test</code>) → 다음은 '
            '<b>유닛 157</b>(<code>/lesson/unit/982/test</code>). 오답 4회(154에서 3 · 156에서 1) · 보석 결제 0(617 그대로) · '
            '하트 <b>3/5</b> 유지 · <b>825일 연속</b> 유지 · 영어 점수 128 유지 · 점프 뒤 일본어 코스 복귀 확인 · '
            '<b>토너먼트 2위 13,128 XP</b>(12,878 → +250)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('01:30 회차 줄 앵커')

# 8) 상세 노트 추가 (01:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 02:00 정기 회차</b>(02:00~02:21 학습 · 02:21 리더보드 확인) — 토요일 새벽 02시 회차로, '
          '영어 무료 점프 테스트 <b>5회를 통과</b>해 <b>+250 XP</b>(점프 5×50)를 냈어요. '
          '① <b>유닛 152</b>(<code>/lesson/unit/977/test</code> · History: Highlight important landmarks · 완벽한 레슨) → '
          '② <b>유닛 153</b>(<code>/lesson/unit/978/test</code> · 완벽한 레슨) → '
          '③ <b>유닛 154</b>(<code>/lesson/unit/979/test</code>) → '
          '④ <b>유닛 155</b>(<code>/lesson/unit/980/test</code> · 완벽한 레슨) → '
          '⑤ <b>유닛 156</b>(<code>/lesson/unit/981/test</code> · Mystery: Debate theories about pyramids) 모두 '
          '「고득점하셨습니다! 이 레슨에서 50 XP를 획득했습니다.」·「유닛 156을(를) 잠금 해제했습니다!」 완료 화면까지 가서 통과했고, '
          '다음은 <b>유닛 157</b>(<code>/lesson/unit/982/test</code>)예요. '
          '02:00 시작 시 <code>/learn</code>이 일본어 코스였고, <code>/courses</code>에서 영어로 전환한 뒤 「유닛 152(으)로 건너뜁니다」 링크로 진입했어요. '
          '<b><code>/shop</code>·<code>/quests</code>를 직접 확인</b> 결과 웹 상점에는 보석 2배 XP 부스트 상품이 없어 <b>보석 결제 0</b>(617 그대로)으로 진행했어요. '
          '점프 중 오답 4회(154에서 3 · 156에서 1) — '
          '«그가 그린 초상화들은 그의 최고의 작품으로 평가된다.»(정답 «His portraits are considered his best work.»), '
          '«이 조각품들 얘기를 하고 있어, 저것들 얘기는 아니야.»(정답 «We\'re discussing these sculptures, not those ones.»), '
          '«그 예술가는 노을을 정말 잘 담아냈다!»(정답 «…so well!»), '
          '«모든 공원을 좋아하지만 강변에 있는 공원들은 특히 좋아해요.»(정답 «I love all the parks, especially the ones on the river.»). '
          '헤더 하트는 <b>3/5</b>로 유지됐어요. '
          '오늘의 퀘스트는 «50 XP 획득하기»(50/50)·«레슨 3개에서 90% 이상 점수 받기»(3/3)가 완료 상태이고 «레슨 4개에서 연속 10개 정답 맞히기»는 <b>1/4</b> 그대로였어요. '
          '02:21 리더보드 확인 결과 <b>2위 13,128 XP</b>(01:54 12,878 → <b>+250</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 20,419(<b>-7,291</b> · 그대로) · '
          '3위 <b>MTD</b> 7,925(<b>+5,203</b> · 그대로) · 4위 <b>Lena Filyanova</b> 5,403(5,289 → +114) · 5위 <b>shizuka</b> 3,734 · 6위 조성호 1,915 · '
          '7위 けっけ 1,885 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,648 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>3/5</b> · 영어 점수 <b>128</b> 유지 · '
          '일본어 코스 복귀 확인(사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0200.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 01:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 01:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 12,878 XP 🦉</div>', '<div class="head-note">2위 · 13,128 XP 🦉</div>')
rep('현재 <b>2위 12,878 XP</b>(1위 Margo Bog 20,419와 <b>-7,541</b>, 3위 MTD 7,925와 <b>+4,953</b>)',
    '현재 <b>2위 13,128 XP</b>(1위 Margo Bog 20,419와 <b>-7,291</b>, 3위 MTD 7,925와 <b>+5,203</b>)')

# 10) 리더보드 표: 내 행 / 4위
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">12,878<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:64%"></i></div>
            </div>
            <div class="xp">13,128<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:26%"></i></div>
            </div>
            <div class="xp">5,289<small>XP</small></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:26%"></i></div>
            </div>
            <div class="xp">5,403<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 12,878 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 13,128 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 12,878 XP · 1위와 -7,541</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 13,128 XP · 1위와 -7,291</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 12,878 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 13,128 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 12,878 XP · 1위와 7,541 차 🦉'", "'토너먼트 2위 13,128 XP · 1위와 7,291 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 01:54 확인</div>', '<div class="cap">연속 스트릭 · 12-19 02:21 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 섹션 8 유닛 152 점프</b>(<code>/lesson/unit/977/test</code>)',
    '마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 섹션 8 유닛 157 점프</b>(<code>/lesson/unit/982/test</code>)')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 617개 · 토너먼트 2위 12,878 XP · 825일 · 12-19 01:54 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 617개 · 토너먼트 2위 13,128 XP · 825일 · 12-19 02:21 기준</p>')

# 17) STATUS_VER
rep("var STATUS_VER = '20261219_0154';", "var STATUS_VER = '20261219_0221';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('13,128:', s.count('13,128'), '| 12,878 left:', s.count('12,878'))
print('-7,291:', s.count('-7,291'), '| -7,541 left:', s.count('-7,541'))
print('+5,203:', s.count('+5,203'), '| +4,953 left:', s.count('+4,953'))
print('982/test:', s.count('982/test'), '| 977/test left:', s.count('977/test'))
print('02:21:', s.count('02:21'), '| 01:54 left:', s.count('01:54'))
