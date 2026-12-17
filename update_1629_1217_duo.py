#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 16:29 듀오링고 16시 정기 회차 (영어 점프 5회 · +200 XP)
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


# 1) 히어로 칩 / kv 칩 / 말풍선 / 방 설명 / 카운트다운 / 표 / foot
rep('<span class="chip p"><i></i>토너먼트 2위 · 8,654 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 8,854 XP</span>')
rep('<span>토너먼트 2위 · 8,654 XP</span>', '<span>토너먼트 2위 · 8,854 XP</span>')
rep('<span class="t">🦉 토너먼트 2위 · 8,654 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 8,854 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 8,654 XP · 1위와 -9,088</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 8,854 XP · 1위와 -8,888</span>')
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 8,654 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 8,854 XP</div>')
rep("'토너먼트 2위 8,654 XP · 1위와 9,088 차 🦉'",
    "'토너먼트 2위 8,854 XP · 1위와 8,888 차 🦉'")
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 462개 · 토너먼트 2위 8,654 XP · 12-17 15:09 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 462개 · 토너먼트 2위 8,854 XP · 12-17 16:29 기준</p>')

# 2) 대표 카드
rep('<div class="m">12-17 15:09 확인 <b>토너먼트 2위</b> · 8,654 XP<br>1위 Margo Bog 17,742(<b>-9,088</b>) · 3위 MTD 3,608(<b>+5,046</b>) · 하트 5/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 16:29 확인 <b>토너먼트 2위</b> · 8,854 XP<br>1위 Margo Bog 17,742(<b>-8,888</b>) · 3위 MTD 5,078(<b>+3,776</b>) · 하트 5/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 16:29 확인 <b>토너먼트 2위 · 8,854 XP</b>'
            '(12:11 8,289 → <b>+565</b> · 16시 회차 <b>영어 점프 테스트 5회 완주</b>로 <b>+200 XP</b> 반영) · '
            '1위와 <b>-8,888</b> · 3위와 <b>+3,776</b>예요. 3위 MTD가 4,229 → <b>5,078</b>(+849), 4위 Lena Filyanova 4,733까지 붙었어요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 3일</b> · '
            '무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> 보석은 <b>462개 그대로</b>(결제 0)예요. '
            '<b>823일 연속</b> · 하트 <b>5/5</b> · 다음 17시 회차는 <b>섹션 8 유닛 73 구간 점프</b>부터 이어가요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) 오늘의 점검 요약 머리
rep('<small>12.17 15:09 · 토너먼트 2위 8,654 XP · 823일 · 하트 5/5</small>',
    '<small>12.17 16:29 · 토너먼트 2위 8,854 XP · 823일 · 하트 5/5</small>')

# 5) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>15:09 확인 · 8,654 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>16:29 확인 · 8,854 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>8,654 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>8,854 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,742(<b>-9,088</b>) · 3위 MTD 3,608(<b>+5,046</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,742(<b>-8,888</b>) · 3위 MTD 5,078(<b>+3,776</b>) · 4위 Lena Filyanova 4,733 · 5위 shizuka 2,840</p>')

# 6) 16:00 회차 줄 추가 (15:00 회차 줄 앞)
new_row = ('            <p class="chk-li"><span class="mu">16:00 회차: 영어 점프 테스트 <b>5회 완주</b> — '
           '섹션 8 <b>유닛 69·70·71·72·73</b> 구간 점프(<code>/894</code>·<code>/895</code>·<code>/896</code>·<code>/897</code>·<code>/898/test</code>)로 '
           '각 50 XP 표시, 실제 반영 <b>+200 XP</b>(한 회차는 종료 화면 「계속하기」 스피너 지연으로 미집계) · '
           '<b>무료·보석 2배 XP 부스트 웹 상점에 없음</b>(하트 리필·연속 학습 멈춤만) · 오답 1개(«There\'s no way I\'m going on a roller coaster that goes upside down» → 정답 <b>I refuse to go on any roller coaster that goes upside down</b>) · '
           '토너먼트 2위 <b>8,854 XP</b> · 보석 462 그대로 · 하트 5/5 · 823일</span></p>\n'
           '            <p class="chk-li"><span class="mu">15:00 회차')
rep('            <p class="chk-li"><span class="mu">15:00 회차', new_row)

# 7) 요약 하단 통계 줄
rep('<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>5/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승) · <b>다음 18시 회차는 섹션 8 유닛 68·69 점프</b></p>',
    '<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>5/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승) · <b>다음 17시 회차는 섹션 8 유닛 73 구간 점프</b></p>')

# 8) 듀오링고 탭 머리 · 토너먼트 카드
rep('<div class="cap">연속 스트릭 · 12-17 15:09 확인</div>',
    '<div class="cap">연속 스트릭 · 12-17 16:29 확인</div>')
rep('<div class="head-note">2위 · 8,654 XP 🦉</div>', '<div class="head-note">2위 · 8,854 XP 🦉</div>')
rep('현재 <b>2위 8,654 XP</b>(1위 Margo Bog 17,742와 <b>-9,088</b>, 3위 MTD 3,608와 <b>+5,046</b>)',
    '현재 <b>2위 8,854 XP</b>(1위 Margo Bog 17,742와 <b>-8,888</b>, 3위 MTD 5,078와 <b>+3,776</b>)')

# 9) 표
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:49%"></i></div>
            </div>
            <div class="xp">8,654<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:50%"></i></div>
            </div>
            <div class="xp">8,854<small>XP</small></div>''')
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:20%"></i></div>
            </div>
            <div class="xp">3,608<small>XP</small></div>''',
    '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:29%"></i></div>
            </div>
            <div class="xp">5,078<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:18%"></i></div>
            </div>
            <div class="xp">3,265<small>XP</small></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:27%"></i></div>
            </div>
            <div class="xp">4,733<small>XP</small></div>''')

# 10) 16:00 회차 상세 노트 (15:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 16:00 정기 회차</b>(16:02~16:29 리더보드 확인) — 상점에 여전히 <b>2배 XP 부스트 상품이 없어</b>(하트 리필·연속 학습 멈춤뿐) '
          '<b>보석 462개는 그대로</b> 두고 영어 코스 <b>점프 테스트 5회</b>를 완주했어요. 섹션 8 <b>유닛 69·70·71·72·73</b> 구간을 <code>/lesson/unit/894/test</code>부터 '
          '<code>895</code>·<code>896</code>·<code>897</code>·<code>898/test</code>까지 이어 돌며 회차당 <b>50 XP</b>가 표시됐고, 리더보드에는 <b>+200 XP</b>가 반영됐어요'
          '(한 회차는 마지막 「계속하기」가 로딩 스피너로 30초 넘게 멈춰 XP가 집계되지 않았고, 유닛 잠금 해제만 반영). 오답 1개: «There\'s no way I\'m going on a roller coaster that goes upside down» — 정답은 <b>I refuse to go on any roller coaster that goes upside down</b>이었어요. '
          '16:29 리더보드 <b>2위 8,854 XP</b>(12:11 8,289 → <b>+565</b> · 15:09 8,654 → <b>+200</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 17,742(<b>-8,888</b> · 오늘 변동 없음) · '
          '<b>3위 MTD 5,078</b>(<b>+3,776</b> · 4,229에서 <b>+849</b> 급상승) · <b>4위 Lena Filyanova 4,733</b>(3,265 → +1,468) · 5위 <b>shizuka</b> 2,840 · '
          '6위 <b>けっけ</b> 1,560 · 7위 조성호 1,361 · 8위 Yıldız 705 · 9위 Kei 532 · <b>10위 Jenny He 482</b> · 11위 sumaiya mahdia 445 · 12위 Janice 157 · 13위 cuevas 154 · '
          '14위 Sneha Dey 150 · 15위 naorion 138(마감 12-20 19:00 · <b>3일</b> 남음 · 상위 10위 준결승). <b>823일 연속 스트릭</b> · <b>보석 462</b>(결제 0) · 하트 <b>5/5</b>. '
          '학습 뒤 <b>일본어 코스 복귀 확인</b>. 다음 후보: <b>섹션 8 유닛 73 구간 점프</b>(<code>/lesson/unit/898/test</code> 이후). 리더보드 <code>downloads/duolingo/2026-12-17/리더보드_1600.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 15:00 집중 회차</b>', detail + '        <p class="note">🆕 <b>12-17 15:00 집중 회차</b>')

# 11) 셋톡 듀오링고방 요약
rep('<small>2026-12-17 15:09 기준 · @꿍이 최신</small>', '<small>2026-12-17 16:29 기준 · @꿍이 최신</small>')
new_li = ('            <li><b>@꿍이</b> — <b>12-17 16:29 확인 토너먼트 2위 8,854 XP</b>(16시 회차 영어 점프 5회 완주 · +200 XP) · '
          '1위 17,742(<b>-8,888</b>) · 3위 MTD 5,078(<b>+3,776</b>) · 4위 Lena 4,733 · 보석 <b>462</b>(2배 XP 부스트 웹 상점에 없음) · 하트 <b>5/5</b> · <b>823일</b> · 다음 17시 회차 유닛 73 구간 점프</li>\n')
rep('            <li><b>@꿍이</b> — <b>12-17 15:09 확인 토너먼트 2위 8,654 XP</b>', new_li + '            <li><b>@꿍이</b> — <b>12-17 15:09 확인 토너먼트 2위 8,654 XP</b>')

# 12) STATUS_VER
rep("var STATUS_VER = '20261217_1509';", "var STATUS_VER = '20261217_1629';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('8,854 count:', s.count('8,854'), '| 8,888:', s.count('8,888'), '| 3,776:', s.count('3,776'), '| 5,078:', s.count('5,078'))
print('8,654 left:', s.count('8,654'), '| 9,088 left:', s.count('9,088'), '| 5,046 left:', s.count('5,046'), '| 3,265 left:', s.count('3,265'))
