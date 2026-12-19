#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 14:30 정기 회차(체스 무료 점프 테스트 4회 통과: /lesson/unit/48·49·50·51/test → 유닛 16·17·18·19 잠금 해제, 15:11 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 16,287 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 16,487 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 14:42 확인 <b>토너먼트 2위</b> · 16,287 XP<br>1위 Margo Bog 22,005(<b>-5,718</b>) · 3위 MTD 7,925(<b>+8,362</b>) · 하트 5/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 15:11 확인 <b>토너먼트 2위</b> · 16,487 XP<br>1위 Margo Bog 22,005(<b>-5,518</b>) · 3위 MTD 7,925(<b>+8,562</b>) · 하트 5/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 15:11 확인 <b>토너먼트 2위 · 16,487 XP</b>'
            '(14:42 16,287 → <b>+200</b> = 체스 점프 테스트 4회 × +50) · '
            '1위와 <b>-5,518</b> · 3위와 <b>+8,562</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '14:30 정기 회차로 <b>체스 무료 점프 테스트 4회</b>를 통과했어요 — '
            '<b>유닛 16</b>(<code>/lesson/unit/48/test</code> · 8문제 체크·포크) · '
            '<b>유닛 17</b>(<code>/lesson/unit/49/test</code> · 8문제 드러난 체크·드러난 공격) · '
            '<b>유닛 18</b>(<code>/lesson/unit/50/test</code> · 8문제 약한 폰·핀 활용) · '
            '<b>유닛 19</b>(<code>/lesson/unit/51/test</code> · 8문제 오픈·세미 오픈 파일) → '
            '<b>유닛 16~19 잠금 해제</b>(+200 XP). '
            '다음은 <b>체스 섹션 3 유닛 19</b>(이번 회차에 잠금 해제) 시작 노드, 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 16,287 XP</span>', '<span>토너먼트 2위 · 16,487 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 14:42 · 토너먼트 2위 16,287 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 15:11 · 토너먼트 2위 16,487 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>14:42 확인 · 16,287 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>15:11 확인 · 16,487 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>16,287 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>16,487 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-5,718</b>) · 3위 MTD 7,925(<b>+8,362</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-5,518</b>) · 3위 MTD 7,925(<b>+8,562</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (14:00 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">14:00 정기 회차('
