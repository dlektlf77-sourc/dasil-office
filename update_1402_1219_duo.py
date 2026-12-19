#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 13:30 정기 회차(체스 무료 점프 테스트 4회 통과: 유닛 40·41·42·43 테스트 = 섹션 3 유닛 8~11 시험 통과 → 유닛 8~11 잠금 해제, 14:01 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 15,877 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 16,087 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 13:32 확인 <b>토너먼트 2위</b> · 15,877 XP<br>1위 Margo Bog 22,005(<b>-6,128</b>) · 3위 MTD 7,925(<b>+7,952</b>) · 하트 5/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 14:02 확인 <b>토너먼트 2위</b> · 16,087 XP<br>1위 Margo Bog 22,005(<b>-5,918</b>) · 3위 MTD 7,925(<b>+8,162</b>) · 하트 5/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 14:02 확인 <b>토너먼트 2위 · 16,087 XP</b>'
            '(13:32 15,877 → <b>+210</b> = 체스 점프 테스트 4회 + 보너스) · '
            '1위와 <b>-5,918</b> · 3위와 <b>+8,162</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '13:30 정기 회차로 <b>체스 무료 점프 테스트 4회</b>를 통과했어요 — '
            '<b>유닛 8</b>(<code>/lesson/unit/40/test</code>) · <b>유닛 9</b>(<code>/lesson/unit/41/test</code>) · '
            '<b>유닛 10 「퀸의 갬빗」</b>(<code>/lesson/unit/42/test</code>) · <b>유닛 11 「메이트 방어 또는 가로막기」</b>(<code>/lesson/unit/43/test</code>) → '
            '<b>유닛 8~11 잠금 해제</b>(+210 XP). '
            '다음은 <b>체스 섹션 3 유닛 11 「메이트 방어 또는 가로막기」</b> 시작 노드(«유닛 12(으)로 건너뜁니다» 점프 링크·섹션 4 점프 열려 있음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 15,877 XP</span>', '<span>토너먼트 2위 · 16,087 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 13:32 · 토너먼트 2위 15,877 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 14:02 · 토너먼트 2위 16,087 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>13:32 확인 · 15,877 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>14:02 확인 · 16,087 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>15,877 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>16,087 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,128</b>) · 3위 MTD 7,925(<b>+7,952</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-5,918</b>) · 3위 MTD 7,925(<b>+8,162</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (13:00 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">13:00 정기 회차('
