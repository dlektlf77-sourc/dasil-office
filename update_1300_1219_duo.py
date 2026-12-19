#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 13:00 정기 회차(체스 무료 점프 테스트 4회 통과: 유닛 36·37·38·39 테스트 = 섹션 3 유닛 3~6 시험 통과 → 유닛 4~7 잠금 해제, 13:32 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 15,677 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 15,877 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 12:59 확인 <b>토너먼트 2위</b> · 15,677 XP<br>1위 Margo Bog 22,005(<b>-6,328</b>) · 3위 MTD 7,925(<b>+7,752</b>) · 하트 5/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 13:32 확인 <b>토너먼트 2위</b> · 15,877 XP<br>1위 Margo Bog 22,005(<b>-6,128</b>) · 3위 MTD 7,925(<b>+7,952</b>) · 하트 5/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 13:32 확인 <b>토너먼트 2위 · 15,877 XP</b>'
            '(12:59 15,677 → <b>+200</b> = 체스 점프 테스트 4회) · '
            '1위와 <b>-6,128</b> · 3위와 <b>+7,952</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '13:00 정기 회차로 <b>체스 무료 점프 테스트 4회</b>를 통과했어요 — '
            '<b>유닛 3 「캐슬링 방해 요소」</b>(<code>/lesson/unit/36/test</code>) · <b>유닛 4 「게임에서 핀 활용하기」</b>(<code>/lesson/unit/37/test</code>) · '
            '<b>유닛 5 「효과적인 폰 플레이」</b>(<code>/lesson/unit/38/test</code>) · <b>유닛 6 「필수 체크메이트」</b>(<code>/lesson/unit/39/test</code>) → '
            '<b>유닛 4~7 잠금 해제</b>(+200 XP). '
            '다음은 <b>체스 섹션 3 유닛 7 「스테일메이트 함정」</b> 시작 노드(«유닛 8(으)로 건너뜁니다» 점프 링크·섹션 4 점프 열려 있음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 15,677 XP</span>', '<span>토너먼트 2위 · 15,877 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 12:59 · 토너먼트 2위 15,677 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 13:32 · 토너먼트 2위 15,877 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>12:59 확인 · 15,677 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>13:32 확인 · 15,877 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>15,677 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>15,877 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,328</b>) · 3위 MTD 7,925(<b>+7,752</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,128</b>) · 3위 MTD 7,925(<b>+7,952</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (12:30 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">12:30 정기 회차('