new_line = ('            <p class="chk-li"><span class="mu">14:30 정기 회차(14:45~15:08 학습 · 15:11 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 4회 통과</b>(보석 0 · 각 +50 XP = +200 XP) — '
            '① <b>유닛 16</b>(<code>/lesson/unit/48/test</code> · 8문제) — 체크·포크: '
            'Qa4+→(…Qd7)→Qxe4 · Ne5+→(…Ke7)→Nxg6+ · Ba4+→(…Kc7)→Bxe8 · Re8+→(…Qxe8)→Rxe8+ · '
            'Bb5→(…O-O)→Bxc6 · b4→(…Nc4)→Bxc4 · Qe5→(…f6)→Qxb8 · Re2→(…Bh4)→Re8+→(…Bd8)→Rxd8# → <b>유닛 16 잠금 해제</b> '
            '② <b>유닛 17</b>(<code>/lesson/unit/49/test</code> · 8문제) — 드러난 체크·드러난 공격: '
            'c5+→(…Ke5)→cxd6 · b6+→(…Ka5)→bxa7 · Rf2→(…Rxb2)→Rxb2 · Rd1→(…Kc6)→Rxb1 · Bxf5+→(…Kd8)→Rxh8 · '
            'Bh5+→(…Ke7)→Rxe3 · cxd7→(…Rxd7)→Rxc8+ · c5+→(…Kxc5)→Bxa6 → <b>유닛 17 잠금 해제</b> '
            '③ <b>유닛 18</b>(<code>/lesson/unit/50/test</code> · 8문제) — 약한 폰·핀 활용: '
            'Kd5→(…Kf7)→Kxd6 · Rb1→(…Kg6)→Rxb7 · Rg1→(…Ke7)→Rxg6 · Bb3→(…Kf8)→Bxd5 · Re2+→(…Kd4)→Rxe7 · '
            'Nf5+→(…Kg6)→Nxe3 · Bb4+→(…Kd7)→Bxf8 · Qd5+→(…Kh8)→Qxa8 → <b>유닛 18 잠금 해제</b> '
            '④ <b>유닛 19</b>(<code>/lesson/unit/51/test</code> · 8문제) — 오픈·세미 오픈 파일: '
            'Rb1(열린 b파일) · Rh1(열린 h파일) · Rd1(열린 d파일) · Ra1(열린 a파일) · Re1(세미 오픈 e파일) · Rh1(세미 오픈 h파일) · '
            'Rc1→(…Rac8)→Rxc5 · Rg1→(…Kg7)→Rxg5 → <b>유닛 19 잠금 해제</b>. '
            '유닛 17 테스트에서 1회 오답(Bf3)으로 레슨 하트 1개 소모(레슨 2/3 → 이후 완주), 계정 하트는 5/5 유지. '
            '일본어 코스(섹션 8) 복귀 · 45초 이상 대기 후 리더보드 확인 · <b>토너먼트 2위 16,487 XP</b>(16,287 → +200) · '
            '1위 Margo Bog 22,005(<b>-5,518</b>) · 3위 MTD 7,925(<b>+8,562</b>) · '
            '보석 결제 0(617 그대로) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('14:00 회차 줄 앵커')

# 8) 상세 노트 추가 (14:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 14:30 정기 회차</b>(14:45~15:08 학습 · 15:11 리더보드 확인) — 토요일 오후 2시 30분 정기 회차예요. '
          '<b>+200 XP</b>(16,287 → 16,487)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로), Super 팝업은 거절. '
          '체스 코스에서 <b>무료 점프 테스트 4회</b>를 잇달아 통과했어요(+50 × 4 = +200 XP). '
          '① <b>유닛 16</b>(<code>/lesson/unit/48/test</code>) 8문제 — 체크·포크: '
          'Qa4+(체크·e4 나이트 공격)→Qxe4 · Ne5+(d7 킹·g6 퀸 포크)→Nxg6+ · Ba4+(c6 킹 체크·e8 비숍 공격)→Bxe8 · '
          'Re8+(…Qxe8)→Rxe8+ · Bb5(퀸 공격·a4 폰 받침)→(…O-O)Bxc6 · b4(a5 나이트 공격)→(…Nc4)Bxc4 · '
          'Qe5(비숍 d4와 같은 대각선·g7 메이트 태세)→(…f6)Qxb8 · Re2(비숍 공격)→(…Bh4)Re8+→(…Bd8)Rxd8# → <b>유닛 16 잠금 해제</b> '
          '② <b>유닛 17</b>(<code>/lesson/unit/49/test</code>) 8문제 — 드러난 체크·드러난 공격: '
          'c5+(드러난 체크)→(…Ke5)cxd6 · b6+(드러난 체크)→(…Ka5)bxa7 · Rf2(d2 룩 공격)→(…Rxb2)Rxb2 · '
          'Rd1(b1 룩 공격)→(…Kc6)Rxb1 · Bxf5+(드러난 룩 공격)→(…Kd8)Rxh8 · Bh5+(체크·드러난 퀸 공격)→(…Ke7)Rxe3 · '
          'cxd7(드러난 공격)→(…Rxd7)Rxc8+ · c5+(드러난 공격)→(…Kxc5)Bxa6 → <b>유닛 17 잠금 해제</b> '
          '(이 테스트에서 Bf3?를 시도했다가 오답 — …Qxf3 위협을 간과, 레슨 하트 1개 소모 후 Bh5+로 다시 풀어 완주). '
          '③ <b>유닛 18</b>(<code>/lesson/unit/50/test</code>) 8문제 — 약한 폰·핀 활용: '
          'Kd5→(…Kf7)Kxd6 · Rb1(b7 약한 폰 공격)→(…Kg6)Rxb7 · Rg1(g6 약한 폰 공격)→(…Ke7)Rxg6 · '
          'Bb3(d5 폰을 g8 킹에 핀)→(…Kf8)Bxd5 · Re2+(e파일 핀)→(…Kd4)Rxe7 · Nf5+(킹·룩 포크)→(…Kg6)Nxe3 · '
          'Bb4+(f8 나이트 스큐어)→(…Kd7)Bxf8 · Qd5+(a8 룩·킹 포크)→(…Kh8)Qxa8 → <b>유닛 18 잠금 해제</b> '
          '④ <b>유닛 19</b>(<code>/lesson/unit/51/test</code>) 8문제 — 오픈·세미 오픈 파일(룩 이동): '
          'Rb1(열린 b파일) · Rh1(열린 h파일) · Rd1(열린 d파일) · Ra1(열린 a파일) · Re1(세미 오픈 e파일) · Rh1(세미 오픈 h파일) · '
          'Rc1→(…Rac8)Rxc5 · Rg1→(…Kg7)Rxg5 → <b>유닛 19 잠금 해제</b>. '
          '일본어 코스(섹션 8)로 복귀하고 45초 이상 대기한 뒤 15:11 리더보드 확인 결과 <b>2위 16,487 XP</b>(14:42 16,287 → <b>+200</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-5,518</b>) · 3위 <b>MTD</b> 7,925(<b>+8,562</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,915 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 3 유닛 19</b>(이번 회차에 잠금 해제 · 다음 점프 링크 있음) · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1430.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 14:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 14:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 16,287 XP 🦉</div>', '<div class="head-note">2위 · 16,487 XP 🦉</div>')
