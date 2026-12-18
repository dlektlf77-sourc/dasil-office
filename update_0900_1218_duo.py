#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-18 09:00 정기 회차(영어 점프 2회 통과, 09:50 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 11,251 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 11,365 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-18 07:12 확인 <b>토너먼트 2위</b> · 11,251 XP<br>1위 Margo Bog 20,047(<b>-8,796</b>) · 3위 MTD 5,912(<b>+5,339</b>) · 하트 5/5 · 보석 477 · 824일</div>',
    '<div class="m">12-18 09:50 확인 <b>토너먼트 2위</b> · 11,365 XP<br>1위 Margo Bog 20,047(<b>-8,682</b>) · 3위 MTD 5,912(<b>+5,453</b>) · 하트 4/5 · 보석 477 · 824일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 09:50 확인 <b>토너먼트 2위 · 11,365 XP</b>'
            '(07:12 11,251 → <b>+114</b> = 영어 점프 테스트 2회 통과 100 XP + 콤보·보너스 14) · '
            '1위와 <b>-8,682</b> · 3위와 <b>+5,453</b>예요. 1위 Margo Bog 20,047 · 3위 MTD 5,912 · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>477개</b>(결제 0)예요. <b>824일 연속</b> 갱신 · 하트 <b>4/5</b> · 영어 점수 <b>126</b>. '
            '09시 정기 회차로 <b>섹션 8 유닛 123</b>까지 열었고, 다음은 <b>유닛 124</b>(<code>/lesson/unit/949/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 11,251 XP</span>', '<span>토너먼트 2위 · 11,365 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.18 09:00 · 토너먼트 2위 11,251 XP · 824일 · 하트 5/5</small>',
    '<small>12.18 09:50 · 토너먼트 2위 11,365 XP · 824일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>07:12 확인 · 11,251 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>09:50 확인 · 11,365 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>11,251 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>11,365 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,047(<b>-8,796</b>) · 3위 MTD 5,912(<b>+5,339</b>) · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,047(<b>-8,682</b>) · 3위 MTD 5,912(<b>+5,453</b>) · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203</p>')

# 7) 새 회차 줄 삽입 (06:00 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">06:00 정기 회차(06:00~07:12 학습 · 07:12 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">09:00 정기 회차(09:00~09:50 학습 · 09:50 리더보드 확인): '
            '영어 무료 점프 테스트 <b>2회 통과</b>(+100 XP, 재도전 1회 포함) — 섹션 8 <b>유닛 122</b>(<code>/lesson/unit/947/test</code>) · '
            '<b>유닛 123</b>(<code>/lesson/unit/948/test</code>) → 다음은 <b>유닛 124</b>(<code>/lesson/unit/949/test</code>). '
            '첫 947 시도는 마지막 문항 뒤 「계속하기」 로딩이 멈춰 XP 미지급 → 재도전 완주(+50) · 콤보·보너스 14 XP 포함 <b>+114 XP</b> · '
            '보석 결제 0(477 그대로) · 오답으로 하트 5/5→<b>4/5</b> · <b>824일 연속</b> 갱신 · 점프 뒤 일본어 코스 복귀 확인 · '
            '<b>토너먼트 2위 11,365 XP</b>(11,251 → +114)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('06:00 회차 줄 앵커')

