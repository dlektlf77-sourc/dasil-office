#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 15:09 듀오링고 집중 회차 (점프 5회 +250 XP)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 8,289 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 8,654 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-17 12:11 확인 <b>토너먼트 2위</b> · 8,289 XP<br>1위 Margo Bog 17,742(<b>-9,453</b>) · 3위 MTD 3,608(<b>+4,681</b>) · 하트 4/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 15:09 확인 <b>토너먼트 2위</b> · 8,654 XP<br>1위 Margo Bog 17,742(<b>-9,088</b>) · 3위 MTD 3,608(<b>+5,046</b>) · 하트 5/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 15:09 확인 <b>토너먼트 2위 · 8,654 XP</b>'
            '(12:11 8,289 → <b>+365</b> · 15시 회차 <b>영어 점프 테스트 5회 연속 통과(+250 XP)</b> + 콤보·완벽 보너스) · '
            '1위와 <b>-9,088</b> · 3위와 <b>+5,046</b>예요. 1위 Margo Bog 17,742와 3위 MTD 3,608은 06:54 이후 변동이 없어요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 3일</b> · '
            '무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> 보석은 <b>462개 그대로</b>(결제 0)예요. '
            '<b>823일 연속</b> · 하트 <b>5/5</b> · 다음 18시 회차는 <b>섹션 8 유닛 68~69 점프</b>부터 이어가요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 8,289 XP</span>', '<span>토너먼트 2위 · 8,654 XP</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 5/5 · 12-20 마감</span>')

# 5) 오늘의 점검 요약 머리
rep('<small>12.17 12:11 · 토너먼트 2위 8,289 XP · 823일 · 하트 4/5</small>',
    '<small>12.17 15:09 · 토너먼트 2위 8,654 XP · 823일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>12:11 확인 · 8,289 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>15:09 확인 · 8,654 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>8,289 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>8,654 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,742(<b>-9,453</b>) · 3위 MTD 3,608(<b>+4,681</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,742(<b>-9,088</b>) · 3위 MTD 3,608(<b>+5,046</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>')

# 15:00 회차 줄 추가 (12:00 회차 줄 앞)
new_row = ('            <p class="chk-li"><span class="mu">15:00 회차: 영어 점프 테스트 <b>5회 연속 통과</b> — '
           '섹션 8 <b>유닛 63·64·65·66·67</b> 잠금 해제(<code>/888</code>·<code>/889</code>·<code>/890</code>·<code>/891</code>·<code>/892/test</code>)로 <b>+250 XP</b>. '
           '유닛 68 점프(<code>/893/test</code>)는 마지막 문항 제출 뒤 「계속하기」가 <b>로딩 스피너로 멈춰</b> 새로고침 → <b>XP 미지급</b>(유닛 68은 열림). '
           '유닛 60·62 점프(<code>/885</code>·<code>/887/test</code>)는 <b>「로드 중…」에서 멈춰</b> 진입 실패 · '
           '<b>무료·보석 2배 XP 부스트 웹 상점에 없음</b>(하트 리필·연속 학습 멈춤만) · 토너먼트 2위 <b>8,654 XP</b> · 보석 462 그대로 · 하트 5/5 · 823일 · 오답 2개</span></p>\n'
           '            <p class="chk-li"><span class="mu">12:00 회차')
rep('            <p class="chk-li"><span class="mu">12:00 회차', new_row)

rep('<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승) · <b>다음 15시 회차는 섹션 8 유닛 60 점프 재도전</b> 이어서 진행</p>',
    '<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>5/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승) · <b>다음 18시 회차는 섹션 8 유닛 68~69 점프</b> 이어서 진행</p>')

# 7) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 8,289 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 8,654 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 8,289 XP · 1위와 -9,453</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 8,654 XP · 1위와 -9,088</span>')

# 8) 듀오링고 탭 머리
rep('<div class="cap">연속 스트릭 · 12-17 12:11 확인</div>',
    '<div class="cap">연속 스트릭 · 12-17 15:09 확인</div>')

# 9) 토너먼트 카드 설명·표
rep('<div class="head-note">2위 · 8,289 XP 🦉</div>', '<div class="head-note">2위 · 8,654 XP 🦉</div>')
rep('현재 <b>2위 8,289 XP</b>(1위 Margo Bog 17,742와 <b>-9,453</b>, 3위 MTD 3,608와 <b>+4,681</b>)',
    '현재 <b>2위 8,654 XP</b>(1위 Margo Bog 17,742와 <b>-9,088</b>, 3위 MTD 3,608와 <b>+5,046</b>)')

