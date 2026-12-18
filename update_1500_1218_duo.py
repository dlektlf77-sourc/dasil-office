#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-18 15:00 정기 회차(영어 점프 4회 통과, 15:30 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 11,580 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 11,808 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-18 12:28 확인 <b>토너먼트 2위</b> · 11,580 XP<br>1위 Margo Bog 20,047(<b>-8,467</b>) · 3위 MTD 5,912(<b>+5,668</b>) · 하트 4/5 · 보석 477 · 824일</div>',
    '<div class="m">12-18 15:30 확인 <b>토너먼트 2위</b> · 11,808 XP<br>1위 Margo Bog 20,047(<b>-8,239</b>) · 3위 MTD 5,912(<b>+5,896</b>) · 하트 5/5 · 보석 477 · 824일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 15:30 확인 <b>토너먼트 2위 · 11,808 XP</b>'
            '(12:28 11,580 → <b>+228</b> = 영어 점프 테스트 4회 통과 200 XP + 콤보·보너스 28) · '
            '1위와 <b>-8,239</b> · 3위와 <b>+5,896</b>예요. 1위 Margo Bog 20,047 · 3위 MTD 5,912 · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>477개</b>(결제 0)예요. <b>824일 연속</b> 갱신 · 하트 <b>5/5</b> · 영어 점수 <b>126</b>. '
            '15시 정기 회차로 <b>섹션 8 유닛 131</b>까지 열었고, 다음은 <b>유닛 132</b>(<code>/lesson/unit/957/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 11,580 XP</span>', '<span>토너먼트 2위 · 11,808 XP</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 5/5 · 12-20 마감</span>')

# 5) 점검 요약 머리
rep('<small>12.18 12:28 · 토너먼트 2위 11,580 XP · 824일 · 하트 4/5</small>',
    '<small>12.18 15:30 · 토너먼트 2위 11,808 XP · 824일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>12:28 확인 · 11,580 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>15:30 확인 · 11,808 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>11,580 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>11,808 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,047(<b>-8,467</b>) · 3위 MTD 5,912(<b>+5,668</b>) · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,047(<b>-8,239</b>) · 3위 MTD 5,912(<b>+5,896</b>) · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203</p>')

# 7) 새 회차 줄 삽입 (12:00 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">12:00 정기 회차(12:00~12:28 학습 · 12:28 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">15:00 정기 회차(15:00~15:30 학습 · 15:30 리더보드 확인): '
            '영어 무료 점프 테스트 <b>4회 통과</b>(+200 XP) — 섹션 8 <b>유닛 128</b>(<code>/lesson/unit/953/test</code>) · '
            '<b>유닛 129</b>(<code>/lesson/unit/954/test</code>) · <b>유닛 130</b>(<code>/lesson/unit/955/test</code>) · '
            '<b>유닛 131</b>(<code>/lesson/unit/956/test</code>) → 다음은 <b>유닛 132</b>(<code>/lesson/unit/957/test</code>). '
            '콤보·보너스 28 XP 포함 <b>+228 XP</b> · 보석 결제 0(477 그대로) · 하트 <b>5/5</b> · <b>824일 연속</b> 갱신 · '
            '점프 뒤 일본어 코스 복귀 확인 · <b>토너먼트 2위 11,808 XP</b>(11,580 → +228)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('12:00 회차 줄 앵커')

