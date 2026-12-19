#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 15:30 정기 회차(체스 무료 점프 테스트 2회 통과: /lesson/unit/52/test·53/test → 유닛 20·21 잠금 해제, 유닛 22 테스트는 6/8에서 보류, 15:58 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 16,487 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 16,607 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 15:11 확인 <b>토너먼트 2위</b> · 16,487 XP<br>1위 Margo Bog 22,005(<b>-5,518</b>) · 3위 MTD 7,925(<b>+8,562</b>) · 하트 5/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 15:58 확인 <b>토너먼트 2위</b> · 16,607 XP<br>1위 Margo Bog 22,005(<b>-5,398</b>) · 3위 MTD 7,925(<b>+8,682</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 15:58 확인 <b>토너먼트 2위 · 16,607 XP</b>'
            '(15:11 16,487 → <b>+120</b>, 체스 무료 점프 테스트 2회 × +50 = +100 XP + 보너스) · '
            '1위와 <b>-5,398</b> · 3위와 <b>+8,682</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(617→777, 결제 0)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '15:30 정기 회차로 <b>체스 무료 점프 테스트 2회</b>를 통과했어요 — '
            '<b>유닛 20 「퀸 사용하기」</b>(<code>/lesson/unit/52/test</code> · 9문제) · '
            '<b>유닛 21 「폰 다수와 승격」</b>(<code>/lesson/unit/53/test</code> · 8문제) → <b>유닛 20~21 잠금 해제</b>(+100 XP). '
            '이어 <b>유닛 22 「대치」</b>(<code>/lesson/unit/54/test</code>) 점프 테스트는 8문제 중 6문제를 맞혔으나 7번째 승격 퍼즐에서 해법을 찾지 못해 종료(반영 없음). '
            '다음은 <b>체스 섹션 3 유닛 21</b> 시작 노드(남은 점프 링크는 유닛 22), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 16,487 XP</span>', '<span>토너먼트 2위 · 16,607 XP</span>')
rep('<span>825일 연속 · 보석 617</span>', '<span>825일 연속 · 보석 777</span>')

