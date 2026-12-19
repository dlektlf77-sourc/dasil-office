#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 12:30 정기 회차(체스 무료 점프 테스트 5회 통과: 유닛 24·25·섹션3·섹션3 유닛 1·2 → 유닛 25·섹션 3 유닛 1~3 잠금 해제, 12:59 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 15,427 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 15,677 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 12:22 확인 <b>토너먼트 2위</b> · 15,427 XP<br>1위 Margo Bog 22,005(<b>-6,578</b>) · 3위 MTD 7,925(<b>+7,502</b>) · 하트 5/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 12:59 확인 <b>토너먼트 2위</b> · 15,677 XP<br>1위 Margo Bog 22,005(<b>-6,328</b>) · 3위 MTD 7,925(<b>+7,752</b>) · 하트 5/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 12:59 확인 <b>토너먼트 2위 · 15,677 XP</b>'
            '(12:22 15,427 → <b>+250</b> = 체스 점프 테스트 5회) · '
            '1위와 <b>-6,328</b> · 3위와 <b>+7,752</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '12:30 정기 회차로 <b>체스 무료 점프 테스트 5회</b>를 통과했어요 — '
            '<b>유닛 24 「전술 발견하기」</b>(<code>/lesson/unit/31/test</code>) · <b>유닛 25 「메이트 방어」</b>(<code>/lesson/unit/32/test</code>) · '
            '<b>섹션 3 진입 테스트</b>(<code>/lesson/unit/33/test</code> · 폰 포크) · <b>섹션 3 유닛 1 「폰과 나이트의 포크」</b>(<code>/lesson/unit/34/test</code>) · '
            '<b>섹션 3 유닛 2 「체크에 대응하기」</b>(<code>/lesson/unit/35/test</code>) → <b>유닛 25 · 섹션 3 유닛 1~3 잠금 해제</b>(+250 XP). '
            '다음은 <b>체스 섹션 3 유닛 3 「캐슬링 방해 요소」</b> 시작 노드(«유닛 4(으)로 건너뜁니다» 열려 있음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 15,427 XP</span>', '<span>토너먼트 2위 · 15,677 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 12:22 · 토너먼트 2위 15,427 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 12:59 · 토너먼트 2위 15,677 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>12:22 확인 · 15,427 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>12:59 확인 · 15,677 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>15,427 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>15,677 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,578</b>) · 3위 MTD 7,925(<b>+7,502</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,328</b>) · 3위 MTD 7,925(<b>+7,752</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (11:50 집중 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">11:50 집중 회차('
