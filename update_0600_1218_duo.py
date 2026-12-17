#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-18 06:00 정기 회차(영어 점프 5회, 07:12 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 10,986 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 11,251 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-18 03:30 확인 <b>토너먼트 2위</b> · 10,986 XP<br>1위 Margo Bog 19,517(<b>-8,531</b>) · 3위 MTD 5,912(<b>+5,074</b>) · 하트 5/5 · 보석 477 · 824일</div>',
    '<div class="m">12-18 07:12 확인 <b>토너먼트 2위</b> · 11,251 XP<br>1위 Margo Bog 20,047(<b>-8,796</b>) · 3위 MTD 5,912(<b>+5,339</b>) · 하트 5/5 · 보석 477 · 824일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 07:12 확인 <b>토너먼트 2위 · 11,251 XP</b>'
            '(03:30 10,986 → <b>+265</b> = 영어 점프 <b>5회 완주 250 XP</b> + 퀘스트·보너스 15) · '
            '1위와 <b>-8,796</b> · 3위와 <b>+5,339</b>예요. 1위 Margo Bog 20,047 · 3위 MTD 5,912 · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>477개</b>(결제 0)예요. <b>824일 연속</b> 갱신 · 하트 <b>5/5</b> · 영어 점수 <b>126</b>. '
            '06시 정기 회차로 <b>섹션 8 유닛 121</b>까지 열었고, 다음은 <b>유닛 122</b>(<code>/lesson/unit/947/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 10,986 XP</span>', '<span>토너먼트 2위 · 11,251 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.18 03:30 · 토너먼트 2위 10,986 XP · 824일 · 하트 5/5</small>',
    '<small>12.18 07:12 · 토너먼트 2위 11,251 XP · 824일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>03:30 확인 · 10,986 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>07:12 확인 · 11,251 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>10,986 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>11,251 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 19,517(<b>-8,531</b>) · 3위 MTD 5,912(<b>+5,074</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,047(<b>-8,796</b>) · 3위 MTD 5,912(<b>+5,339</b>) · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203</p>')

