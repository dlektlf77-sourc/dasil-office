#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-18 01시(새벽) 듀오링고 요청 회차 (03:25 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 10,438 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 10,731 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-17 22:00 확인 <b>토너먼트 2위</b> · 10,438 XP<br>1위 Margo Bog 19,517(<b>-9,079</b>) · 3위 MTD 5,912(<b>+4,526</b>) · 하트 4/5 · 보석 462 · 823일</div>',
    '<div class="m">12-18 03:25 확인 <b>토너먼트 2위</b> · 10,731 XP<br>1위 Margo Bog 19,517(<b>-8,786</b>) · 3위 MTD 5,912(<b>+4,819</b>) · 하트 5/5 · 보석 477 · 824일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 03:25 확인 <b>토너먼트 2위 · 10,731 XP</b>'
            '(12-17 22:00 10,438 → <b>+293</b> = 새벽 회차 <b>영어 점프 5회 완주 250 XP</b> + 퀘스트·콤보 43) · '
            '1위와 <b>-8,786</b> · 3위와 <b>+4,819</b>예요. 1위 Margo Bog 19,517(변동 없음) · 3위 MTD 5,912 · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>477개</b>(퀘스트 보상 +15 · 결제 0)예요. <b>824일 연속</b> 갱신 · 하트 <b>5/5</b>. '
            '오늘 새벽 점프로 <b>섹션 8 유닛 111</b>까지 왔고, 다음은 <b>유닛 112</b>(<code>/lesson/unit/937/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 10,438 XP</span>', '<span>토너먼트 2위 · 10,731 XP</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 5/5 · 12-20 마감</span>')

# 5) 점검 요약 머리
rep('<small>12.17 22:00 · 토너먼트 2위 10,438 XP · 823일 · 하트 4/5</small>',
    '<small>12.18 03:25 · 토너먼트 2위 10,731 XP · 824일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>22:00 확인 · 10,438 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>03:25 확인 · 10,731 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>10,438 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>10,731 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 19,517(<b>-9,079</b>) · 3위 MTD 5,912(<b>+4,526</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 19,517(<b>-8,786</b>) · 3위 MTD 5,912(<b>+4,819</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>')

# 7) 새 회차 줄 삽입 (22:00 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">22:00 정기 회차: 영어 점프 테스트'
new_line = ('            <p class="chk-li"><span class="mu">01:52 요청 회차(다실 님 "듀오링고해줘" · 01:55~03:20 학습): 영어 점프 테스트 <b>5회 완주</b>(+250 XP) — '
            '섹션 8 <b>유닛 107</b>(<code>/lesson/unit/932/test</code> · 재도전 성공 · 고득점) · <b>유닛 108</b>(<code>/933/test</code> · 고득점) · '
            '<b>유닛 109</b>(<code>/934/test</code> · 고득점) · <b>유닛 110</b>(<code>/935/test</code> · 고득점) · <b>유닛 111</b>(<code>/936/test</code> · 고득점 · 잠금 해제). '
            '퀘스트 2개 완료(+15 보석) · 무료 2배 XP 부스트 웹 상점 없음 · 보석 결제 0 · 하트 5/5 유지 · <b>824일 연속</b> 갱신 · 점프 뒤 일본어 코스 복귀 확인 · '
            '<b>토너먼트 2위 10,731 XP</b>(10,438 → +293)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('22:00 회차 줄 앵커')

# 8) 상세 노트 추가 (22:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-18 01:52 요청 회차</b>(다실 님 "듀오링고해줘" · 01:55~03:20 학습 · 03:25 리더보드 확인) — 상점·퀘스트에 <b>무료 2배 XP 부스트 없음</b> 확인(보석 결제 0). '
          '브리프 시작점 <b>유닛 107</b>(<code>/lesson/unit/932/test</code>) 재도전을 <b>고득점으로 통과</b>한 뒤 <b>연속 5회 완주</b>(+250 XP): '
          '① <b>유닛 107</b>(<code>/932/test</code> · 지난 회차 실패분 재도전 성공 · 영어 점수 125 유지) → ② <b>유닛 108</b>(<code>/lesson/unit/933/test</code>) → '
          '③ <b>유닛 109</b>(<code>/934/test</code>) → ④ <b>유닛 110</b>(<code>/935/test</code>) → ⑤ <b>유닛 111</b>(<code>/936/test</code> · <b>유닛 111 잠금 해제</b>). '
          '오답 메모(회차 합계 8개 · <b>하트는 5/5 그대로</b>: 점프 테스트 오답은 하트를 깎지 않았어요): '
          '«우리가 아니타의 파티를 빼먹으면 화낼까?»(주어는 <b>아니타가</b> — 파티 수식만 아니타의) · '
          '«살면서 한 번도 볼링하러 가 본 적이 없는데 왜 지금 시작해야 하지?»(<b>한 번도</b>가 <b>볼링하러</b> 앞) · '
          '«볼링 치러 가면 재미있겠지»(<b>Maybe it\'d be fun if we went bowling.</b> — 가정법) · '
          '«그는 그걸 마음대로 해도 된다»(<b>He can do it however he likes.</b>) · '
          '«Look, we\'re not doing karaoke because no one wants to!» · '
          '«I was never too fond of sleepovers.» · '
          '«너희는 땅콩소스를 원하지만, 로라는 원하지 않지?»(<b>You all want peanut sauce, but Laura doesn\'t, right?</b>) · '
          '«우린 네가 고르는 어떤 프로그램이든 볼게»(<b>어떤</b> 타일 누락). '
          '배운 요령: 빈칸 채우기는 <b>빈칸이 둘 이상</b>일 때 위에서부터 읽는 순서대로 타일을 눌러야 하고, '
          '«I didn\'t know you meant <b>at a fancy restaurant</b>!»처럼 전치사구가 통째로 들어가는 문제도 있어요. '
          '또 <b>문장 배열에서 «한 번도»·«먼저» 같은 부사는 동사 앞</b>에 와야 하고, 조건·가정 문제는 <b>would/were</b>를 살려 써야 정답이에요. '
          '03:25 리더보드 확인 결과 <b>2위 10,731 XP</b>(12-17 22:00 10,438 → <b>+293</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 19,517(<b>-8,786</b> · 변동 없음) · 3위 <b>MTD</b> 5,912(<b>+4,819</b> · 변동 없음) · '
          '4위 <b>Lena Filyanova</b> 4,783 · 5위 <b>shizuka</b> 3,203 · 6위 조성호 1,663 · 7위 けっけ 1,560 · 8위 Yıldız 1,284 · 9위 Kei 552 · 10위 sumaiya mahdia 525'
          '(마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). <b>824일 연속</b> · <b>보석 477</b>(퀘스트 보상 +15 · 결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>125</b>. '
          '점프 뒤 <code>/courses</code>에서 <b>일본어 카드</b>를 눌러 <b>일본어 코스 복귀 확인</b>(섹션 8 유닛 199 · 사이드바 「문자」 · 일본어 점수 128). '
          '다음 후보 <b>섹션 8 유닛 112</b>(<code>/lesson/unit/937/test</code>) · 유닛 113(<code>/938/test</code>) 점프도 열려 있음. 리더보드 <code>downloads/duolingo/2026-12-18/리더보드_0325.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 22:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 22:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 10,438 XP 🦉</div>', '<div class="head-note">2위 · 10,731 XP 🦉</div>')