new_line = ('            <p class="chk-li"><span class="mu">12:30 정기 회차(12:31~12:57 학습 · 12:59 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 5회 통과</b>(보석 0 · 각 +50 XP = +250 XP) — '
            '① <b>유닛 24 「전술 발견하기」</b>(<code>/lesson/unit/31/test</code> · 8문제) — Bd5→Kf8→Bxe6(룩) · Rc4→a5→Rxc5+(퀸) · Na5+→Kb5→Nxb3(룩) · '
            'Bg5+→Kg7→Bxe7(퀸) · Rxh7+→Kg8→Rxe7(퀸) · Nd5+→Ke8→Nxb6(퀸) · Ne4→Qg6→Nxg5(룩) · Qh5+→g6→Qxc5(비숍) → <b>유닛 25 「메이트 방어」 잠금 해제</b> '
            '② <b>유닛 25 「메이트 방어」</b>(<code>/lesson/unit/32/test</code> · 9문제) — Qxg5 · Bxe7 · Rxg8 · Nxe6 · Rxb5 · Re2-g2 · Rg1-g2 · Nf3 · Ne3 → <b>유닛 26 잠금 해제</b> '
            '③ <b>섹션 3 진입 테스트 · 폰 포크</b>(<code>/lesson/section/3/test</code>→<code>/lesson/unit/33/test</code> · 8문제) — f3→fxe4 · c5→cxb6 · d6→dxe7 · g5→gxf6 · e5→exd6 · dxe5→exf6 · dxc6→cxd7 · exf5→fxe6 → <b>섹션 3 잠금 해제</b> '
            '④ <b>섹션 3 유닛 1 「폰과 나이트의 포크」</b>(<code>/lesson/unit/34/test</code> · 8문제) — Nf4→Nxd5 · Nb6→Nxc4 · Nc5→Nxa6 · Ng6→Nxh8 · e5→exf6 · exf6→fxe7 · f5→fxg6 · e6→exf7 → <b>유닛 2 잠금 해제</b> '
            '⑤ <b>섹션 3 유닛 2 「체크에 대응하기」</b>(<code>/lesson/unit/35/test</code> · 8문제 · «완벽한 레슨이었어요!») — Bd2 · Re2→Kxe2 · Kd4→Kc5→Kb6 · Re4→Kxe4 · Kh4→Kg5 · Bf2 · Bf2→Kxf2 · Qxf2→Kxf2 → <b>유닛 3 「캐슬링 방해 요소」 잠금 해제</b>. '
            '일본어 코스 복귀(섹션 8 유닛 199) · 45초 이상 대기 후 리더보드 확인 · <b>토너먼트 2위 15,677 XP</b>(15,427 → +250) · '
            '1위 Margo Bog 22,005(<b>-6,328</b>) · 3위 MTD 7,925(<b>+7,752</b>) · '
            '보석 결제 0(617 그대로) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('11:50 회차 줄 앵커')

# 8) 상세 노트 추가 (11:50 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 12:30 정기 회차</b>(12:31~12:57 학습 · 12:59 리더보드 확인) — 토요일 낮 12시 30분 정기 회차예요. '
          '<b>+250 XP</b>(15,427 → 15,677)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로), Super 팝업은 거절. '
          '체스 코스에서 <b>무료 점프 테스트 5회</b>를 잇달아 통과했어요(+50 × 5 = +250 XP). '
          '① <b>유닛 24 「전술 발견하기」</b>(<code>/lesson/unit/31/test</code>) 8문제 — «포크, 핀, 그리고 스큐어» 퍼즐: '
          '1. Bf3-d5(스큐어)→Kf8→Bd5xe6(룩 포획) · 2. Re4-c4(퀸 핀)→a5→Rc4xc5+(퀸 포획; Qg6+는 «정확하지 않네요» 1회 재시도) · '
          '3. Nc4-a5+(포크)→Kb5→Na5xb3(룩 포획) · 4. «기물 추가» 유형 Bc1-g5+→Kg7→Bg5xe7(퀸 포획) · '
          '5. Rh1xh7+→Kg8→Rh7xe7(퀸 포획) · 6. Nc3-d5+→Ke8→Nd5xb6(퀸 포획) · 7. Nd2-e4(포크)→Qg6→Ne4xg5(룩 포획) · '
          '8. Qd1-h5+→g6→Qh5xc5(비숍 포획) → <b>유닛 25 「메이트 방어」 잠금 해제</b> '
          '② <b>유닛 25 「메이트 방어」</b>(<code>/lesson/unit/32/test</code>) 9문제 — 체크메이트 방지: '
          'Qd2xg5(퀸) · Bg5xe7(퀸) · Rg1xg8(룩) · Nd4xe6(룩) · Rb1xb5(룩) · Re2-g2(방어) · Rg1-g2(방어) · Ne5-f3(방어) · Nf1-e3 → '
          '«유닛 26을(를) 잠금 해제했습니다!» · 다음 안내에 «여기로 건너뛸까요? (섹션 3)» → '
          '③ <b>섹션 3 진입 테스트 · 폰 포크</b>(<code>/lesson/section/3/test</code> → <code>/lesson/unit/33/test</code>) 8문제 — '
          'f2-f3(폰 포크)→Qg6→f3xe4(룩) · c4-c5→Nb7→c5xb6(비숍) · d5-d6→Rc8→d6xe7(나이트) · g4-g5→Qg7→g5xf6(나이트) · '
          'e4-e5→Qe7→e5xd6(비숍) · d4xe5(퀸)→Nc4→e5xf6(나이트) · d5xc6(나이트)→Rc7→c6xd7(룩) · e4xf5→Rg7→f5xe6(비숍) → '
          '<b>섹션 3 「폰과 나이트의 포크」 잠금 해제</b> '
          '④ <b>섹션 3 유닛 1 「폰과 나이트의 포크」</b>(<code>/lesson/unit/34/test</code>) 8문제 — '
          'Ne2-f4(포크)→Bxf1→Nf4xd5(퀸) · Na4-b6(포크)→Rd8→Nb6xc4(비숍) · Nd3-c5(포크)→Rxb4→Nc5xa6(룩) · Nh4-g6(포크)→Rg8→Ng6xh8(룩) · '
          'e4-e5(폰 포크)→Rb6→e5xf6(룩) · e5xf6→Rf7→f6xe7(나이트) · f4-f5(폰 포크)→Qd6→f5xg6(룩) · e5-e6(폰 포크)→Rb7→e6xf7(나이트) → '
          '<b>유닛 2 「체크에 대응하기」 잠금 해제</b> '
          '⑤ <b>섹션 3 유닛 2 「체크에 대응하기」</b>(<code>/lesson/unit/35/test</code>) 8문제 — «완벽한 레슨이었어요!» '
          'Bc1-d2(차단) · Re1-e2→Qxe2→Kxe2(퀸) · Kc3-d4→Rad2+→Kc5→Rc3+→Kb6 · Re3-e4→Rxe4→Kxe4(룩) · Kg3-h4→Qh3+→Kg5 · Bd4-f2(차단) · '
          'Be3-f2→Bxf2→Kxf2(비숍) · Qe2xf2→Qxf2→Kxf2(퀸) → <b>유닛 3 「캐슬링 방해 요소」 잠금 해제</b>. '
          '일본어 코스(섹션 8 유닛 199)로 복귀하고 45초 이상 대기한 뒤 12:59 리더보드 확인 결과 <b>2위 15,677 XP</b>(12:22 15,427 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-6,328</b>) · 3위 <b>MTD</b> 7,925(<b>+7,752</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,915 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 3 유닛 3 「캐슬링 방해 요소」</b> 시작 노드(«유닛 4(으)로 건너뜁니다» 점프 링크 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1230.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 11:50 집중 회차</b>', detail + '        <p class="note">🆕 <b>12-19 11:50 집중 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 15,427 XP 🦉</div>', '<div class="head-note">2위 · 15,677 XP 🦉</div>')
