#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 20:00 듀오링고 정기 회차 (20:30 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 9,524 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 9,788 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-17 21:30 확인 <b>토너먼트 2위</b> · 9,524 XP<br>1위 Margo Bog 17,751(<b>-8,227</b>) · 3위 MTD 5,912(<b>+3,612</b>) · 하트 5/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 20:30 확인 <b>토너먼트 2위</b> · 9,788 XP<br>1위 Margo Bog 17,751(<b>-7,963</b>) · 3위 MTD 5,912(<b>+3,876</b>) · 하트 4/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 20:30 확인 <b>토너먼트 2위 · 9,788 XP</b>'
            '(10:00 7,626 → 하루 <b>+2,162</b> · 19:00 9,524 → <b>+264</b> = 20시 회차 <b>영어 점프 5회 완주 250 XP + 콤보·퀘스트 14</b> 반영) · '
            '1위와 <b>-7,963</b> · 3위와 <b>+3,876</b>예요. 3위 MTD 5,912 · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203(<b>+363</b>)예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> 보석은 <b>462개 그대로</b>(결제 0)예요. '
            '<b>823일 연속</b> · 하트 <b>4/5</b> · 점프 뒤 <b>일본어 코스 복귀</b>도 확인했어요. 다음 회차는 <b>섹션 8 유닛 92</b>(<code>/lesson/unit/917/test</code>)부터 이어가요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 9,524 XP</span>', '<span>토너먼트 2위 · 9,788 XP</span>')
rep('<span>하트 5/5 · 12-20 마감</span>', '<span>하트 4/5 · 12-20 마감</span>')

# 5) 점검 요약 머리
rep('<small>12.17 21:30 · 토너먼트 2위 9,524 XP · 823일 · 하트 5/5</small>',
    '<small>12.17 20:30 · 토너먼트 2위 9,788 XP · 823일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>21:30 확인 · 9,524 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>20:30 확인 · 9,788 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>9,524 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>9,788 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,751(<b>-8,227</b>) · 3위 MTD 5,912(<b>+3,612</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 2,840</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,751(<b>-7,963</b>) · 3위 MTD 5,912(<b>+3,876</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 3,203</p>')