# 8) 상세 노트 추가 (12:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-18 15:00 정기 회차</b>(15:00~15:30 학습 · 15:30 리더보드 확인) — 평일 3시간 루틴 네 번째 회차로, '
          '영어 무료 점프 테스트 <b>4회를 통과</b>해 <b>+228 XP</b>를 냈어요(점프 200 XP + 콤보·보너스 28). '
          '① <b>유닛 128</b>(<code>/lesson/unit/953/test</code>) → ② <b>유닛 129</b>(<code>/lesson/unit/954/test</code>) → '
          '③ <b>유닛 130</b>(<code>/lesson/unit/955/test</code>) → ④ <b>유닛 131</b>(<code>/lesson/unit/956/test</code>) 모두 마지막 문항 뒤 '
          '「고득점하셨습니다! 50 XP」 완료 화면까지 가서 통과했고, 다음은 <b>유닛 132</b>(<code>/lesson/unit/957/test</code>)예요. '
          '이번 회차 웹 상태: <b><code>/shop</code>·<code>/quests</code>를 직접 열어 확인했고</b> 웹 상점에는 보석 2배 XP 부스트 상품이 없어 '
          '<b>보석 0소모</b>(477 그대로)로 진행했어요(퀘스트는 50 XP·레슨 3개 완료, 콤보 17/20). '
          '회차 중 오답이 몇 번 나와 하트가 중간에 3~4/5까지 내려갔지만, 회차를 마치고 15:30 리더보드 기준 <b>하트 5/5</b>로 돌아왔어요. '
          '<code>/enroll/en/ko</code>로 영어 코스를 바로 열었고, 첫 유닛 화면이 빈 채 10초쯤 멈추는 로딩 지연과 '
          '마지막 문항 뒤 「계속하기」 스피너 정지(25~45초 대기 후 완료)가 있었어요. '
          '15:30 리더보드 확인 결과 <b>2위 11,808 XP</b>(12:28 11,580 → <b>+228</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 20,047(<b>-8,239</b> · 변동 없음) · '
          '3위 <b>MTD</b> 5,912(<b>+5,896</b> · 변동 없음) · 4위 <b>Lena Filyanova</b> 5,149 · 5위 <b>shizuka</b> 3,203 · 6위 けっけ 1,885 · '
          '7위 조성호 1,663 · 8위 Yıldız 1,543 · 9위 Kei 1,208(+656) · 10위 Jenny He 821 · 11위 sumaiya mahdia 625 '
          '(마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). '
          '<b>824일 연속</b> · <b>보석 477</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>126</b>. '
          '점프 뒤 <code>/enroll/ja/ko</code>로 <b>일본어 코스 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」 · 사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-18/리더보드_1500.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-18 12:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-18 12:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 11,580 XP 🦉</div>', '<div class="head-note">2위 · 11,808 XP 🦉</div>')
rep('현재 <b>2위 11,580 XP</b>(1위 Margo Bog 20,047와 <b>-8,467</b>, 3위 MTD 5,912와 <b>+5,668</b>)',
    '현재 <b>2위 11,808 XP</b>(1위 Margo Bog 20,047와 <b>-8,239</b>, 3위 MTD 5,912와 <b>+5,896</b>)')

# 10) 리더보드 표
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:58%"></i></div>
            </div>
            <div class="xp">11,580<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:59%"></i></div>
            </div>
            <div class="xp">11,808<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 11,580 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 11,808 XP!</span>')
rep('<span class="desc">824일 연속 · 토너먼트 2위 11,580 XP · 1위와 -8,467</span>',
    '<span class="desc">824일 연속 · 토너먼트 2위 11,808 XP · 1위와 -8,239</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 11,580 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 11,808 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 11,580 XP · 1위와 8,467 차 🦉'", "'토너먼트 2위 11,808 XP · 1위와 8,239 차 🦉'")
rep("'하트 4/5예요 · 점프로 이어가요!'", "'하트 5/5예요 · 점프로 이어가요!'")

# 14) 스트릭 캡션·히어로 하트 칩
rep('<div class="cap">연속 스트릭 · 12-18 12:28 확인</div>', '<div class="cap">연속 스트릭 · 12-18 15:30 확인</div>')
rep('<span class="chip p"><i></i>하트 4/5</span>', '<span class="chip p"><i></i>하트 5/5</span>')

# 15) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 477개 · 토너먼트 2위 11,580 XP · 824일 · 12-18 12:28 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 477개 · 토너먼트 2위 11,808 XP · 824일 · 12-18 15:30 기준</p>')

# 16) STATUS_VER
rep("var STATUS_VER = '20261218_1228';", "var STATUS_VER = '20261218_1530';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('11,808:', s.count('11,808'), '| 11,580 left:', s.count('11,580'))
print('-8,239:', s.count('-8,239'), '| -8,467 left:', s.count('-8,467'))
print('+5,896:', s.count('+5,896'), '| +5,668 left:', s.count('+5,668'))
print('하트 5/5:', s.count('하트 5/5'), '| 하트 4/5 left:', s.count('하트 4/5'))