new_line = ('            <p class="chk-li"><span class="mu">13:00 정기 회차(13:03~13:31 학습 · 13:32 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 4회 통과</b>(보석 0 · 각 +50 XP = +200 XP) — '
            '① <b>유닛 3 「캐슬링 방해 요소」</b>(<code>/lesson/unit/36/test</code> · 8문제) — 체크를 폰으로 막고 캐슬링(c3→O-O, d4→O-O, g3→O-O-O, Be2→O-O), 상대 캐슬링 봉쇄(Rfe1+, Nxg7+, Bh5+, Qh5+) → <b>유닛 4 「게임에서 핀 활용하기」 잠금 해제</b> '
            '② <b>유닛 4 「게임에서 핀 활용하기」</b>(<code>/lesson/unit/37/test</code> · 8문제) — Bf5→Bxd7+ · Bb5→Bxc6 · Re1→Rxe3 · Rg3→Rxg5 · Qxc3→e3→exd4 · Bxb3→Kd3→Kxc4 · Rg2→Bxf6→Bxg5 · Rb6→b5→bxc6 → <b>유닛 5 「효과적인 폰 플레이」 잠금 해제</b> '
            '③ <b>유닛 5 「효과적인 폰 플레이」</b>(<code>/lesson/unit/38/test</code> · 8문제) — e5(폰 체인 확장) · c3(체인 연결) · f3(체인 연결) · f8=Q# · f7→f8=Q# · e7→e8=Q · g7→g8=Q · Rb6→b5→bxc6 → <b>유닛 6 「필수 체크메이트」 잠금 해제</b> '
            '④ <b>유닛 6 「필수 체크메이트」</b>(<code>/lesson/unit/39/test</code> · 9문제) — Qg3# · Qb7# · Kf6→Qg7# · Kf7+→Qg8# · Rh8# · Rf7+→Rh8# · Rf6+→Qg7+→Rf8# · Ra6+→Rb7+→Ra8# · Rh1+→Rxh2+→Rxh3# → <b>유닛 7 「스테일메이트 함정」 잠금 해제</b>. '
            '일본어 코스 복귀(섹션 8 유닛 199) · 50초 이상 대기 후 리더보드 확인 · <b>토너먼트 2위 15,877 XP</b>(15,677 → +200) · '
            '1위 Margo Bog 22,005(<b>-6,128</b>) · 3위 MTD 7,925(<b>+7,952</b>) · '
            '보석 결제 0(617 그대로) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('12:30 회차 줄 앵커')

# 8) 상세 노트 추가 (12:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 13:00 정기 회차</b>(13:03~13:31 학습 · 13:32 리더보드 확인) — 토요일 낮 1시 정기 회차예요. '
          '<b>+200 XP</b>(15,677 → 15,877)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로), Super 팝업은 거절. '
          '체스 코스에서 <b>무료 점프 테스트 4회</b>를 잇달아 통과했어요(+50 × 4 = +200 XP). '
          '① <b>유닛 3 「캐슬링 방해 요소」</b>(<code>/lesson/unit/36/test</code>) 8문제 — 체크 차단·캐슬링: '
          'c2-c3(폰으로 비숍 체크 차단)→…→O-O · d3-d4(비숍 대각선 차단)→…→O-O · g2-g3(퀸 체크 차단+퀸 공격)→Qd8→O-O-O · Bf1-e2(비숍으로 체크 차단·전개)→d6→O-O · '
          '상대 캐슬링 봉쇄: Rfe1+(체크) · Nf5xg7+(체크) · Bf3-h5+(체크) · Qd1-h5+(체크) → <b>유닛 4 「게임에서 핀 활용하기」 잠금 해제</b> '
          '② <b>유닛 4 「게임에서 핀 활용하기」</b>(<code>/lesson/unit/37/test</code>) 8문제 — 핀: '
          'Bd3-f5(퀸 핀)→…→Bf5xd7+ · Bf1-b5(퀸 핀)→…→Bxb5xc6 · Rf1-e1(나이트 핀)→…→Re1xe3 · Rd3-g3(나이트 핀)→…→Rg3xg5 · Qa5xc3(비숍 포획·룩 핀)→Rf?→e2-e3→e3xd4 · '
          'Bd1xb3(룩 핀)→Nd4→Kd3→Nxb3→Kxc4 · Rf2-g2(비숍 핀)→f6→Bd4xf6→Kf7→Bxg5 · Rb8-b6(비숍 핀)→Ne7→b5→Kf5→bxc6 → <b>유닛 5 「효과적인 폰 플레이」 잠금 해제</b> '
          '③ <b>유닛 5 「효과적인 폰 플레이」</b>(<code>/lesson/unit/38/test</code>) 8문제 — 폰 체인·승격: '
          'e4-e5(폰 체인 확장·나이트 공격) · c2-c3(체인 연결고리) · f2-f3(체인 연결고리) · f7-f8=Q#(승격 메이트) · f6-f7→f8=Q# · e6-e7→e8=Q · g6-g7→g8=Q · '
          'Rb8-b6(비숍 핀)→Ne7→b4-b5→Kf5→b5xc6(비숍 포획) → <b>유닛 6 「필수 체크메이트」 잠금 해제</b> '
          '④ <b>유닛 6 「필수 체크메이트」</b>(<code>/lesson/unit/39/test</code>) 9문제 — 체크메이트 패턴: '
          'Qg7-g3# · Qe7-b7# · Kf6→Qg7# · Kf7+(디스커버드 체크)→Kh7→Qg8# · Rh4-h8#(사다리 메이트) · Rf2-f7+→Kd8→Rh6-h8# · '
          'Rf2-f6+→Kc7→Qg7+→Kc8→Rf8# · Ra2-a6+→Kg7→Rb5-b7+→Kf8→Ra6-a8# · Rg1-h1+→Rh2→Rxh2+→Rh3→Rxh3# → <b>유닛 7 「스테일메이트 함정」 잠금 해제</b>. '
          '일본어 코스(섹션 8 유닛 199)로 복귀하고 50초 이상 대기한 뒤 13:32 리더보드 확인 결과 <b>2위 15,877 XP</b>(12:59 15,677 → <b>+200</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-6,128</b>) · 3위 <b>MTD</b> 7,925(<b>+7,952</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,915 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 3 유닛 7 「스테일메이트 함정」</b> 시작 노드(«유닛 8(으)로 건너뜁니다» 점프 링크·섹션 4 점프 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1300.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 12:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 12:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 15,677 XP 🦉</div>', '<div class="head-note">2위 · 15,877 XP 🦉</div>')
rep('현재 <b>2위 15,677 XP</b>(1위 Margo Bog 22,005와 <b>-6,328</b>, 3위 MTD 7,925와 <b>+7,752</b>)',
    '현재 <b>2위 15,877 XP</b>(1위 Margo Bog 22,005와 <b>-6,128</b>, 3위 MTD 7,925와 <b>+7,952</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:71%"></i></div>
            </div>
            <div class="xp">15,677<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:72%"></i></div>
            </div>
            <div class="xp">15,877<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 15,677 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 15,877 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 15,677 XP · 1위와 -6,328</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 15,877 XP · 1위와 -6,128</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 15,677 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 15,877 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 15,677 XP · 1위와 6,328 차 🦉'", "'토너먼트 2위 15,877 XP · 1위와 6,128 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 12:59 확인</div>', '<div class="cap">연속 스트릭 · 12-19 13:32 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 3</b> 「캐슬링 방해 요소」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 7</b> 「스테일메이트 함정」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 15,677 XP · 825일 · 12-19 12:59 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 15,877 XP · 825일 · 12-19 13:32 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 12:59 확인 토너먼트 2위 15,677 XP</b>(12:30 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP · 유닛 25·섹션 3 유닛 1~3 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,328</b>) · 3위 MTD 7,925(<b>+7,752</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 3 「캐슬링 방해 요소」</li>',
    '<li><b>@꿍이</b> — <b>12-19 13:32 확인 토너먼트 2위 15,877 XP</b>(13:00 정기 회차 체스 무료 점프 테스트 4회 통과 +200 XP · 유닛 4~7 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,128</b>) · 3위 MTD 7,925(<b>+7,952</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 7 「스테일메이트 함정」</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1259';", "var STATUS_VER = '20261219_1332';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('15,877:', s.count('15,877'), '| 15,677:', s.count('15,677'))
print('-6,128:', s.count('-6,128'), '| -6,328:', s.count('-6,328'))
print('+7,952:', s.count('+7,952'), '| +7,752:', s.count('+7,752'))
print('13:32:', s.count('13:32'), '| 12:59:', s.count('12:59'))
print('13:00 정기 회차:', s.count('13:00 정기 회차'))
print('유닛 7 「스테일메이트 함정」:', s.count('유닛 7 「스테일메이트 함정」'))
