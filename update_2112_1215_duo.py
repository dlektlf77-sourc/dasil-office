#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-15 21:00 듀오링고 회차 (21:12 리더보드 확인)
import io

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < count:
        miss.append(old[:80])
        return False
    s = s.replace(old, new, count)
    return True


def between(a, b, new):
    global s
    i = s.find(a)
    j = s.find(b, i + 1) if i >= 0 else -1
    if i < 0 or j < 0:
        miss.append('between:' + a[:50])
        return False
    s = s[:i] + new + s[j:]
    return True


STAMP_SHORT = '12.15 21:12'
STAMP_LONG = '2026.12.15 21:12'

# 1) 헤더·버전
rep('SNAPSHOT · 12.15 19:00', 'SNAPSHOT · ' + STAMP_SHORT)
rep("var STATUS_VER = '20261215_1900';", "var STATUS_VER = '20261215_2112';")
rep('<span>5개 방 · 12.15 15:50 기준</span>', '<span>5개 방 · 12.15 21:12 기준</span>')

# 2) 히어로 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 5,754 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 5,819 XP</span>')

# 3) 대표 카드
rep('<div class="m">12-15 18:52 확인 <b>토너먼트 2위</b> · 5,754 XP<br>1위 Margo Bog 13,110(<b>-7,356</b>) · 3위 Lena Filyanova 2,559(<b>+3,195</b>) · 하트 4/5 · 보석 443 · 821일</div>',
    '<div class="m">12-15 21:12 확인 <b>토너먼트 2위</b> · 5,819 XP<br>1위 Margo Bog 13,110(<b>-7,291</b>) · 3위 Lena Filyanova 2,579(<b>+3,240</b>) · 하트 5/5 · 보석 443 · 821일</div>')

between('🦉 <b>오늘의 핵심</b> · 18:52 리더보드', '</p>',
        '🦉 <b>오늘의 핵심</b> · 21:12 확인 <b>토너먼트 2위 · 5,819 XP</b>(18:52 5,754 → <b>+65</b>, 21시 회차 영어 점프 <b>1회</b> 완주) · 1위와 <b>-7,291</b> · 3위와 <b>+3,240</b>예요. 1위 Margo Bog 13,110은 04:15 이후 <b>줄곧 그대로</b>, 3위 Lena Filyanova 2,579 · 4위 MTD 2,057로 3위권은 안전해요 — 12-20 19:00 마감까지 <b>4일</b>, 이번 주 1위 탈환은 사실상 어려워 <b>2위·상위 10위 준결승 사수</b>가 목표예요. <b>821일 연속 · 보석 443</b>(결제 0) · 하트 <b>5/5</b>. 영어 점프는 이제 <b>섹션 8 유닛 17</b>부터 이어가요.</p>')

# 4) kv 칩
rep('<span>토너먼트 2위 · 5,754 XP</span>', '<span>토너먼트 2위 · 5,819 XP</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 5/5 · 12-20 마감</span>')

# 5) 점검 요약
rep('<small>12.15 19:00 · 토너먼트 2위 5,754 XP · 821일 · 하트 4/5</small>',
    '<small>12.15 21:12 · 토너먼트 2위 5,819 XP · 821일 · 하트 5/5</small>')
rep('<h3><span class="n">4</span>듀오링고<small>18:52 확인</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>21:12 확인</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>5,754 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>5,819 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 13,110(<b>-7,356</b>) · 3위 Lena Filyanova 2,559(<b>+3,195</b>) · 4위 MTD 2,037 · 5위 けっけ 1,101</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 13,110(<b>-7,291</b>) · 3위 Lena Filyanova 2,579(<b>+3,240</b>) · 4위 MTD 2,057 · 5위 shizuka 1,640</p>')
rep('<p class="chk-li"><b>821일</b> 연속 · 보석 <b>443</b> · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(5일 남음 · 상위 10위 준결승)</p>',
    '<p class="chk-li"><b>821일</b> 연속 · 보석 <b>443</b> · 하트 <b>5/5</b> · 마감 <b>12-20 19:00</b>(4일 남음 · 상위 10위 준결승)</p>')
rep('<p class="chk-li"><span class="mu">19:00 브리핑 확인: 18:52 리더보드 재확인',
    '<p class="chk-li"><span class="mu">21:00 회차: 영어 점프 테스트 1회 완주(+50 XP — 섹션 8 유닛 16) · 2위 5,819 XP(+65) · 보석 443 그대로(결제 0) · 하트 5/5 · 마감 「계속하기」 로딩 정지로 1차 시도는 XP 미반영, 재도전으로 완주 · 학습 뒤 일본어 코스 복귀 확인 · 오늘의 퀘스트 3종 완료</span></p>\n            <p class="chk-li"><span class="mu">19:00 브리핑 확인: 18:52 리더보드 재확인')

# 6) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 5,754 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 5,819 XP!</span>')
rep('<span class="desc">821일 연속 · 토너먼트 2위 5,754 XP · 1위와 -7,356</span>',
    '<span class="desc">821일 연속 · 토너먼트 2위 5,819 XP · 1위와 -7,291</span>')

# 7) 듀오링고 탭
rep('<div class="head-note">2위 · 5,754 XP 🦉</div>', '<div class="head-note">2위 · 5,819 XP 🦉</div>')
rep('현재 <b>2위 5,754 XP</b>(1위 Margo Bog 13,110와 <b>-7,356</b>, 3위 Lena Filyanova 2,559와 <b>+3,195</b>)',
    '현재 <b>2위 5,819 XP</b>(1위 Margo Bog 13,110와 <b>-7,291</b>, 3위 Lena Filyanova 2,579와 <b>+3,240</b>)')