# 8) 상세 노트 추가 (06:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-18 09:00 정기 회차</b>(09:00~09:50 학습 · 09:50 리더보드 확인) — 평일 3시간 루틴 두 번째 회차로, '
          '영어 무료 점프 테스트 <b>2회를 통과</b>해 <b>+114 XP</b>를 냈어요(점프 100 XP + 콤보·보너스 14). '
          '① <b>유닛 122</b>(<code>/lesson/unit/947/test</code>)는 첫 시도에서 마지막 문항 뒤 <b>「계속하기」가 로딩 스피너로 멈춰</b> XP가 지급되지 않아(콤보 +14만) '
          '<b>재도전해 +50으로 통과</b>, ② <b>유닛 123</b>(<code>/lesson/unit/948/test</code>)는 마지막 문항 뒤 30초 기다리니 「고득점하셨습니다! 50 XP」 완료 화면이 떠서 통과 → '
          '다음은 <b>유닛 124</b>(<code>/lesson/unit/949/test</code>)예요. '
          '이번 회차 웹 상태: <b><code>/shop</code>·<code>/quests</code> 본문이 비어 있어</b> 무료 2배 XP 부스트 확인은 못 했고 보석 2배 부스트 상품도 없어 <b>보석 0소모</b>(477 그대로)로 진행했어요. '
          '코스 전환은 <code>/enroll/en/ko</code>로 넣고 <b>약 25분 뒤</b>에야 영어 제목이 붙었고, <code>/learn</code> 계열 화면 로딩이 평소보다 10~30초씩 느렸어요. '
          '09:50 리더보드 확인 결과 <b>2위 11,365 XP</b>(07:12 11,251 → <b>+114</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 20,047(<b>-8,682</b> · 변동 없음) · '
          '3위 <b>MTD</b> 5,912(<b>+5,453</b> · 변동 없음) · 4위 <b>Lena Filyanova</b> 5,149 · 5위 <b>shizuka</b> 3,203 · 6위 けっけ 1,885(+325) · '
          '7위 조성호 1,663 · 8위 Yıldız 1,284 · 9위 Kei 552 · 10위 sumaiya mahdia 525 · 11위 Jenny He 482 · 12위 naorion 268 · '
          '13위 Sneha Dey 200 · 14위 Janice 196 · 15위 cuevas 154 (마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). '
          '<b>824일 연속</b> · <b>보석 477</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>126</b>. '
          '점프 뒤 <code>/enroll/ja/ko</code>로 <b>일본어 코스 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」 · 사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-18/리더보드_0900.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-18 06:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-18 06:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 11,251 XP 🦉</div>', '<div class="head-note">2위 · 11,365 XP 🦉</div>')
rep('현재 <b>2위 11,251 XP</b>(1위 Margo Bog 20,047와 <b>-8,796</b>, 3위 MTD 5,912와 <b>+5,339</b>)',
    '현재 <b>2위 11,365 XP</b>(1위 Margo Bog 20,047와 <b>-8,682</b>, 3위 MTD 5,912와 <b>+5,453</b>)')

# 10) 리더보드 표
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:56%"></i></div>
            </div>
            <div class="xp">11,251<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:57%"></i></div>
            </div>
            <div class="xp">11,365<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 11,251 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 11,365 XP!</span>')
rep('<span class="desc">824일 연속 · 토너먼트 2위 11,251 XP · 1위와 -8,796</span>',
    '<span class="desc">824일 연속 · 토너먼트 2위 11,365 XP · 1위와 -8,682</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 11,251 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 11,365 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 11,251 XP · 1위와 8,796 차 🦉'", "'토너먼트 2위 11,365 XP · 1위와 8,682 차 🦉'")
rep("'하트 5/5예요 · 점프로 이어가요!'", "'하트 4/5예요 · 점프로 이어가요!'")

# 14) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 477개 · 토너먼트 2위 11,251 XP · 824일 · 12-18 07:12 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 477개 · 토너먼트 2위 11,365 XP · 824일 · 12-18 09:50 기준</p>')

# 15) STATUS_VER
rep("var STATUS_VER = '20261218_0900';", "var STATUS_VER = '20261218_0950';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('11,365:', s.count('11,365'), '| 11,251 left:', s.count('11,251'))
print('-8,682:', s.count('-8,682'), '| -8,796 left:', s.count('-8,796'))
print('+5,453:', s.count('+5,453'), '| +5,339 left:', s.count('+5,339'))
print('하트 4/5:', s.count('하트 4/5'))
