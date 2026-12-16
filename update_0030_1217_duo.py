#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 00:00 듀오링고 정기 회차 (00:30 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 7,312 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 7,626 XP</span>')
rep('<span class="chip"><i></i>🔥 822일 연속 스트릭</span>',
    '<span class="chip"><i></i>🔥 823일 연속 스트릭</span>')

# 2) 대표 카드
rep('<div class="m">12-16 21:35 확인 <b>토너먼트 2위</b> · 7,312 XP<br>1위 Margo Bog 14,674(<b>-7,362</b>) · 3위 MTD 3,608(<b>+3,704</b>) · 하트 4/5 · 보석 448 · 822일</div>',
    '<div class="m">12-17 00:30 확인 <b>토너먼트 2위</b> · 7,626 XP<br>1위 Margo Bog 14,674(<b>-7,048</b>) · 3위 MTD 3,608(<b>+4,018</b>) · 하트 3/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심 (문단 전체 교체)
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 00:30 확인 <b>토너먼트 2위 · 7,626 XP</b>'
            '(21:35 7,312 → <b>+314</b> · 00시 회차 영어 점프 <b>6회 완주</b> — 섹션 8 유닛 43~48) · '
            '1위와 <b>-7,048</b> · 3위와 <b>+4,018</b>예요. 1위 Margo Bog 14,674는 18:32 이후 변동이 없고, 4위 이하도 그대로예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 3일</b> · 다음은 <b>섹션 8 유닛 49 점프</b>예요. '
            '<b>823일 연속</b>(자정 회차로 갱신) · 보석 <b>462</b>(결제 0) · 하트 <b>3/5</b>.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 7,312 XP</span>', '<span>토너먼트 2위 · 7,626 XP</span>')
rep('<span>822일 연속 · 보석 448</span>', '<span>823일 연속 · 보석 462</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 3/5 · 12-20 마감</span>')

# 5) 오늘의 점검 요약 머리
rep('<small>12.16 21:35 · 토너먼트 2위 7,312 XP · 822일 · 하트 4/5</small>',
    '<small>12.17 00:30 · 토너먼트 2위 7,626 XP · 823일 · 하트 3/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>21:35 확인 · 7,312 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>00:30 확인 · 7,626 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>7,312 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>7,626 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-7,362</b>) · 3위 MTD 3,608(<b>+3,704</b>) · 4위 shizuka 2,840 · 5위 Lena Filyanova 2,579</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 14,674(<b>-7,048</b>) · 3위 MTD 3,608(<b>+4,018</b>) · 4위 shizuka 2,840 · 5위 Lena Filyanova 2,579</p>')

# 21시 회차 줄을 00시 회차 줄로 바꾸고, 이전 21시 기록은 아래로 한 줄 추가
old21 = ('            <p class="chk-li"><span class="mu">21:00 회차: 영어 점프 테스트 6회 완주(+300 XP — 섹션 8 유닛 37·38·39·40·41·42 · '
         '무료 2배 XP 부스트 없음) · 유닛 43 점프는 오답으로 잠금 해제 실패(+15 XP만) · 토너먼트 2위 7,312 XP(+315) · '
         '보석 448 그대로(결제 0) · 하트 4/5 · 822일 · 학습 뒤 일본어 코스 복귀 확인 · 다음 후보 섹션 8 유닛 43</span></p>')
new00 = ('            <p class="chk-li"><span class="mu">00:00 회차: 영어 점프 테스트 6회 완주(+300 XP — 섹션 8 유닛 43·44·45·46·47·48, '
         '유닛 43은 재도전해 잠금 해제 · 셋째 회차는 무실점) · 무료 2배 XP 부스트 없음 · 토너먼트 2위 7,626 XP(+314) · '
         '보석 448→462(퀘스트 보상, 결제 0) · 하트 4/5→3/5 · 823일(자정 회차로 갱신) · 학습 뒤 일본어 코스 복귀 확인 · 다음 후보 섹션 8 유닛 49</span></p>\n'
         '            <p class="chk-li"><span class="mu">21:00 회차: 영어 점프 테스트 6회 완주(+300 XP — 섹션 8 유닛 37~42 · 유닛 43은 오답으로 잠금 해제 실패) · '
         '토너먼트 2위 7,312 XP(+315) · 보석 448 그대로(결제 0) · 하트 4/5 · 822일</span></p>')
rep(old21, new00)

rep('<p class="chk-li"><b>822일</b> 연속 · 보석 <b>448</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승)</p>',
    '<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>3/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승)</p>')

# 7) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 7,312 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 7,626 XP!</span>')
rep('<span class="desc">822일 연속 · 토너먼트 2위 7,312 XP · 1위와 -7,362</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 7,626 XP · 1위와 -7,048</span>')