# 7) 20:00 회차 줄 삽입 (19:00 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">19:00 회차: 영어 점프 테스트 <b>3회 완주</b>'
new_line = ('            <p class="chk-li"><span class="mu">20:00 회차: 영어 점프 테스트 <b>5회 완주</b>(+250 XP) — 섹션 8 <b>유닛 87</b>(<code>/lesson/unit/912/test</code>) · '
            '<b>유닛 88</b>(<code>/913/test</code>) · <b>유닛 89</b>(<code>/914/test</code>) · <b>유닛 90</b>(<code>/915/test</code>) · <b>유닛 91</b>(<code>/916/test</code>)로 각 50 XP. '
            '무료·보석 2배 XP 부스트 웹 상점 없음(보석 0소모 · 462 그대로) · 오답 6개(하트 4/5) · 823일 · 점프 뒤 <b>일본어 코스 복귀 확인</b></span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('19:00 회차 줄 앵커')

# 8) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 9,524 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 9,788 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 9,524 XP · 1위와 -8,227</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 9,788 XP · 1위와 -7,963</span>')

# 9) 듀오링고 탭
rep('<div class="head-note">2위 · 9,524 XP 🦉</div>', '<div class="head-note">2위 · 9,788 XP 🦉</div>')
rep('현재 <b>2위 9,524 XP</b>(1위 Margo Bog 17,751와 <b>-8,227</b>, 3위 MTD 5,912와 <b>+3,612</b>)',
    '현재 <b>2위 9,788 XP</b>(1위 Margo Bog 17,751와 <b>-7,963</b>, 3위 MTD 5,912와 <b>+3,876</b>)')

# 10) 리더보드 표 (다율 행)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:54%"></i></div>
            </div>
            <div class="xp">9,524<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:55%"></i></div>
            </div>
            <div class="xp">9,788<small>XP</small></div>''')

rep('<div class="xp">2,840<small>XP</small></div>', '<div class="xp">3,203<small>XP</small></div>')

# 11) 20:00 회차 상세 노트 (19:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 20:00 정기 회차</b>(20:00~20:28 학습 · 20:30 리더보드 확인) — 상점·퀘스트에 <b>무료 2배 XP 부스트 없음</b> 확인(보석 0소모). '
          '영어 코스 <b>점프 테스트</b>를 <b>보석 0개</b>로 이어서 <b>5회 완주</b>했어요: <b>섹션 8 유닛 87</b>(<code>/lesson/unit/912/test</code>) · <b>유닛 88</b>(<code>/913/test</code>) · '
          '<b>유닛 89</b>(<code>/914/test</code>) · <b>유닛 90</b>(<code>/915/test</code>) · <b>유닛 91</b>(<code>/916/test</code>) — 각 <b>+50 XP</b>, 리더보드에 <b>+250 XP</b> 정상 반영(19:00 9,524 → <b>20:30 9,788</b> · 콤보·퀘스트 +14). '
          '유닛 91 마지막 구간은 <b>「완벽한 레슨」(오답 0)</b>이었어요. 오답 6개로 하트 <b>5/5 → 4/5</b>. '
          '오답 기록: «내가 분명히 너한테 그거 후회하게 될 거라고 경고했잖아»(정답 <b>Well, I did warn you that you were going to regret it.</b> — 맨 앞 <b>Well</b> 타일 누락) · '
          "«적당히 늦게 도착하는 걸로 하자»(정답 <b>Let's plan to arrive fashionably late.</b>) · «아직 리무진 기사의 확답을 기다리고 있어요»(정답 <b>We're still waiting to hear back from the limo driver.</b> — 단어장 타일 함정) · "
          '«아니, 졸업 파티에 보통 옷을 입고 가면 안 돼!»(정답에 <b>졸업</b> 타일 포함 · 하나 빠뜨림) · «우리 <b>먼저</b> 저녁 먹기로 한 거 아니었어?»(어순: 먼저가 저녁 앞) · '
          "«That's a tiny crown for such a big head!»(such를 두 번 넣어 오답). 학습 요령: 타일형은 <b>함정 타일</b>(that/their/Well 등)과 <b>어순</b>을 먼저 확인하면 오답이 줄어요. "
          '20:30 리더보드 확인 결과 <b>2위 9,788 XP</b> · 1위 <b>Margo Bog минхоша and Lixx</b> 17,751(<b>-7,963</b> · 오후 이후 변동 없음) · 3위 <b>MTD</b> 5,912(<b>+3,876</b>) · '
          '4위 <b>Lena Filyanova</b> 4,783 · 5위 <b>shizuka</b> 3,203(<b>+363</b>) · 6위 けっけ 1,560 · 7위 조성호 1,483 · 8위 Yıldız 1,143 · 9위 Kei 532 · 10위 <b>Jenny He</b> 482 · '
          '11위 sumaiya mahdia 445(마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). <b>823일 연속</b> · <b>보석 462</b>(결제 0) · 하트 <b>4/5</b>. '
          '점프 뒤 <code>/courses</code>에서 <b>일본어 카드</b>를 눌러 <b>일본어 코스 복귀 확인</b>(섹션 8 유닛 199 · 사이드바 「문자」). 리더보드 <code>downloads/duolingo/2026-12-17/리더보드_2000.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 19:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 19:00 정기 회차</b>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 9,524 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 9,788 XP</div>')

# 13) 823일 요약 줄의 '다음 회차'
rep('<b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>5/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승) · <b>다음 19시 회차는 섹션 8 유닛 83 구간 점프</b>',
    '<b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(2일 남음 · 상위 10위 준결승) · <b>다음 회차는 섹션 8 유닛 92 구간 점프</b>')

# 14) STATUS_VER
rep("var STATUS_VER = '20261217_2130';", "var STATUS_VER = '20261217_2030';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('9,788 count:', s.count('9,788'), '| 9,524 left:', s.count('9,524'))
print('-7,963:', s.count('-7,963'), '| -8,227 left:', s.count('-8,227'))
print('+3,876:', s.count('+3,876'), '| +3,612 left:', s.count('+3,612'))
print('하트 4/5:', s.count('하트 4/5'))