rep('현재 <b>2위 15,427 XP</b>(1위 Margo Bog 22,005와 <b>-6,578</b>, 3위 MTD 7,925와 <b>+7,502</b>)',
    '현재 <b>2위 15,677 XP</b>(1위 Margo Bog 22,005와 <b>-6,328</b>, 3위 MTD 7,925와 <b>+7,752</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:70%"></i></div>
            </div>
            <div class="xp">15,427<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:71%"></i></div>
            </div>
            <div class="xp">15,677<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 15,427 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 15,677 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 15,427 XP · 1위와 -6,578</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 15,677 XP · 1위와 -6,328</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 15,427 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 15,677 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 15,427 XP · 1위와 6,578 차 🦉'", "'토너먼트 2위 15,677 XP · 1위와 6,328 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 12:22 확인</div>', '<div class="cap">연속 스트릭 · 12-19 12:59 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 24</b> 「전술 발견하기」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 3</b> 「캐슬링 방해 요소」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 15,427 XP · 825일 · 12-19 12:22 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 15,677 XP · 825일 · 12-19 12:59 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 12:22 확인 토너먼트 2위 15,427 XP</b>(11:50 집중 회차 체스 무료 점프 테스트 4회 통과 +200 XP · 유닛 21~24 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,578</b>) · 3위 MTD 7,925(<b>+7,502</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 24 「전술 발견하기」</li>',
    '<li><b>@꿍이</b> — <b>12-19 12:59 확인 토너먼트 2위 15,677 XP</b>(12:30 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP · 유닛 25·섹션 3 유닛 1~3 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,328</b>) · 3위 MTD 7,925(<b>+7,752</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 3 「캐슬링 방해 요소」</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1222';", "var STATUS_VER = '20261219_1259';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('15,677:', s.count('15,677'), '| 15,427:', s.count('15,427'))
print('-6,328:', s.count('-6,328'), '| -6,578:', s.count('-6,578'))
print('+7,752:', s.count('+7,752'), '| +7,502:', s.count('+7,502'))
print('12:59:', s.count('12:59'), '| 12:22:', s.count('12:22'))
print('12:30 정기 회차:', s.count('12:30 정기 회차'))
print('유닛 3 「캐슬링 방해 요소」:', s.count('유닛 3 「캐슬링 방해 요소」'))
