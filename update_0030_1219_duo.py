#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 00:30 정기 회차(영어 점프 5회 통과, 00:57 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 12,113 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 12,363 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 00:25 확인 <b>토너먼트 2위</b> · 12,113 XP<br>1위 Margo Bog 20,419(<b>-8,306</b>) · 3위 MTD 7,925(<b>+4,188</b>) · 하트 3/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 00:57 확인 <b>토너먼트 2위</b> · 12,363 XP<br>1위 Margo Bog 20,419(<b>-8,056</b>) · 3위 MTD 7,925(<b>+4,438</b>) · 하트 3/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 00:57 확인 <b>토너먼트 2위 · 12,363 XP</b>'
            '(00:25 12,113 → <b>+250</b> = 영어 점프 테스트 5회 통과) · '
            '1위와 <b>-8,056</b> · 3위와 <b>+4,438</b>예요. 1위 Margo Bog 20,419 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,289 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>3/5</b> · 영어 점수 <b>127</b>. '
            '00:30 정기 회차로 <b>섹션 8 유닛 141</b>까지 열었고, 다음은 <b>유닛 142</b>(<code>/lesson/unit/967/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 12,113 XP</span>', '<span>토너먼트 2위 · 12,363 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 00:25 · 토너먼트 2위 12,113 XP · 825일 · 하트 3/5</small>',
    '<small>12.19 00:57 · 토너먼트 2위 12,363 XP · 825일 · 하트 3/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>00:25 확인 · 12,113 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>00:57 확인 · 12,363 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>12,113 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>12,363 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,419(<b>-8,306</b>) · 3위 MTD 7,925(<b>+4,188</b>) · 4위 Lena Filyanova 5,289 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,419(<b>-8,056</b>) · 3위 MTD 7,925(<b>+4,438</b>) · 4위 Lena Filyanova 5,289 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (00:00 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">00:00 정기 회차(00:00~00:25 학습 · 00:25 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">00:30 정기 회차(00:30~00:57 학습 · 00:57 리더보드 확인): '
            '영어 무료 점프 테스트 <b>5회 통과</b>(+250 XP) — 섹션 8 <b>유닛 137</b>(<code>/lesson/unit/962/test</code>) · '
            '<b>유닛 138</b>(<code>/lesson/unit/963/test</code>) · <b>유닛 139</b>(<code>/lesson/unit/964/test</code>) · '
            '<b>유닛 140</b>(<code>/lesson/unit/965/test</code>) · <b>유닛 141</b>(<code>/lesson/unit/966/test</code>) → 다음은 '
            '<b>유닛 142</b>(<code>/lesson/unit/967/test</code>). 보너스 없이 <b>+250 XP</b> · 오답 8회 · 보석 결제 0(617 그대로) · '
            '하트 <b>3/5</b> 유지 · <b>825일 연속</b> 유지 · 점프 뒤 일본어 코스 복귀 확인 · <b>토너먼트 2위 12,363 XP</b>(12,113 → +250)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('00:00 회차 줄 앵커')

