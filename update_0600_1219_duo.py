#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 06:00 정기 회차(영어 유닛 180 Lesson 1 + 체스 점프 2회, 06:23 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 14,343 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 14,458 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 05:59 확인 <b>토너먼트 2위</b> · 14,343 XP<br>1위 Margo Bog 22,005(<b>-7,662</b>) · 3위 MTD 7,925(<b>+6,418</b>) · 하트 4/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 06:23 확인 <b>토너먼트 2위</b> · 14,458 XP<br>1위 Margo Bog 22,005(<b>-7,547</b>) · 3위 MTD 7,925(<b>+6,533</b>) · 하트 4/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 06:23 확인 <b>토너먼트 2위 · 14,458 XP</b>'
            '(05:59 14,343 → <b>+115</b> = 영어 유닛 180 Lesson 1 +10 + 체스 점프 2회 +100) · '
            '1위와 <b>-7,547</b> · 3위와 <b>+6,533</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>4/5</b> · 영어 점수 <b>128</b>. '
            '06:00 정기 회차로 <b>영어 유닛 180 「Graduation: Share your hopes for the future」 Lesson 1</b>을 일반 레슨으로 마치고 '
            '<b>체스 점프 테스트 2회</b>(<b>섹션 2 유닛 3</b>·<b>유닛 4</b>)를 통과했어요. '
            '다음은 <b>체스 섹션 2 유닛 5</b> 「퀸과 사다리 메이트」 점프, 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 14,343 XP</span>', '<span>토너먼트 2위 · 14,458 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 05:59 · 토너먼트 2위 14,343 XP · 825일 · 하트 4/5</small>',
    '<small>12.19 06:23 · 토너먼트 2위 14,458 XP · 825일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>05:59 확인 · 14,343 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>06:23 확인 · 14,458 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>14,343 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>14,458 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-7,662</b>) · 3위 MTD 7,925(<b>+6,418</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-7,547</b>) · 3위 MTD 7,925(<b>+6,533</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (05:30 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">05:30 정기 회차(05:40~05:57 학습 · 05:59 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">06:00 정기 회차(06:07~06:21 학습 · 06:23 리더보드 확인): '
            '영어 <b>유닛 180</b> 「Graduation: Share your hopes for the future」 <b>Lesson 1</b>(일반 레슨) 완료(+10 XP 표시) → 영어·일본어 점프 없음 → '
            '<b>체스 무료 점프 테스트 2회 통과</b>(+50 XP × 2 = 100) — <b>체스 섹션 2 유닛 3</b>(<code>/lesson/unit/9/test</code> 「안전한 칸과 공격」) · '
            '<b>유닛 4</b>(<code>/lesson/unit/10/test</code> 「오프닝 원칙·캐슬링」) → 다음은 <b>체스 섹션 2 유닛 5</b> 「퀸과 사다리 메이트」'
            '(점프 링크 <code>유닛 5(으)로 건너뜁니다</code> 있음). 영어 다음은 <b>유닛 180 스토리</b> 노드(시작) · 일본어 섹션 8 유닛 199 복귀 확인 · '
            '보석 결제 0(617 그대로) · 하트 4/5 유지 · <b>825일 연속</b> 유지 · 영어 점수 128 유지 · '
            '<b>토너먼트 2위 14,458 XP</b>(14,343 → +115)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('05:30 회차 줄 앵커')