new_line = ('            <p class="chk-li"><span class="mu">13:30 정기 회차(13:37~13:59 학습 · 14:01 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 4회 통과</b>(보석 0 · 각 +50 XP = +200 XP, 리더보드 반영 +210 XP) — '
            '① <b>유닛 8</b>(<code>/lesson/unit/40/test</code> · 8문제) — 스테일메이트 함정: '
            'Kb7xa8(룩 포획 → 스테일메이트) · Ra1xg1(퀸 포획 → 스테일메이트) · Bf6xa1(퀸 포획 → 스테일메이트) · Nb3xa1(퀸 포획 → 스테일메이트) · '
            'Qe2-g2# · Qg7-g3# · Kh5-h6→Kg8→Qg7# · Kb5-a6→Kb8→Qd7-d8#(Qc7?? 스테일메이트 함정 회피) → <b>유닛 8 잠금 해제</b> '
            '② <b>유닛 9</b>(<code>/lesson/unit/41/test</code> · 8문제) — 수비자 제거: '
            'Qd5xc5+→d6→Qxf2 · Ng4xf6+→gxf6→Re1xe8+ · Nf3-g5→Qe8→Qd1xb3 · h2-h3→Nf6→Rf1xf2 · Rg7xg4+→Ka3→Kg2xf3 · Bc7-d6→Qa7→Qh5xe8+ · d4-d5→Nc7→Ke3xf4 · Bf4xe5+→Kxe5→Rc2xc6 → <b>유닛 9 잠금 해제</b> '
            '③ <b>유닛 10 「퀸의 갬빗」</b>(<code>/lesson/unit/42/test</code>) — 개념 복습+솔로: 1.d4 d5 2.c4 c6 3.Nc3 Nf6 4.Nf3 e6 5.Bg5 h6 6.Bh4 dxc4 7.e4! g5 8.Bg3(«퀸즈 갬빗의 정석·무결점 플레이») → <b>유닛 10 잠금 해제</b> '
            '④ <b>유닛 11 「메이트 방어 또는 가로막기」</b>(<code>/lesson/unit/43/test</code> · 9문제) — 메이트 방지: '
            'Re1xe2 · Rh2xh5(퀸 포획) · Qd2xd4(퀸 포획) · Qd2xd5(퀸 포획) · Qd1xd4(나이트 포획) · Kf1-e2(승격 차단) · Kd6-e7(메이트 차단) · Kh1-g2(승격 메이트 차단) · Kd4-d5(메이트 회피) → <b>유닛 11 잠금 해제</b>. '
            '일본어 코스 복귀(섹션 8 유닛 199) · 45초 이상 대기 후 리더보드 확인 · <b>토너먼트 2위 16,087 XP</b>(15,877 → +210) · '
            '1위 Margo Bog 22,005(<b>-5,918</b>) · 3위 MTD 7,925(<b>+8,162</b>) · '
            '보석 결제 0(617 그대로) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('13:00 회차 줄 앵커')

# 8) 상세 노트 추가 (13:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 13:30 정기 회차</b>(13:37~13:59 학습 · 14:01 리더보드 확인) — 토요일 낮 1시 30분 정기 회차예요. '
          '<b>+210 XP</b>(15,877 → 16,087)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로), Super 팝업은 거절. '
          '체스 코스에서 <b>무료 점프 테스트 4회</b>를 잇달아 통과했어요(+50 × 4 = +200 XP, 보너스 +10). '
          '① <b>유닛 8</b>(<code>/lesson/unit/40/test</code>) 8문제 — 스테일메이트 함정: '
          '기물이 부족한 상황에서 스테일메이트 강제 — Kb7xa8(룩 포획) · Ra1xg1(퀸 포획) · Bf6xa1(퀸 포획) · Nb3xa1(퀸 포획) · '
          '체크메이트로 마무리(스테일메이트 금지) — Qe2-g2# · Qg7-g3# · Kh5-h6→Kg8→Qg7# · Kb5-a6→Kb8→Qd7-d8#(1.Qc7??은 스테일메이트·«느린 메이트가 스테일메이트보다 낫다») → <b>유닛 8 잠금 해제</b> '
          '② <b>유닛 9</b>(<code>/lesson/unit/41/test</code>) 8문제 — 수비 기물 제거·쫓아내고 포획: '
          'Qd5xc5+→d6→Qd?→Qxf2(비숍·나이트 포획) · Ng4xf6+→gxf6→Re1xe8+(나이트 제거 후 룩 포획) · Nf3-g5(퀸 공격)→Qe8→Qd1xb3(나이트 포획) · '
          'h2-h3(나이트 공격)→Nf6→Rf1xf2(비숍 포획) · Rg7xg4+(폰 포획)→Ka3→Kg2xf3(룩 포획) · Bc7-d6(퀸 공격)→Qa7→Qh5xe8+(룩 포획) · '
          'd4-d5(나이트 공격)→Nc7→Ke3xf4(룩 포획) · Bf4xe5+→Kxe5→Rc2xc6(룩 포획) → <b>유닛 9 잠금 해제</b> '
          '③ <b>유닛 10 「퀸의 갬빗」</b>(<code>/lesson/unit/42/test</code>) — 개념 복습(1.d4 d5 2.c4) · 솔로(1.d4 d5 2.c4 c6 3.Nc3 Nf6 4.Nf3 e6 5.Bg5 h6 6.Bh4 dxc4 7.e4! g5 8.Bg3) — '
          '«퀸즈 갬빗의 정석이었어. 무결점 플레이였네.» → <b>유닛 10 잠금 해제</b> '
          '④ <b>유닛 11 「메이트 방어 또는 가로막기」</b>(<code>/lesson/unit/43/test</code>) 9문제 — 메이트 위협 제거·방어: '
          'Re1xe2(룩 포획) · Rh2xh5(퀸 포획) · Qd2xd4(퀸 포획) · Qd2xd5(퀸 포획) · Qd1xd4(나이트 포획) · Kf1-e2(폰 승격 차단) · '
          'Kd6-e7(…Bb4# 메이트 차단) · Kh1-g2(…f1=Q# 차단) · Kd4-d5(…Rd3# 회피) → <b>유닛 11 잠금 해제</b>. '
          '일본어 코스(섹션 8 유닛 199)로 복귀하고 45초 이상 대기한 뒤 14:01 리더보드 확인 결과 <b>2위 16,087 XP</b>(13:32 15,877 → <b>+210</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-5,918</b>) · 3위 <b>MTD</b> 7,925(<b>+8,162</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,915 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 3 유닛 11 「메이트 방어 또는 가로막기」</b> 시작 노드(«유닛 12(으)로 건너뜁니다» 점프 링크·섹션 4 점프 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1330.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 13:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 13:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 15,877 XP 🦉</div>', '<div class="head-note">2위 · 16,087 XP 🦉</div>')
