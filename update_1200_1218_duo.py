#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-18 12:00 정기 회차(영어 점프 4회 통과, 12:28 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 11,365 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 11,580 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-18 09:50 확인 <b>토너먼트 2위</b> · 11,365 XP<br>1위 Margo Bog 20,047(<b>-8,682</b>) · 3위 MTD 5,912(<b>+5,453</b>) · 하트 4/5 · 보석 477 · 824일</div>',
    '<div class="m">12-18 12:28 확인 <b>토너먼트 2위</b> · 11,580 XP<br>1위 Margo Bog 20,047(<b>-8,467</b>) · 3위 MTD 5,912(<b>+5,668</b>) · 하트 4/5 · 보석 477 · 824일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 12:28 확인 <b>토너먼트 2위 · 11,580 XP</b>'
            '(09:50 11,365 → <b>+215</b> = 영어 점프 테스트 4회 통과 200 XP + 콤보·보너스 15) · '
            '1위와 <b>-8,467</b> · 3위와 <b>+5,668</b>예요. 1위 Margo Bog 20,047 · 3위 MTD 5,912 · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>477개</b>(결제 0)예요. <b>824일 연속</b> 갱신 · 하트 <b>4/5</b> · 영어 점수 <b>126</b>. '
            '12시 정기 회차로 <b>섹션 8 유닛 127</b>까지 열었고, 다음은 <b>유닛 128</b>(<code>/lesson/unit/953/test</code>) 점프예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 11,365 XP</span>', '<span>토너먼트 2위 · 11,580 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.18 09:50 · 토너먼트 2위 11,365 XP · 824일 · 하트 4/5</small>',
    '<small>12.18 12:28 · 토너먼트 2위 11,580 XP · 824일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>09:50 확인 · 11,365 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>12:28 확인 · 11,580 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>11,365 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>11,580 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,047(<b>-8,682</b>) · 3위 MTD 5,912(<b>+5,453</b>) · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 20,047(<b>-8,467</b>) · 3위 MTD 5,912(<b>+5,668</b>) · 4위 Lena Filyanova 5,149 · 5위 shizuka 3,203</p>')

# 7) 새 회차 줄 삽입 (09:00 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">09:00 정기 회차(09:00~09:50 학습 · 09:50 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">12:00 정기 회차(12:00~12:28 학습 · 12:28 리더보드 확인): '
            '영어 무료 점프 테스트 <b>4회 통과</b>(+200 XP) — 섹션 8 <b>유닛 124</b>(<code>/lesson/unit/949/test</code>) · '
            '<b>유닛 125</b>(<code>/lesson/unit/950/test</code>) · <b>유닛 126</b>(<code>/lesson/unit/951/test</code>) · '
            '<b>유닛 127</b>(<code>/lesson/unit/952/test</code>) → 다음은 <b>유닛 128</b>(<code>/lesson/unit/953/test</code>). '
            '콤보·보너스 15 XP 포함 <b>+215 XP</b> · 보석 결제 0(477 그대로) · 하트 <b>4/5</b> 유지 · <b>824일 연속</b> 갱신 · '
            '점프 뒤 일본어 코스 복귀 확인 · <b>토너먼트 2위 11,580 XP</b>(11,365 → +215)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('09:00 회차 줄 앵커')