# 8) 상세 노트 추가 (05:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 06:00 정기 회차</b>(06:07~06:21 학습 · 06:23 리더보드 확인) — 토요일 아침 06시 회차예요. '
          '<b>+115 XP</b>(14,343 → 14,458)를 냈어요. '
          '① <code>/shop</code>·<code>/quests</code>를 직접 확인 결과 웹 상점에는 무료·보석 2배 XP 부스트 상품이 없어 <b>보석 결제 0</b>(617 그대로). '
          '② 영어 코스 <b>유닛 180</b> 「Graduation: Share your hopes for the future」의 <b>Lesson 1</b>(<code>Lesson 1 of 1</code> · 시작 표시 +10 XP)을 일반 레슨으로 완료했어요 '
          '(마지막 문제 «I think that program will benefit my career.» 뒤 «계속하기» 스피너가 멈춰 /learn으로 이동해 확인 — 유닛 180 첫 노드 체크 표시 확인). '
          '영어는 더 이상 점프 테스트 링크가 없어(<code>/lesson/unit/1006/test</code>는 /learn으로 이동) 다음은 유닛 180의 <b>스토리</b> 노드(시작)부터예요. '
          '③ 일본어 코스(섹션 8 유닛 199 · 유닛 200까지 100% 완료)에도 점프가 없어 <b>체스 코스</b>로 이동해 <b>체스 무료 점프 테스트 2회</b>를 통과했어요 '
          '(<b>+100 XP</b> · 점프 2×50 · 100% 정확도 · 보석 0): <b>섹션 2 유닛 3</b>(<code>/lesson/unit/9/test</code> · 8문제 만점 → «유닛 3을(를) 잠금 해제했습니다!») → '
          '<b>유닛 4</b>(<code>/lesson/unit/10/test</code> · 10문제 만점 → «유닛 4을(를) 잠금 해제했습니다!»). '
          '두 테스트 모두 무료 «여기까지 건너뛰기» 안내만 있고 보석 요구 없음. '
          '④ 다음 체스는 <b>섹션 2 유닛 5</b> 「퀸과 사다리 메이트」(<code>유닛 5(으)로 건너뜁니다</code> 점프 링크 있음 · 섹션 3 건너뛰기 링크도 열려 있음). '
          '⑤ 일본어 코스로 복귀하고 45초 이상 기다린 06:23 리더보드 확인 결과 <b>2위 14,458 XP</b>(05:59 14,343 → <b>+115</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(그대로 · <b>-7,547</b>) · '
          '3위 <b>MTD</b> 7,925(그대로 · <b>+6,533</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 조성호 1,915 · 7위 けっけ 1,885 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,648 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> 유지 · 오늘의 퀘스트 «레슨 4개에서 연속 10개 정답 맞히기» 3/4. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0600.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 05:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 05:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 14,343 XP 🦉</div>', '<div class="head-note">2위 · 14,458 XP 🦉</div>')
rep('현재 <b>2위 14,343 XP</b>(1위 Margo Bog 22,005와 <b>-7,662</b>, 3위 MTD 7,925와 <b>+6,418</b>)',
    '현재 <b>2위 14,458 XP</b>(1위 Margo Bog 22,005와 <b>-7,547</b>, 3위 MTD 7,925와 <b>+6,533</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:65%"></i></div>
            </div>
            <div class="xp">14,343<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">14,458<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 14,343 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 14,458 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 14,343 XP · 1위와 -7,662</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 14,458 XP · 1위와 -7,547</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 14,343 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 14,458 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 14,343 XP · 1위와 7,662 차 🦉'", "'토너먼트 2위 14,458 XP · 1위와 7,547 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 05:59 확인</div>', '<div class="cap">연속 스트릭 · 12-19 06:23 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 유닛 180 「Graduation: Share your hopes for the future」 Lesson 1</b>(일반 레슨 · 점프 테스트 링크 없음)</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 5</b> 「퀸과 사다리 메이트」 점프(<code>유닛 5(으)로 건너뜁니다</code>) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 14,343 XP · 825일 · 12-19 05:59 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 14,458 XP · 825일 · 12-19 06:23 기준</p>')

# 17) STATUS_VER
rep("var STATUS_VER = '20261219_0559';", "var STATUS_VER = '20261219_0623';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('14,458:', s.count('14,458'), '| 14,343:', s.count('14,343'))
print('-7,547:', s.count('-7,547'), '| -7,662:', s.count('-7,662'))
print('+6,533:', s.count('+6,533'), '| +6,418:', s.count('+6,418'))
print('06:23:', s.count('06:23'), '| 05:59:', s.count('05:59'))
print('06:00 정기 회차:', s.count('06:00 정기 회차'))
