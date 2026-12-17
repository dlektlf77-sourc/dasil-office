#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 19:00 듀오링고 정기 회차 (21:28 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 9,324 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 9,524 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-17 18:45 확인 <b>토너먼트 2위</b> · 9,324 XP<br>1위 Margo Bog 17,751(<b>-8,427</b>) · 3위 MTD 5,912(<b>+3,412</b>) · 하트 5/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 21:30 확인 <b>토너먼트 2위</b> · 9,524 XP<br>1위 Margo Bog 17,751(<b>-8,227</b>) · 3위 MTD 5,912(<b>+3,612</b>) · 하트 5/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 21:30 확인 <b>토너먼트 2위 · 9,524 XP</b>'
            '(10:00 7,626 → 하루 <b>+1,898</b> · 18:45 9,324 → <b>+200</b> = 19시 회차 <b>영어 점프 3회 완주 150 XP + 퀘스트·콤보 50</b> 반영) · '
            '1위와 <b>-8,227</b> · 3위와 <b>+3,612</b>예요. 3위 MTD 5,912 · 4위 Lena Filyanova 4,783 · 5위 shizuka 2,840 그대로예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 2일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> 보석은 <b>462개 그대로</b>(결제 0)예요. '
            '<b>823일 연속</b> · 하트 <b>5/5</b> · 점프 뒤 <b>일본어 코스 복귀</b>도 확인했어요. 다음 회차는 <b>섹션 8 유닛 87</b>(<code>/lesson/unit/912/test</code>)부터 이어가요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 9,324 XP</span>', '<span>토너먼트 2위 · 9,524 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.17 18:45 · 토너먼트 2위 9,324 XP · 823일 · 하트 5/5</small>',
    '<small>12.17 21:30 · 토너먼트 2위 9,524 XP · 823일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>18:45 확인 · 9,324 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>21:30 확인 · 9,524 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>9,324 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>9,524 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,751(<b>-8,427</b>) · 3위 MTD 5,912(<b>+3,412</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 2,840</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,751(<b>-8,227</b>) · 3위 MTD 5,912(<b>+3,612</b>) · 4위 Lena Filyanova 4,783 · 5위 shizuka 2,840</p>')