rep('''<div class="nm">다율</div>
              <div class="bar"><i style="width:44%"></i></div>
            </div>
            <div class="xp">5,754<small>XP</small></div>''',
    '''<div class="nm">다율</div>
              <div class="bar"><i style="width:45%"></i></div>
            </div>
            <div class="xp">5,819<small>XP</small></div>''')
rep('''<div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:20%"></i></div>
            </div>
            <div class="xp">2,559<small>XP</small></div>''',
    '''<div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:20%"></i></div>
            </div>
            <div class="xp">2,579<small>XP</small></div>''')
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 443개 · 토너먼트 2위 5,754 XP · 12-15 15:50 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 443개 · 토너먼트 2위 5,819 XP · 12-15 21:12 기준</p>')

# 8) 회차 노트 추가
NEW_NOTE = ('<p class="note">🆕 <b>12-15 21:00 정기 회차</b>(21:02~21:12) — 아직 열려 있던 <b>영어 점프 테스트</b> <b>1회</b>를 <b>보석 0개</b>로 완주했어요'
            '(<code>/lesson/unit/841/test</code> = <b>섹션 8 유닛 16</b>, <b>+50 XP</b>). '
            '1차 시도는 진도 100%까지 가서 마지막 <b>「계속하기」가 로딩으로 굳는</b> 웹 장애에 걸려 XP가 반영되지 않았고(새로고침 뒤 학습 화면에 유닛 16이 그대로 남아 있었어요), '
            '<b>재도전해 완주</b>하니 XP가 정상 적립됐어요. 스토어·퀘스트에 <b>무료 2배 XP 부스트는 없었고</b>, 오늘의 퀘스트 3종(50 XP·15분 학습·레슨 5개)은 <b>모두 완료</b> 상태예요. '
            '21:12 리더보드 확인 결과 <b>2위 5,819 XP</b>(18:52 5,754 → <b>+65</b>) · 1위 <b>Margo Bog минхоша and Lixx</b> 13,110(<b>-7,291</b>, 04:15 이후 변화 없음) · '
            '3위 <b>Lena Filyanova</b> 2,579(<b>+3,240</b>) · 4위 MTD 2,057 · 5위 shizuka 1,640 · 6위 けっけ 1,101 · 7위 조성호 1,043 · 8위 Kei 443 · 9위 sumaiya mahdia 223 · 10위 Yıldız 198(마감 12-20 19:00, <b>4일</b>). '
            '<b>보석 443 그대로</b>(결제 0) · <b>821일 연속 스트릭</b> · 하트 <b>5/5</b>. '
            '학습 뒤 <code>/courses</code>에서 <b>일본어 코스로 복귀 확인</b>(제목 「… 일본어 과정을 배워보세요」· 사이드바 「문자」· 섹션 8 유닛 199 화면). '
            '다음 후보: <b>섹션 8 유닛 17 점프</b>(<code>/learn</code> «유닛 17(으)로 건너뜁니다») · 유닛 18 · 체스 점프. '
            '이번 회차 영작·조립 확인분: «느린 과정이에요»=<b>It\'s a slow process.</b> · «모든 사람은 자신의 권리를 위해 나서야 한다»=<b>Everyone should stand up for their rights.</b> · '
            '«우리는 절차를 더 쉽게 만들려고 노력하고 있어요»=<b>We are trying to make the process easier.</b> · «아, 그거 소용없었네!»=<b>Oh, that was useless!</b> · '
            '«충전기 없이는 기기가 쓸모가 없다»=<b>Without a charger, the device is useless.</b> '
            '리더보드 <code>downloads/duolingo/2026-12-15/리더보드_2100.png</code>.</p>\n        ')
rep('<p class="note">🆕 <b>12-15 18:00 정기 회차</b>', NEW_NOTE + '<p class="note">🆕 <b>12-15 18:00 정기 회차</b>')

# 9) 셋톡 요약 카드
rep('<small>2026-12-15 19:00 기준 · @꿍이 최신</small>', '<small>2026-12-15 21:12 기준 · @꿍이 최신</small>')
rep('<li><b>@꿍이</b> — <b>12-15 18:52 확인 토너먼트 2위 5,754 XP</b>(18:01~18:26 영어 점프 테스트 <b>4회</b> 완주 · 섹션 8 유닛 12~15 · 각 +50) · <b>821일 연속 스트릭</b> · 1위 13,110(<b>-7,356</b>) · 3위 Lena Filyanova 2,559(<b>+3,195</b>) · 보석 <b>443</b>(결제 0) · 하트 <b>4/5</b> · 마감 12-20 19:00(5일)</li>',
    '<li><b>@꿍이</b> — <b>12-15 21:12 확인 토너먼트 2위 5,819 XP</b>(21:02~21:12 영어 점프 테스트 <b>1회</b> 완주 · 섹션 8 유닛 16 · +50) · <b>821일 연속 스트릭</b> · 1위 13,110(<b>-7,291</b>) · 3위 Lena Filyanova 2,579(<b>+3,240</b>) · 보석 <b>443</b>(결제 0) · 하트 <b>5/5</b> · 마감 12-20 19:00(4일)</li>')

# 10) 우편함 로테이션
rep("['owl', '821일 연속 스트릭! 토너먼트는 2위 5,754 XP · 3위와 +3,195 · 보석 443 🦉', 44],",
    "['owl', '821일 연속 스트릭! 토너먼트는 2위 5,819 XP · 3위와 +3,240 · 보석 443 🦉', 45],")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', s != orig)
print('missing:', len(miss))
for m in miss:
    print('  MISS', m)