# 8) 상세 노트 추가 (09:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-18 12:00 정기 회차</b>(12:00~12:28 학습 · 12:28 리더보드 확인) — 평일 3시간 루틴 세 번째 회차로, '
          '영어 무료 점프 테스트 <b>4회를 통과</b>해 <b>+215 XP</b>를 냈어요(점프 200 XP + 콤보·보너스 15). '
          '① <b>유닛 124</b>(<code>/lesson/unit/949/test</code>) → ② <b>유닛 125</b>(<code>/lesson/unit/950/test</code>) → '
          '③ <b>유닛 126</b>(<code>/lesson/unit/951/test</code>) → ④ <b>유닛 127</b>(<code>/lesson/unit/952/test</code>) 모두 마지막 문항 뒤 '
          '「고득점하셨습니다! 50 XP」 완료 화면까지 가서 통과했고, 다음은 <b>유닛 128</b>(<code>/lesson/unit/953/test</code>)예요. '
          '이번 회차 웹 상태: <b><code>/shop</code>·<code>/quests</code>를 직접 열어 확인했고</b> 웹 상점에는 보석 2배 XP 부스트 상품이 없어 '
          '<b>보석 0소모</b>(477 그대로)로 진행했어요(퀘스트는 50 XP·레슨 3개 완료, 콤보 17/20). '
          '오답이 여러 번 났지만 이번 회차 내내 <b>하트 4/5가 그대로</b>였어요(점프 테스트에서 하트 차감 없음). '
          '<code>/learn</code> 로딩이 느려 유닛 화면이 빈 채로 10~15초 멈추는 일이 있었고, 마지막 문항 뒤 「계속하기」가 '
          '스피너로 멈출 때는 20~30초 기다리면 완료 화면이 떠서 XP가 들어왔어요. '
          '12:28 리더보드 확인 결과 <b>2위 11,580 XP</b>(09:50 11,365 → <b>+215</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 20,047(<b>-8,467</b> · 변동 없음) · '
          '3위 <b>MTD</b> 5,912(<b>+5,668</b> · 변동 없음) · 4위 <b>Lena Filyanova</b> 5,149 · 5위 <b>shizuka</b> 3,203 · 6위 けっけ 1,885 · '
          '7위 조성호 1,663 · 8위 Yıldız 1,543(+259) · 9위 Jenny He 821(+339) · 10위 Kei 552 · 11위 sumaiya mahdia 525 (마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). '
          '<b>824일 연속</b> · <b>보석 477</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>126</b>. '
          '점프 뒤 <code>/enroll/ja/ko</code>로 <b>일본어 코스 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」 · 사이드바 「문자」 · 섹션 8 유닛 199 · 일본어 점수 128). '
          '리더보드 <code>downloads/duolingo/2026-12-18/리더보드_1200.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-18 09:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-18 09:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 11,365 XP 🦉</div>', '<div class="head-note">2위 · 11,580 XP 🦉</div>')
rep('현재 <b>2위 11,365 XP</b>(1위 Margo Bog 20,047와 <b>-8,682</b>, 3위 MTD 5,912와 <b>+5,453</b>)',
    '현재 <b>2위 11,580 XP</b>(1위 Margo Bog 20,047와 <b>-8,467</b>, 3위 MTD 5,912와 <b>+5,668</b>)')

# 10) 리더보드 표
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:57%"></i></div>
            </div>
            <div class="xp">11,365<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:58%"></i></div>
            </div>
            <div class="xp">11,580<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 11,365 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 11,580 XP!</span>')
rep('<span class="desc">824일 연속 · 토너먼트 2위 11,365 XP · 1위와 -8,682</span>',
    '<span class="desc">824일 연속 · 토너먼트 2위 11,580 XP · 1위와 -8,467</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 11,365 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 11,580 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 11,365 XP · 1위와 8,682 차 🦉'", "'토너먼트 2위 11,580 XP · 1위와 8,467 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-18 09:50 확인</div>', '<div class="cap">연속 스트릭 · 12-18 12:28 확인</div>')

# 15) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 477개 · 토너먼트 2위 11,365 XP · 824일 · 12-18 09:50 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 477개 · 토너먼트 2위 11,580 XP · 824일 · 12-18 12:28 기준</p>')

# 16) STATUS_VER
rep("var STATUS_VER = '20261218_0950';", "var STATUS_VER = '20261218_1228';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('11,580:', s.count('11,580'), '| 11,365 left:', s.count('11,365'))
print('-8,467:', s.count('-8,467'), '| -8,682 left:', s.count('-8,682'))
print('+5,668:', s.count('+5,668'), '| +5,453 left:', s.count('+5,453'))