# 7) 새 회차 줄 삽입 (02:57 요청 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">02:57 요청 회차(다실 님 "3시30분까지10분단위로해줘"'
new_line = ('            <p class="chk-li"><span class="mu">06:00 정기 회차(06:00~07:12 학습 · 07:12 리더보드 확인): '
            '영어 무료 점프 테스트 <b>5회 완주</b>(+250 XP) — 섹션 8 <b>유닛 117</b>(<code>/lesson/unit/942/test</code>) · '
            '<b>유닛 118</b>(<code>/943/test</code>) · <b>유닛 119</b>(<code>/944/test</code>) · <b>유닛 120</b>(<code>/945/test</code>) · '
            '<b>유닛 121</b>(<code>/946/test</code> · 잠금 해제) → 다음은 <b>유닛 122</b>(<code>/947/test</code>). '
            '퀘스트·보너스 15 XP 포함 <b>+265 XP</b> · 보석 결제 0(477 그대로) · 오답은 하트만 소모(<b>5/5</b> 회복 표시) · '
            '<b>824일 연속</b> 갱신 · 점프 뒤 일본어 코스 복귀 확인 · <b>토너먼트 2위 11,251 XP</b>(10,986 → +265)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('02:57 회차 줄 앵커')

# 8) 상세 노트 추가 (02:57 노트 앞)
detail = ('        <p class="note">🆕 <b>12-18 06:00 정기 회차</b>(06:00~07:12 학습 · 07:12 리더보드 확인) — 평일 3시간 루틴 복원 뒤 첫 06시 회차로, '
          '영어 무료 점프 테스트 <b>5회를 완주</b>해 <b>+265 XP</b>(점프 250 XP + 퀘스트·보너스 15)를 냈어요. '
          '① <b>유닛 117</b>(<code>/lesson/unit/942/test</code>) → ② <b>유닛 118</b>(<code>/943/test</code>) → ③ <b>유닛 119</b>(<code>/944/test</code>) → '
          '④ <b>유닛 120</b>(<code>/945/test</code>) → ⑤ <b>유닛 121</b>(<code>/946/test</code>) → 다음은 <b>유닛 122</b>(<code>/947/test</code>)예요. '
          '이번 회차 웹 상태: <b><code>/shop</code>·<code>/courses</code> 본문이 비어 있고</b> 보석 2배 XP 부스트는 여전히 없어 <b>보석 0소모</b>(477 그대로)로 진행했어요. '
          '코스 전환은 <code>/enroll/en/ko</code>로 넣었지만 <b>약 10분 늦게 반영</b>됐고, 그 사이 <code>/lesson/unit/942/test</code>가 <code>/learn</code>으로 튕겼어요 — '
          '<code>/courses</code> 주소창 제목이 「영어 과정을 배워보세요」로 바뀐 것을 확인하고 다시 열어 점프가 열렸어요. '
          '점프마다 마지막 <b>「계속하기」가 비활성으로 굳는</b> 웹 장애는 그대로였고, <b>XP는 40~50초 뒤 리더보드에 정상 반영</b>됐어요. '
          '<b>익힌 요령</b>: ① 객관식은 <b>숫자키 → Enter</b> 두 번이면 선택·확인이 끝나고(한 호출에 <code>1 Enter</code>로 묶어도 동작), '
          '② 타일형에서 잘못 놓은 타일은 <b>답안 영역 좌표 클릭</b>으로 빼고 다시 놓을 수 있어요. '
          '③ 한국어→영어 영작은 앱이 요구하는 표현이 짧고 정해져 있어 «정말/효과가/참» 같은 <b>강조 부사 타일을 덧붙이면 오답</b>이 되니, '
          '타일 수를 최소로 맞추는 편이 안전해요. '
          '07:12 리더보드 확인 결과 <b>2위 11,251 XP</b>(03:30 10,986 → <b>+265</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 20,047(<b>-8,796</b> · +530) · '
          '3위 <b>MTD</b> 5,912(<b>+5,339</b> · 변동 없음) · 4위 <b>Lena Filyanova</b> 5,149(+366) · 5위 <b>shizuka</b> 3,203 · 6위 조성호 1,663 · 7위 けっけ 1,560 · '
          '8위 Yıldız 1,284 · 9위 Kei 552 · 10위 sumaiya mahdia 525 · 11위 Jenny He 482 · 12위 Sneha Dey 200 · 13위 Janice 196 · 14위 naorion 188 · 15위 cuevas 154'
          '(마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). <b>824일 연속</b> · <b>보석 477</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>126</b>. '
          '점프 뒤 <code>/enroll/ja/ko</code>로 <b>일본어 코스 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」 · 사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-18/리더보드_0600.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-18 02:57 요청 회차</b>', detail + '        <p class="note">🆕 <b>12-18 02:57 요청 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 10,986 XP 🦉</div>', '<div class="head-note">2위 · 11,251 XP 🦉</div>')
rep('현재 <b>2위 10,986 XP</b>(1위 Margo Bog 19,517와 <b>-8,531</b>, 3위 MTD 5,912와 <b>+5,074</b>)',
    '현재 <b>2위 11,251 XP</b>(1위 Margo Bog 20,047와 <b>-8,796</b>, 3위 MTD 5,912와 <b>+5,339</b>)')

# 10) 리더보드 표
rep('<div class="xp">19,517<small>XP</small></div>', '<div class="xp">20,047<small>XP</small></div>')
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">10,986<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">11,251<small>XP</small></div>''')
rep('<div class="xp">4,783<small>XP</small></div>', '<div class="xp">5,149<small>XP</small></div>')
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:33%"></i></div>''',
    '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:29%"></i></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 10,986 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 11,251 XP!</span>')
rep('<span class="desc">824일 연속 · 토너먼트 2위 10,986 XP · 1위와 -8,531</span>',
    '<span class="desc">824일 연속 · 토너먼트 2위 11,251 XP · 1위와 -8,796</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 10,986 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 11,251 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 10,986 XP · 1위와 8,531 차 🦉'", "'토너먼트 2위 11,251 XP · 1위와 8,796 차 🦉'")

# 14) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 477개 · 토너먼트 2위 10,986 XP · 824일 · 12-18 03:30 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 477개 · 토너먼트 2위 11,251 XP · 824일 · 12-18 07:12 기준</p>')

# 15) STATUS_VER
rep("var STATUS_VER = '20261218_0257';", "var STATUS_VER = '20261218_0600';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('11,251:', s.count('11,251'), '| 10,986 left:', s.count('10,986'))
print('-8,796:', s.count('-8,796'), '| -8,531 left:', s.count('-8,531'))
print('+5,339:', s.count('+5,339'), '| +5,074 left:', s.count('+5,074'))
print('20,047:', s.count('20,047'), '| 19,517 left:', s.count('19,517'))
print('5,149:', s.count('5,149'), '| 4,783 left:', s.count('4,783'))
print('보석 477:', s.count('보석 477'), '| 824일:', s.count('824일'))