rep('현재 <b>2위 16,287 XP</b>(1위 Margo Bog 22,005와 <b>-5,718</b>, 3위 MTD 7,925와 <b>+8,362</b>)',
    '현재 <b>2위 16,487 XP</b>(1위 Margo Bog 22,005와 <b>-5,518</b>, 3위 MTD 7,925와 <b>+8,562</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:74%"></i></div>
            </div>
            <div class="xp">16,287<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:75%"></i></div>
            </div>
            <div class="xp">16,487<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 16,287 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 16,487 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 16,287 XP · 1위와 -5,718</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 16,487 XP · 1위와 -5,518</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 16,287 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 16,487 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 16,287 XP · 1위와 5,718 차 🦉'", "'토너먼트 2위 16,487 XP · 1위와 5,518 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 14:42 확인</div>', '<div class="cap">연속 스트릭 · 12-19 15:11 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 15</b> 「강제 수」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 19</b>(잠금 해제 완료) 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 16,287 XP · 825일 · 12-19 14:42 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 16,487 XP · 825일 · 12-19 15:11 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 14:42 확인 토너먼트 2위 16,287 XP</b>(14:00 정기 회차 체스 무료 점프 테스트 4회 통과 +200 XP · 유닛 12~15 잠금 해제) · 1위 Margo Bog 22,005(<b>-5,718</b>) · 3위 MTD 7,925(<b>+8,362</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 15 「강제 수」</li>',
    '<li><b>@꿍이</b> — <b>12-19 15:11 확인 토너먼트 2위 16,487 XP</b>(14:30 정기 회차 체스 무료 점프 테스트 4회 통과 +200 XP · 유닛 16~19 잠금 해제) · 1위 Margo Bog 22,005(<b>-5,518</b>) · 3위 MTD 7,925(<b>+8,562</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 19</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1442';", "var STATUS_VER = '20261219_1511';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('16,487:', s.count('16,487'), '| 16,287:', s.count('16,287'))
print('-5,518:', s.count('-5,518'), '| -5,718:', s.count('-5,718'))
print('+8,562:', s.count('+8,562'), '| +8,362:', s.count('+8,362'))
print('15:11:', s.count('15:11'), '| 14:42:', s.count('14:42'))
print('14:30 정기 회차:', s.count('14:30 정기 회차'))
