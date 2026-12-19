#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 11:50 집중 회차(체스 무료 점프 테스트 4회 통과: 유닛 20~23 → 유닛 21~24 잠금 해제, 12:22 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 15,227 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 15,427 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 11:10 확인 <b>토너먼트 2위</b> · 15,227 XP<br>1위 Margo Bog 22,005(<b>-6,778</b>) · 3위 MTD 7,925(<b>+7,302</b>) · 하트 5/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 12:22 확인 <b>토너먼트 2위</b> · 15,427 XP<br>1위 Margo Bog 22,005(<b>-6,578</b>) · 3위 MTD 7,925(<b>+7,502</b>) · 하트 5/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 12:22 확인 <b>토너먼트 2위 · 15,427 XP</b>'
            '(11:10 15,227 → <b>+200</b> = 체스 점프 테스트 4회) · '
            '1위와 <b>-6,578</b> · 3위와 <b>+7,502</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '11:50 집중 회차로 <b>체스 무료 점프 테스트 4회</b>를 통과했어요 — '
            '<b>유닛 20 「배터리」</b>(<code>/lesson/unit/27/test</code>) · <b>유닛 21 「오프라인 마무리하기」</b>'
            '(<code>/lesson/unit/28/test</code>) · <b>유닛 22 「포획을 평가」</b>(<code>/lesson/unit/29/test</code>) · '
            '<b>유닛 23 「기회 찾기」</b>(<code>/lesson/unit/30/test</code>) → <b>유닛 21~24 잠금 해제</b>(+200 XP). '
            '다음은 <b>체스 섹션 2 유닛 24 「전술 발견하기」</b> 시작 노드(«유닛 25(으)로 건너뜁니다» 열려 있음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