# 8) 듀오링고 탭
rep('<span class="chip p"><i></i>하트 4/5</span>', '<span class="chip p"><i></i>하트 3/5</span>')
rep('<div class="head-note">2위 · 7,312 XP 🦉</div>', '<div class="head-note">2위 · 7,626 XP 🦉</div>')
rep('현재 <b>2위 7,312 XP</b>(1위 Margo Bog 14,674와 <b>-7,362</b>, 3위 MTD 3,608와 <b>+3,704</b>)',
    '현재 <b>2위 7,626 XP</b>(1위 Margo Bog 14,674와 <b>-7,048</b>, 3위 MTD 3,608와 <b>+4,018</b>)')

# 9) 리더보드 표 (다율 행)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:50%"></i></div>
            </div>
            <div class="xp">7,312<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:52%"></i></div>
            </div>
            <div class="xp">7,626<small>XP</small></div>''')

# 6위 조성호 1,337 → 1,361
rep('''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,337<small>XP</small></div>''',
    '''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,361<small>XP</small></div>''')

# 9위 Kei 478 → 532
rep('''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">478<small>XP</small></div>''',
    '''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:4%"></i></div>
            </div>
            <div class="xp">532<small>XP</small></div>''')

# 10위 sumaiya 345 → 445
rep('<div class="xp">345<small>XP</small></div>', '<div class="xp">445<small>XP</small></div>')

# 10) 하단 foot
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 448개 · 토너먼트 2위 7,312 XP · 12-16 21:35 기준</p>',
    '<p class="foot">무료 계정 · 하트 3/5 · 보석 462개 · 토너먼트 2위 7,626 XP · 12-17 00:30 기준</p>')

# 11) 올빼미 대사
rep("'토너먼트 2위 7,312 XP · 1위와 7,362 차 🦉'", "'토너먼트 2위 7,626 XP · 1위와 7,048 차 🦉'")
rep("'하트 4/5예요 · 점프로 계속 달려요!'", "'하트 3/5예요 · 연습으로 채워요!'")

# 12) 00:00 회차 상세 노트 (21:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 00:00 정기 회차</b>(00:01~00:48) — 자정 회차로 <b>823일 연속 스트릭</b>을 갱신했어요'
          '(학습 화면 헤더 불꽃 <b>823</b> 확인). <b>영어 점프 테스트</b>를 <b>보석 0개</b>로 <b>6회</b> 완주했어요'
          '(+300 XP — <code>/lesson/unit/868/test</code>(<b>섹션 8 유닛 43</b> — 21시 회차에 오답으로 막혔던 유닛, 이번엔 통과) · '
          '<code>/869/test</code>(<b>유닛 44</b>) · <code>/870/test</code>(<b>유닛 45</b>) · <code>/871/test</code>(<b>유닛 46</b> — 오답 0 · 「완벽한 레슨」) · '
          '<code>/872/test</code>(<b>유닛 47</b>) · <code>/873/test</code>(<b>유닛 48</b> — 오답 0 · 「완벽한 레슨」)). '
          '6회 모두 <b>+50 XP · 유닛 잠금 해제</b>로 끝났고, 다음 후보는 <b>섹션 8 유닛 49 점프</b>(<code>/874/test</code>)예요. '
          '상점·퀘스트에 <b>무료 2배 XP 부스트는 없었고</b>, 퀘스트 「50 XP 획득하기」·「레슨 4개에서 80% 이상」을 완료해 <b>보석이 448 → 462</b>로 늘었어요(결제 0). '
          '영작 문항에서 몇 개를 틀려 <b>하트는 4/5 → 3/5</b>가 됐어요. '
          '00:30 리더보드 확인 결과 <b>2위 7,626 XP</b>(21:35 7,312 → <b>+314</b> — 점프 300 + 기타 14) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 14,674(<b>-7,048</b>, 18:32 이후 변동 없음) · 3위 <b>MTD</b> 3,608(<b>+4,018</b>) · '
          '4위 <b>shizuka</b> 2,840 · 5위 Lena Filyanova 2,579 · 6위 조성호 1,361 · 7위 けっけ 1,325 · 8위 Yıldız 705 · 9위 Kei 532 · 10위 sumaiya mahdia 445'
          '(마감 12-20 19:00, <b>3일</b> · 상위 10위 준결승). <b>823일 연속</b> · <b>보석 462</b>(결제 0) · 하트 <b>3/5</b>. '
          '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」· 섹션 8 유닛 199 화면). '
          '리더보드 <code>downloads/duolingo/2026-12-17/리더보드_0000.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-16 21:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-16 21:00 정기 회차</b>')

# 13) STATUS_VER
rep("var STATUS_VER = '20261216_2135';", "var STATUS_VER = '20261217_0030';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('7,626 count:', s.count('7,626'), '| 7,312 left:', s.count('7,312'))
print('823 count:', s.count('823일'), '| 822 left:', s.count('822일'))
print('462 count:', s.count('462'), '| 하트 3/5:', s.count('하트 3/5'))