# 7) 19:00 회차 줄 삽입 (18:00 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">18:00 회차: 영어 점프 테스트 <b>5회 완주</b>'
new_line = ('            <p class="chk-li"><span class="mu">19:00 회차: 영어 점프 테스트 <b>3회 완주</b>(+150 XP) — 섹션 8 <b>유닛 84</b>(<code>/lesson/unit/909/test</code>) · '
            '<b>유닛 85</b>(<code>/910/test</code>) · <b>유닛 86</b>(<code>/911/test</code>)로 각 50 XP. <b>유닛 83</b>(<code>/908/test</code>)은 마지막 문항까지 풀고 '
            '「계속하기」가 로딩으로 멈춰(25초 대기 뒤에도 그대로) 새로고침 → <b>유닛 83 잠금은 해제·XP는 미지급</b>. 무료·보석 2배 XP 부스트 없음 · '
            '보석 462 그대로 · 하트 5/5 · 823일 · 점프 뒤 <b>일본어 코스 복귀 확인</b></span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('18:00 회차 줄 앵커')

# 8) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 9,324 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 9,524 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 9,324 XP · 1위와 -8,427</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 9,524 XP · 1위와 -8,227</span>')

# 9) 듀오링고 탭
rep('<div class="head-note">2위 · 9,324 XP 🦉</div>', '<div class="head-note">2위 · 9,524 XP 🦉</div>')
rep('현재 <b>2위 9,324 XP</b>(1위 Margo Bog 17,751와 <b>-8,427</b>, 3위 MTD 5,912와 <b>+3,412</b>)',
    '현재 <b>2위 9,524 XP</b>(1위 Margo Bog 17,751와 <b>-8,227</b>, 3위 MTD 5,912와 <b>+3,612</b>)')

# 10) 리더보드 표 (다율 행)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:53%"></i></div>
            </div>
            <div class="xp">9,324<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:54%"></i></div>
            </div>
            <div class="xp">9,524<small>XP</small></div>''')

# 11) 19:00 회차 상세 노트 (18:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 19:00 정기 회차</b>(19:02~21:28 학습 · 21:28 리더보드 확인) — 상점·퀘스트에 <b>무료 2배 XP 부스트 없음</b> 확인(보석 0소모). '
          '영어 코스 <b>점프 테스트</b>를 <b>보석 0개</b>로 이어 돌렸어요: <b>섹션 8 유닛 84</b>(<code>/lesson/unit/909/test</code>) · <b>유닛 85</b>(<code>/910/test</code>) · '
          '<b>유닛 86</b>(<code>/911/test</code>) <b>3회 완주</b>(<b>+150 XP</b>, 각 +50). 맨 처음 <b>유닛 83</b>(<code>/908/test</code>)은 마지막 문항까지 풀었지만 '
          '「계속하기」가 로딩 상태로 멈춰(<b>25초 대기 후에도 그대로</b>) 페이지를 새로고침했고, <b>유닛 83 잠금은 해제됐지만 XP는 지급되지 않았어요</b>(21:28 학습 화면에서 「유닛 84(으)로 건너뜁니다」 확인). '
          '문항당 시간이 길어(<b>테스트 1회 약 30~40분</b>) 이번 회차는 <b>3회 완주</b>로 마감했어요. '
          '오답·정답 확인분: «감동 받은»=<b>impressed</b> · «대본»=<b>script</b> · «리허설에 고양이 의상 입고 갈 필요는 없지?»(정답 <b>I don\'t have to wear the cat costume to rehearsals, do I?</b>) · '
          '«연극과 소설 사이에는 상당한 차이가 있다»(정답 <b>There\'s quite a difference between the play and the novel.</b>) · «아마 사람들은 웃겠지만, 그래도 모르는 거예요»=<b>Chances are that people will laugh, but you never know.</b> · '
          '«그는 아파서 내일 우리와 함께하지 못할 수도 있어요»(정답 <b>He may not be able to join us tomorrow because he\'s sick.</b>) · «출연진이 긴장할 가능성이 크다»=<b>The cast is likely to be nervous.</b> · «I\'m pretty sure, but I have a tiny doubt.» '
          '21:28 리더보드 확인 결과 <b>2위 9,524 XP</b>(18:45 9,324 → <b>+200</b> = 점프 3회 150 + 퀘스트·콤보 50) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 17,751(<b>-8,227</b> · 18:45 이후 변동 없음) · 3위 <b>MTD</b> 5,912(<b>+3,612</b>) · 4위 <b>Lena Filyanova</b> 4,783 · 5위 <b>shizuka</b> 2,840 · '
          '6위 けっけ 1,560 · 7위 조성호 1,361 · 8위 Yıldız 1,143 · 9위 Kei 532 · 10위 <b>Jenny He 482</b> · 11위 sumaiya mahdia 445(마감 12-20 19:00 · <b>2일</b> 남음 · 상위 10위 준결승). '
          '<b>823일 연속</b> · <b>보석 462</b>(결제 0) · 하트 <b>5/5</b>. 점프 뒤 <code>/courses</code>에서 <b>일본어 카드</b>를 눌러 <b>일본어 코스 복귀 확인</b>(섹션 8 유닛 199 · 사이드바 「문자」). '
          '다음 회차는 <b>섹션 8 유닛 87</b>(<code>/lesson/unit/912/test</code>)부터. 리더보드 <code>downloads/duolingo/2026-12-17/리더보드_1900.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 18:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 18:00 정기 회차</b>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 9,324 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 9,524 XP</div>')

# 13) STATUS_VER
rep("var STATUS_VER = '20261217_1900';", "var STATUS_VER = '20261217_2130';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('9,524 count:', s.count('9,524'), '| 9,324 left:', s.count('9,324'))
print('-8,227:', s.count('-8,227'), '| -8,427 left:', s.count('-8,427'))
print('+3,612:', s.count('+3,612'), '| +3,412 left:', s.count('+3,412'))