# 위 문단에서 유닛 21 이름은 실제 이름으로 교정
new_core = new_core.replace('오프라인 마무리하기', '오프닝 마무리하기')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 15,227 XP</span>', '<span>토너먼트 2위 · 15,427 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 11:10 · 토너먼트 2위 15,227 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 12:22 · 토너먼트 2위 15,427 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>11:10 확인 · 15,227 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>12:22 확인 · 15,427 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>15,227 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>15,427 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,778</b>) · 3위 MTD 7,925(<b>+7,302</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,578</b>) · 3위 MTD 7,925(<b>+7,502</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (10:30 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">10:30 정기 회차('
new_line = ('            <p class="chk-li"><span class="mu">11:50 집중 회차(11:50~12:20 학습 · 12:22 리더보드 확인): '
            '사용자 지시("오늘 빡세게 돌려야 되")로 즉시 진행 · 체스 코스 <b>무료 점프 테스트 4회 통과</b>(보석 0 · 각 +50 XP = +200 XP) — '
            '① <b>유닛 20 「배터리」</b> 마무리(<code>/lesson/unit/27/test</code> · 10문제) — Qd3(Bc2 대각선 배터리) · Qb7(Rg7 랭크 배터리) · Qh4(Rh6 파일 배터리) · '
            'Rde2→Kg8→Rxe7(배터리 설정 후 포획 — 오답 2회 재시도 후 «완벽한 레슨») · Bb5→Nc7→Bxd7+(퀸 포획) · Qb1→Rfc8→Rxb7(비숍 포획) · '
            'Rh8+ Kg7 R1h7# · Qxb7# · Qxd8+ Rxd8 Rxd8# · Rxa7# → <b>유닛 21 「오프닝 마무리하기」 잠금 해제</b> '
            '② <b>유닛 21 「오프닝 마무리하기」</b>(<code>/lesson/unit/28/test</code> · 8문제) — e4·d4(중앙 장악) · Qf3(캐슬링 후 퀸 개발) · Qe2(룩 연결 경로 비우기) · '
            'Bd3(비숍 이동으로 룩 연결) · 흑으로 e5·Nc6(중앙·기물 개발) · Bd7→O-O · Be7→O-O · c6→O-O(체크 차단 후 캐슬링 3회) → <b>유닛 22 「포획을 평가」 잠금 해제</b> '
            '③ <b>유닛 22 「포획을 평가」</b>(<code>/lesson/unit/29/test</code> · 10문제) — Rxf4(퀸 포획) · Bxf6(룩 포획) · Nxc5(퀸 포획) · fxg5(비숍 포획) · '
            'Bxd4 Bxd4 Qxd4 · Nxe4 Nxe4 Qxe4 · Nxe4 Nxe4 Qxe4 · Nxd6 Nxd6 Rxd6 · cxd5 cxd5 Bxd5+ · Bxd7 Bxd7 Rxd7(«점수가 낮은 기물로 먼저 포획») → '
            '<b>유닛 23 「기회 찾기」 잠금 해제</b> '
            '④ <b>유닛 23 「기회 찾기」</b>(<code>/lesson/unit/30/test</code> · 9문제) — Rh5# · Qc8+ Be8 Qxe8# · g4# · Qxa8(룩 포획) · Rxe6(비숍 포획) · '
            'Qxd4(퀸 포획) · Qxc4(나이트 포획) · Kd1→Rc4 bxc4(룩 공격 후 포획) · Qf3→Nc6 Qxc6+(체크·나이트 포획) → <b>유닛 24 「전술 발견하기」 잠금 해제</b>. '
            '일본어 코스 복귀(섹션 8 유닛 199) · 45초 이상 대기 후 리더보드 확인 · <b>토너먼트 2위 15,427 XP</b>(15,227 → +200) · '
            '보석 결제 0(617 그대로) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('10:30 회차 줄 앵커')

# 8) 상세 노트 추가 (10:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 11:50 집중 회차</b>(11:50~12:20 학습 · 12:22 리더보드 확인) — 사용자 지시("오늘 빡세게 돌려야 되")로 즉시 돌린 토요일 점심 집중 회차예요. '
          '<b>+200 XP</b>(15,227 → 15,427)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로), Super 팝업은 거절. '
          '직전 11:30 회차가 크레딧 소진으로 유닛 27 점프 테스트 4번 문제에서 멈춰 있었는데, 이번에 <b>체스 무료 점프 테스트 4회</b>를 잇달아 통과했어요. '
          '① <b>유닛 20 「배터리」</b>(<code>/lesson/unit/27/test</code>) 10문제 — «수직, 수평, 또는 대각선 배터리를 설정하세요» 1.Qd2-d3(Bc2 대각선) · 2.Qa6-b7(Rg7과 7랭크) · '
          '3.Qf6-h4(Rh6과 h파일) · «배터리를 설정하고 포획하세요» 4.Rd2-e2(Re6와 e파일 배터리) …Kg8 5.Re6xe7(폰 포획; 4번에서 R2xd6·Rexd6는 «정확하지 않네요»로 재시도) · '
          '5.Bd3-b5(Qa4와 배터리) …Nc7 6.Bb5xd7+(퀸 포획) · 6.Qc2-b1(Rb4와 b파일 배터리) …Rfc8 7.Rb4xb7(비숍 포획) · '
          '7. «배터리로 체크메이트» Rh6-h8+ Kg7 Rh1-h7# · 8.Qe4xb7#(Bg2 대각선 배터리) · 9.Qd4xd8+ Rxd8 Rxd8# · 10.Rd7xa7# → «완벽한 레슨이었어요!» → '
          '<b>유닛 21 「오프닝 마무리하기」 잠금 해제</b> '
          '(직전 11:30 회차가 유닛 27 점프 테스트 4번 문제에서 크레딧 소진으로 멈춘 뒤 이어서 완주) · '
          '② <b>유닛 21 「오프닝 마무리하기」</b>(<code>/lesson/unit/28/test</code>) 8문제 — 백 1.e4 …b6 2.d4 «좋아요» · «캐슬링한 다음은?» Qd1-f3 · '
          '«경로를 비워 룩들을 연결» Qd1-e2 · Bf1-d3(Bb5는 오답) · 흑으로 «오프닝 첫 목표» e7-e5 · «센터 장악 다음은?» Nb8-c6 · '
          '«체크를 차단하고 캐슬링» 3회(…Bd7→O-O · …Be7→O-O · …c6→O-O) → «완벽한 레슨이었어요!» → <b>유닛 22 「포획을 평가」 잠금 해제</b> · '
          '③ <b>유닛 22 「포획을 평가」</b>(<code>/lesson/unit/29/test</code>) 10문제 — «어느 방향으로 잡는 것이 가치가 있을까?» Rxf4(퀸) · Bxf6(룩) · Nxc5(퀸) · fxg5(비숍) · '
          '«점수가 낮은 기물로 먼저 포획해» Bxd4→Bxd4→Qxd4 · Nxe4→Nxe4→Qxe4 · Nxe4→Nxe4→Qxe4 · Nxd6→Nxd6→Rxd6 · cxd5→cxd5→Bxd5+ · Bxd7→Bxd7→Rxd7 → '
          '«완벽한 레슨이었어요!» → <b>유닛 23 「기회 찾기」 잠금 해제</b> · '
          '④ <b>유닛 23 「기회 찾기」</b>(<code>/lesson/unit/30/test</code>) 9문제 — «먼저 체크부터» Rh5# · «좋은 체크» Qc8+ Be8 Qxe8# · g4# · '
          '«최고의 포획» Qxa8(룩) · Rxe6(비숍) · Qxd4(퀸) · Qxc4(나이트) · «공격할 기회» Kd1→Rc4 bxc4(룩 포획) · «여기서 기물을 공격» Qf3→Nc6 Qxc6+(체크) → '
          '«완벽한 레슨이었어요!» → <b>유닛 24 「전술 발견하기」 잠금 해제</b>. '
          '일본어 코스(섹션 8 유닛 199)로 복귀하고 45초 이상 대기한 뒤 12:22 리더보드 확인 결과 <b>2위 15,427 XP</b>(11:10 15,227 → <b>+200</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-6,578</b>) · 3위 <b>MTD</b> 7,925(<b>+7,502</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,915 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 2 유닛 24 「전술 발견하기」</b> 시작 노드(«유닛 25(으)로 건너뜁니다» 점프 링크 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1150.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 10:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 10:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 15,227 XP 🦉</div>', '<div class="head-note">2위 · 15,427 XP 🦉</div>')
rep('현재 <b>2위 15,227 XP</b>(1위 Margo Bog 22,005와 <b>-6,778</b>, 3위 MTD 7,925와 <b>+7,302</b>)',
    '현재 <b>2위 15,427 XP</b>(1위 Margo Bog 22,005와 <b>-6,578</b>, 3위 MTD 7,925와 <b>+7,502</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:69%"></i></div>
            </div>
            <div class="xp">15,227<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:70%"></i></div>
            </div>
            <div class="xp">15,427<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 15,227 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 15,427 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 15,227 XP · 1위와 -6,778</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 15,427 XP · 1위와 -6,578</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 15,227 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 15,427 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 15,227 XP · 1위와 6,778 차 🦉'", "'토너먼트 2위 15,427 XP · 1위와 6,578 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 11:10 확인</div>', '<div class="cap">연속 스트릭 · 12-19 12:22 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 20</b> 「배터리」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 24</b> 「전술 발견하기」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 15,227 XP · 825일 · 12-19 11:10 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 15,427 XP · 825일 · 12-19 12:22 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 11:10 확인 토너먼트 2위 15,227 XP</b>(10:30 회차 체스 무료 점프 테스트 2회 통과 +110 XP · 유닛 19~20 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,778</b>) · 3위 MTD 7,925(<b>+7,302</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 20 「배터리」</li>',
    '<li><b>@꿍이</b> — <b>12-19 12:22 확인 토너먼트 2위 15,427 XP</b>(11:50 집중 회차 체스 무료 점프 테스트 4회 통과 +200 XP · 유닛 21~24 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,578</b>) · 3위 MTD 7,925(<b>+7,502</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 24 「전술 발견하기」</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1110';", "var STATUS_VER = '20261219_1222';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('15,427:', s.count('15,427'), '| 15,227:', s.count('15,227'))
print('-6,578:', s.count('-6,578'), '| -6,778:', s.count('-6,778'))
print('+7,502:', s.count('+7,502'), '| +7,302:', s.count('+7,302'))
print('12:22:', s.count('12:22'), '| 11:10:', s.count('11:10'))
print('11:50 집중 회차:', s.count('11:50 집중 회차'))
print('유닛 24 「전술 발견하기」:', s.count('유닛 24 「전술 발견하기」'))