# 표 2위(다율)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:47%"></i></div>
            </div>
            <div class="xp">8,289<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:49%"></i></div>
            </div>
            <div class="xp">8,654<small>XP</small></div>''')

# 10) 하단 foot
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 462개 · 토너먼트 2위 8,289 XP · 12-17 12:11 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 462개 · 토너먼트 2위 8,654 XP · 12-17 15:09 기준</p>')

# 11) 카운트다운 카드
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 8,289 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 8,654 XP</div>')

# 12) 올빼미 대사
rep("'토너먼트 2위 8,289 XP · 1위와 9,453 차 🦉'",
    "'토너먼트 2위 8,654 XP · 1위와 9,088 차 🦉'")

# 13) 15:00 회차 상세 노트 (12:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 15:00 집중 회차</b>(15:02~15:09 리더보드 확인) — 상점에 <b>2배 XP 부스트 상품이 없어</b>(하트 리필·연속 학습 멈춤뿐) '
          '<b>보석 462개는 그대로</b> 두고 <b>점프 테스트</b>로 몰아쳤어요. 섹션 8에서 <b>유닛 63·64·65·66·67 점프를 5연속 통과</b>해 각 <b>+50 XP</b>씩 <b>+250 XP</b>, '
          '유닛 66 점프는 <b>오답 없이 완벽한 레슨</b>이었어요. 유닛 68 점프(<code>/lesson/unit/893/test</code>)는 마지막 문항 제출 뒤 「계속하기」가 <b>로딩 스피너로 멈춰</b> '
          '새로고침했고 <b>XP는 지급되지 않았어요</b>(유닛 68 잠금은 해제됨 · 하트 5/5로 회복). 유닛 60·62 점프(<code>/885/test</code>·<code>/887/test</code>)는 지난 회차처럼 <b>「로드 중…」에서 멈춰</b> 진입하지 못했어요. '
          '오답 2개: «Our neighbors were all ___ quiet, friendly people»(but 선택) · «난 연예계에 …»(정답 <b>난 연예계 체질이야!</b> — <b>수·유일한</b>은 함정 타일). '
          '15:09 리더보드 <b>2위 8,654 XP</b>(12:11 8,289 → <b>+365</b> = 점프 250 + 콤보·완벽 보너스) · 1위 <b>Margo Bog минхоша and Lixx</b> 17,742(<b>-9,088</b> · 06:54 이후 변동 없음) · '
          '3위 <b>MTD</b> 3,608(<b>+5,046</b>) · 4위 <b>Lena Filyanova</b> 3,265 · 5위 <b>shizuka</b> 2,840 · 6위 <b>けっけ</b> 1,560 · 7위 조성호 1,361 · 8위 Yıldız 705 · 9위 Kei 532 · '
          '<b>10위 Jenny He 482</b> · 11위 sumaiya mahdia 445 · 12위 Janice 157 · 13위 Sneha Dey 150 · 14위 naorion 138 · 15위 cuevas 119(마감 12-20 19:00 · <b>3일</b> 남음 · 상위 10위 준결승). '
          '<b>823일 연속 스트릭</b> · <b>보석 462</b>(결제 0) · 하트 <b>5/5</b>. 일본어 코스 복귀는 <code>/courses</code> 화면이 로딩에서 멈춰 확인하지 못했어요. '
          '다음 후보: <b>섹션 8 유닛 68·69 점프</b>(<code>/lesson/unit/893/test</code>·<code>894/test</code>). 리더보드 <code>downloads/duolingo/2026-12-17/리더보드_1430.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 12:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 12:00 정기 회차</b>')

# 14) 셋톡 듀오링고방 요약
rep('<small>2026-12-17 12:11 기준 · @꿍이 최신</small>', '<small>2026-12-17 15:09 기준 · @꿍이 최신</small>')
new_li = ('            <li><b>@꿍이</b> — <b>12-17 15:09 확인 토너먼트 2위 8,654 XP</b>(15시 회차 영어 점프 5연속 통과 +250 XP · 유닛 63~67 잠금 해제) · '
          '1위 17,742(<b>-9,088</b>) · 3위 3,608(<b>+5,046</b>) · 보석 <b>462</b>(2배 XP 부스트 웹 상점에 없음) · 하트 <b>5/5</b> · <b>823일</b> · 다음 18시 회차 유닛 68·69 점프</li>\n')
rep('            <li><b>@꿍이</b> — <b>12-17 12:11 확인 토너먼트 2위 8,289 XP</b>', new_li + '            <li><b>@꿍이</b> — <b>12-17 12:11 확인 토너먼트 2위 8,289 XP</b>')

# 15) STATUS_VER
rep("var STATUS_VER = '20261217_1211';", "var STATUS_VER = '20261217_1509';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('8,654 count:', s.count('8,654'), '| 9,088:', s.count('9,088'), '| 5,046:', s.count('5,046'))
print('8,289 left:', s.count('8,289'), '| 9,453 left:', s.count('9,453'), '| 4,681 left:', s.count('4,681'))