# 5) 점검 요약 머리
rep('<small>12.19 15:11 · 토너먼트 2위 16,487 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 15:58 · 토너먼트 2위 16,607 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>15:11 확인 · 16,487 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>15:58 확인 · 16,607 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>16,487 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>16,607 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-5,518</b>) · 3위 MTD 7,925(<b>+8,562</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-5,398</b>) · 3위 MTD 7,925(<b>+8,682</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (14:30 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">14:30 정기 회차('
new_line = ('            <p class="chk-li"><span class="mu">15:30 정기 회차(15:35~15:55 학습 · 15:58 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 2회 통과</b>(보석 0 · 각 +50 XP = +100 XP, 리더보드 반영 +120 XP) — '
            '① <b>유닛 20 「퀸 사용하기」</b>(<code>/lesson/unit/52/test</code> · 9문제) — 나이트 전개(Nc3 ×2 · Nh4-f5 · Na4-c5) · '
            '메이트 방어(Nh3-f4) · 비숍 전개(Bf1-d3 · Bc1-e3 · Bc1-e3 · Bf1-d3) → <b>유닛 20 잠금 해제</b> '
            '② <b>유닛 21 「폰 다수와 승격」</b>(<code>/lesson/unit/53/test</code> · 8문제) — 퀸 안전 이동(Qg2 · Qd2 · Qf2 · Qb7) · '
            '퀸 공격 나이트 포크(Nc5→Qxg4 · Ne4→Qxf4) · 룩-퀸 협공(Rf8→Qxd7) · 비숍 공격(Bd2→Nxc5) → <b>유닛 21 잠금 해제</b> '
            '③ <b>유닛 22 「대치」</b>(<code>/lesson/unit/54/test</code>) 점프 테스트는 8문제 중 6문제(패스폰 전진 g5→fxg5 · b5→axb5→b6→b7→b8=Q · '
            'h6→gxh6→h7→h8=Q · e6→dxe6→e7→e8=Q · Kb7→a8=Q→Kxa8 · Qxc7→Qxc7→d8=Q→Rxd8)를 맞혔지만 '
            '7번째 퍼즐(흑 Qa8·Re4, 백 a7 폰 승격 퍼즐)에서 해법을 찾지 못해(Qb1 · Qg3 · Qa5 모두 오답) 학습 종료 → <b>XP·잠금 해제 반영 없음</b>. '
            '유닛 20 테스트에서 오답 3회(Nf2 · Ng5 · Bc4)로 레슨 하트 일부 소모 후 완주, 계정 하트는 5/5 유지. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 리더보드 확인 · <b>토너먼트 2위 16,607 XP</b>(15:11 16,487 → <b>+120</b>) · '
            '1위 Margo Bog 22,005(<b>-5,398</b>) · 3위 MTD 7,925(<b>+8,682</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734 · '
            '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 Kei 1,791 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(617→777, 결제 0) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('14:30 회차 줄 앵커')

# 8) 상세 노트 추가 (14:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 15:30 정기 회차</b>(15:35~15:55 학습 · 15:58 리더보드 확인) — 토요일 오후 3시 30분 정기 회차예요. '
          '<b>+120 XP</b>(16,487 → 16,607)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '체스 코스에서 <b>무료 점프 테스트 2회</b>를 통과했어요(+50 × 2 = +100 XP, 리더보드 반영 +120 XP). '
          '① <b>유닛 20 「퀸 사용하기」</b>(<code>/lesson/unit/52/test</code>) 9문제 — 나이트 전개(Nc3 · Nc3 · Nh4-f5 · Na4-c5) · '
          '메이트 방어(Nh3-f4, g2 수비·퀸 공격; Nf2·Ng5 오답) · 비숍 전개(Bf1-d3, Bc1-e3, Bc1-e3, Bf1-d3; Bc4 오답) → <b>유닛 20 잠금 해제</b> '
          '(오답 3회로 레슨 하트 일부 소모 후 완주). '
          '② <b>유닛 21 「폰 다수와 승격」</b>(<code>/lesson/unit/53/test</code>) 8문제 — 퀸 안전 이동(Qg2 · Qd2 · Qf2 · Qb7) · '
          '나이트 포크(Nc5→Qxg4 · Ne4→Qxf4) · 룩-퀸 협공(Rf8→Qxd7) · 비숍 공격(Bd2→Nxc5) → <b>유닛 21 잠금 해제</b> (8문제 모두 첫 시도 정답). '
          '③ <b>유닛 22 「대치」</b>(<code>/lesson/unit/54/test</code>) 점프 테스트 — 8문제 중 6문제까지 정답: '
          '패스폰 g5→fxg5 · b5→axb5→b6→b7→b8=Q · h6→gxh6→h7→h8=Q · e6→dxe6→e7→e8=Q · Kb7→a8=Q→Kxa8 · Qxc7→Qxc7→d8=Q→Rxd8. '
          '7번째 퍼즐(백 Qe1·Ra1·a7 폰, 흑 Qa8·Re4·d5·e6·f7·g6·h7 폰, 힌트 «승격 칸을 공격하고, 승격시킨 다음, 다시 잡아라»)에서 '
          'Qb1 · Qg3 · Qa5를 시도했지만 모두 오답 처리되어 해법을 찾지 못한 채 학습 종료 → 이 테스트의 XP·유닛 22 잠금 해제는 반영되지 않았어요. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 15:58 리더보드 확인 결과 <b>2위 16,607 XP</b>(15:11 16,487 → <b>+120</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-5,398</b>) · 3위 <b>MTD</b> 7,925(<b>+8,682</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(617→777, 결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 3 유닛 21 「폰 다수와 승격」</b> 시작 노드(남은 점프 링크: 유닛 22 <code>/lesson/unit/54/test</code> · 유닛 23 <code>/lesson/unit/55/test</code>) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1530.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 14:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 14:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 16,487 XP 🦉</div>', '<div class="head-note">2위 · 16,607 XP 🦉</div>')
rep('현재 <b>2위 16,487 XP</b>(1위 Margo Bog 22,005와 <b>-5,518</b>, 3위 MTD 7,925와 <b>+8,562</b>)',
    '현재 <b>2위 16,607 XP</b>(1위 Margo Bog 22,005와 <b>-5,398</b>, 3위 MTD 7,925와 <b>+8,682</b>)')

# 10) 리더보드 표: 내 행 + 6·7위
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:75%"></i></div>
            </div>
            <div class="xp">16,487<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:75%"></i></div>
            </div>
            <div class="xp">16,607<small>XP</small></div>''')
rep('''            <div class="rk">6</div>
            <div class="who">
              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,915<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,885<small>XP</small></div>''',
    '''            <div class="rk">6</div>
            <div class="who">
              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">2,080<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">1,938<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 16,487 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 16,607 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 16,487 XP · 1위와 -5,518</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 16,607 XP · 1위와 -5,398</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 16,487 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 16,607 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 16,487 XP · 1위와 5,518 차 🦉'", "'토너먼트 2위 16,607 XP · 1위와 5,398 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 15:11 확인</div>', '<div class="cap">연속 스트릭 · 12-19 15:58 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 19</b>(잠금 해제 완료) 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 21</b> 「폰 다수와 승격」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 16,487 XP · 825일 · 12-19 15:11 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 16,607 XP · 825일 · 12-19 15:58 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 15:11 확인 토너먼트 2위 16,487 XP</b>(14:30 정기 회차 체스 무료 점프 테스트 4회 통과 +200 XP · 유닛 16~19 잠금 해제) · 1위 Margo Bog 22,005(<b>-5,518</b>) · 3위 MTD 7,925(<b>+8,562</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 19</li>',
    '<li><b>@꿍이</b> — <b>12-19 15:58 확인 토너먼트 2위 16,607 XP</b>(15:30 정기 회차 체스 무료 점프 테스트 2회 통과 +100 XP · 유닛 20~21 잠금 해제 · 유닛 22 테스트는 6/8에서 보류) · 1위 Margo Bog 22,005(<b>-5,398</b>) · 3위 MTD 7,925(<b>+8,682</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 21</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1511';", "var STATUS_VER = '20261219_1558';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('16,607:', s.count('16,607'), '| 16,487:', s.count('16,487'))
print('-5,398:', s.count('-5,398'), '| -5,518:', s.count('-5,518'))
print('+8,682:', s.count('+8,682'), '| +8,562:', s.count('+8,562'))
print('15:58:', s.count('15:58'), '| 15:11:', s.count('15:11'))
print('15:30 정기 회차:', s.count('15:30 정기 회차'))
print('777:', s.count('777'))