# 8) 상세 노트 추가 (00:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 00:30 정기 회차</b>(00:30~00:57 학습 · 00:57 리더보드 확인) — 토요일 새벽 회차로, '
          '영어 무료 점프 테스트 <b>5회를 통과</b>해 <b>+250 XP</b>(각 +50 · 콤보·퀘스트 보너스 없음)를 냈어요. '
          '① <b>유닛 137</b>(<code>/lesson/unit/962/test</code>) → ② <b>유닛 138</b>(<code>/lesson/unit/963/test</code>) → '
          '③ <b>유닛 139</b>(<code>/lesson/unit/964/test</code>) → ④ <b>유닛 140</b>(<code>/lesson/unit/965/test</code>) → '
          '⑤ <b>유닛 141</b>(<code>/lesson/unit/966/test</code>) 모두 마지막 문항 뒤 「고득점하셨습니다! 50 XP」 완료 화면까지 가서 통과했고, '
          '다음은 <b>유닛 142</b>(<code>/lesson/unit/967/test</code> · Outdoors: Talk about necessary gear)예요. '
          '00:30 시작 시 <code>/learn</code>이 일본어 코스였고 <code>/lesson/unit/962/test</code>가 <code>/learn</code>으로 되돌아가서, '
          '<code>/courses</code>에서 영어로 전환한 뒤 「유닛 137(으)로 건너뜁니다」 링크로 진입했어요. '
          '<b><code>/shop</code>·<code>/quests</code>를 직접 확인</b> 결과 웹 상점에는 보석 2배 XP 부스트 상품이 없어 <b>보석 결제 0</b>(617 그대로)으로 진행했어요. '
          '점프 중 오답 8회(137에서 2 · 138에서 1 · 139에서 2 · 140에서 2 · 141에서 1) — «난» 대신 «저는» 선택 요구, '
          '«한 가지 말씀드려도 될까요?» 영작, «We found out…» 영작, «in advance» 영작, «without knowing» 영작, '
          '«misunderstanding» 단·복수, «credit» 영작, «extremely ambitious targets» 영작 — 헤더 하트는 <b>3/5</b>로 유지됐어요. '
          '오늘의 퀘스트는 «50 XP 획득하기»·«레슨 3개에서 90% 이상 점수 받기»가 완료 상태이고 «레슨 4개에서 연속 10개 정답 맞히기»는 0/4 그대로예요. '
          '00:57 리더보드 확인 결과 <b>2위 12,363 XP</b>(00:25 12,113 → <b>+250</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 20,419(<b>-8,056</b> · 그대로) · '
          '3위 <b>MTD</b> 7,925(<b>+4,438</b> · 그대로) · 4위 <b>Lena Filyanova</b> 5,289 · 5위 <b>shizuka</b> 3,734 · 6위 조성호 1,915 · '
          '7위 けっけ 1,885 · 8위 <b>Kei</b> 1,791(↗) · 9위 <b>Yıldız</b> 1,543(↘) · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>3/5</b> · 영어 점수 <b>127</b> · '
          '일본어 코스 복귀 확인(사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0030.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 00:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 00:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 12,113 XP 🦉</div>', '<div class="head-note">2위 · 12,363 XP 🦉</div>')
rep('현재 <b>2위 12,113 XP</b>(1위 Margo Bog 20,419와 <b>-8,306</b>, 3위 MTD 7,925와 <b>+4,188</b>)',
    '현재 <b>2위 12,363 XP</b>(1위 Margo Bog 20,419와 <b>-8,056</b>, 3위 MTD 7,925와 <b>+4,438</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:59%"></i></div>
            </div>
            <div class="xp">12,113<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:60%"></i></div>
            </div>
            <div class="xp">12,363<small>XP</small></div>''')

# 10b) 8위 Kei(1,791) · 9위 Yıldız(1,543) 자리 바뀜
rep('''          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,543<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">9</div>
            <div class="who">
              <div class="nm">Kei</div>
              <div class="bar"><i style="width:6%"></i></div>
            </div>
            <div class="xp">1,315<small>XP</small></div>
          </div>''',
    '''          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">Kei</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,791<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">9</div>
            <div class="who">
              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,543<small>XP</small></div>
          </div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 12,113 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 12,363 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 12,113 XP · 1위와 -8,306</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 12,363 XP · 1위와 -8,056</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 12,113 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 12,363 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 12,113 XP · 1위와 8,306 차 🦉'", "'토너먼트 2위 12,363 XP · 1위와 8,056 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 00:25 확인</div>', '<div class="cap">연속 스트릭 · 12-19 00:57 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<b>다음은 섹션 8 유닛 137 점프</b>(<code>/lesson/unit/962/test</code>)',
    '<b>다음은 섹션 8 유닛 142 점프</b>(<code>/lesson/unit/967/test</code>)')
rep('영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>', '영어 점수 <b>127</b> · 마감 <b>12-20 19:00</b>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 3/5 · 보석 617개 · 토너먼트 2위 12,113 XP · 825일 · 12-19 00:25 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 617개 · 토너먼트 2위 12,363 XP · 825일 · 12-19 00:57 기준</p>')

# 17) STATUS_VER
rep("var STATUS_VER = '20261219_0025';", "var STATUS_VER = '20261219_0057';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('12,363:', s.count('12,363'), '| 12,113 left:', s.count('12,113'))
print('-8,056:', s.count('-8,056'), '| -8,306 left:', s.count('-8,306'))
print('+4,438:', s.count('+4,438'), '| +4,188 left:', s.count('+4,188'))
print('1,791:', s.count('1,791'), '| 1,315 left:', s.count('1,315'))
print('967/test:', s.count('967/test'))
print('영어 점수 127:', s.count('영어 점수 <b>127</b>'))