rep('현재 <b>2위 15,877 XP</b>(1위 Margo Bog 22,005와 <b>-6,128</b>, 3위 MTD 7,925와 <b>+7,952</b>)',
    '현재 <b>2위 16,087 XP</b>(1위 Margo Bog 22,005와 <b>-5,918</b>, 3위 MTD 7,925와 <b>+8,162</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:72%"></i></div>
            </div>
            <div class="xp">15,877<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:73%"></i></div>
            </div>
            <div class="xp">16,087<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 15,877 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 16,087 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 15,877 XP · 1위와 -6,128</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 16,087 XP · 1위와 -5,918</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 15,877 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 16,087 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 15,877 XP · 1위와 6,128 차 🦉'", "'토너먼트 2위 16,087 XP · 1위와 5,918 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 13:32 확인</div>', '<div class="cap">연속 스트릭 · 12-19 14:02 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 7</b> 「스테일메이트 함정」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 11</b> 「메이트 방어 또는 가로막기」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 15,877 XP · 825일 · 12-19 13:32 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 16,087 XP · 825일 · 12-19 14:02 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 13:32 확인 토너먼트 2위 15,877 XP</b>(13:00 정기 회차 체스 무료 점프 테스트 4회 통과 +200 XP · 유닛 4~7 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,128</b>) · 3위 MTD 7,925(<b>+7,952</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 7 「스테일메이트 함정」</li>',
    '<li><b>@꿍이</b> — <b>12-19 14:02 확인 토너먼트 2위 16,087 XP</b>(13:30 정기 회차 체스 무료 점프 테스트 4회 통과 +210 XP · 유닛 8~11 잠금 해제) · 1위 Margo Bog 22,005(<b>-5,918</b>) · 3위 MTD 7,925(<b>+8,162</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 11 「메이트 방어 또는 가로막기」</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1332';", "var STATUS_VER = '20261219_1402';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('16,087:', s.count('16,087'), '| 15,877:', s.count('15,877'))
print('-5,918:', s.count('-5,918'), '| -6,128:', s.count('-6,128'))
print('+8,162:', s.count('+8,162'), '| +7,952:', s.count('+7,952'))
print('14:02:', s.count('14:02'), '| 13:32:', s.count('13:32'))
print('13:30 정기 회차:', s.count('13:30 정기 회차'))
print('유닛 11 「메이트 방어 또는 가로막기」:', s.count('유닛 11 「메이트 방어 또는 가로막기」'))