rep('현재 <b>2위 10,438 XP</b>(1위 Margo Bog 19,517와 <b>-9,079</b>, 3위 MTD 5,912와 <b>+4,526</b>)',
    '현재 <b>2위 10,731 XP</b>(1위 Margo Bog 19,517와 <b>-8,786</b>, 3위 MTD 5,912와 <b>+4,819</b>)')

# 10) 리더보드 표 — 다율 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:54%"></i></div>
            </div>
            <div class="xp">10,438<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:55%"></i></div>
            </div>
            <div class="xp">10,731<small>XP</small></div>''')

# 6·7위 순서 교정 (조성호 1,663 · けっけ 1,560)
rep('''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,560<small>XP</small></div>''',
    '''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,663<small>XP</small></div>''')
rep('''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,361<small>XP</small></div>''',
    '''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,560<small>XP</small></div>''')

# 8·9위
rep('<div class="xp">1,143<small>XP</small></div>', '<div class="xp">1,284<small>XP</small></div>')
rep('<div class="xp">532<small>XP</small></div>', '<div class="xp">552<small>XP</small></div>')

# 10·11위 (sumaiya 525 · Jenny He 482)
rep('''              <div class="nm">Jenny He · 준결승 마지노선</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">482<small>XP</small></div>''',
    '''              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">525<small>XP</small></div>''')
rep('''              <div class="nm">sumaiya mahdia</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">445<small>XP</small></div>''',
    '''              <div class="nm">Jenny He</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">482<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 10,438 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 10,731 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 10,438 XP · 1위와 -9,079</span>',
    '<span class="desc">824일 연속 · 토너먼트 2위 10,731 XP · 1위와 -8,786</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 10,438 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 10,731 XP</div>')

# 13) 올빼미 대사
rep('토너먼트 2위 10,438 XP · 1위와 9,079 차 🦉', '토너먼트 2위 10,731 XP · 1위와 8,786 차 🦉')

# 14) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 462개 · 토너먼트 2위 10,438 XP · 12-17 22:00 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 477개 · 토너먼트 2위 10,731 XP · 824일 · 12-18 03:25 기준</p>')

# 15) STATUS_VER
rep("var STATUS_VER = '20261217_2200';", "var STATUS_VER = '20261218_0100';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('10,731:', s.count('10,731'), '| 10,438 left:', s.count('10,438'))
print('-8,786:', s.count('-8,786'), '| -9,079 left:', s.count('-9,079'))
print('+4,819:', s.count('+4,819'), '| +4,526 left:', s.count('+4,526'))
print('보석 477:', s.count('보석 477'), '| 824일:', s.count('824일'))
