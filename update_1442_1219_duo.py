#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 14:00 정기 회차(체스 무료 점프 테스트 4회 통과: /lesson/unit/44·45·46·47/test → 유닛 12·13·14·15 잠금 해제, 14:42 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 16,087 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 16,287 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 14:02 확인 <b>토너먼트 2위</b> · 16,087 XP<br>1위 Margo Bog 22,005(<b>-5,918</b>) · 3위 MTD 7,925(<b>+8,162</b>) · 하트 5/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 14:42 확인 <b>토너먼트 2위</b> · 16,287 XP<br>1위 Margo Bog 22,005(<b>-5,718</b>) · 3위 MTD 7,925(<b>+8,362</b>) · 하트 5/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 14:42 확인 <b>토너먼트 2위 · 16,287 XP</b>'
            '(14:02 16,087 → <b>+200</b> = 체스 점프 테스트 4회 × +50) · '
            '1위와 <b>-5,718</b> · 3위와 <b>+8,362</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '14:00 정기 회차로 <b>체스 무료 점프 테스트 4회</b>를 통과했어요 — '
            '<b>유닛 12</b>(<code>/lesson/unit/44/test</code> · 10문제 메이트 방어/가로막기) · '
            '<b>유닛 13</b>(<code>/lesson/unit/45/test</code> · 8문제 폰 구조) · '
            '<b>유닛 14</b>(<code>/lesson/unit/46/test</code> · 10문제 핀으로 포크 막기) · '
            '<b>유닛 15 「강제 수」</b>(<code>/lesson/unit/47/test</code> · 8문제 핀에서 벗어나기) → '
            '<b>유닛 12~15 잠금 해제</b>(+200 XP). '
            '다음은 <b>체스 섹션 3 유닛 15 「강제 수」</b> 시작 노드(«유닛 16 「드러난 체크와 공격»(으)로 건너뜁니다» 점프 링크·섹션 4 점프 열려 있음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 16,087 XP</span>', '<span>토너먼트 2위 · 16,287 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 14:02 · 토너먼트 2위 16,087 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 14:42 · 토너먼트 2위 16,287 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>14:02 확인 · 16,087 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>14:42 확인 · 16,287 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>16,087 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>16,287 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-5,918</b>) · 3위 MTD 7,925(<b>+8,162</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-5,718</b>) · 3위 MTD 7,925(<b>+8,362</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (13:30 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">13:30 정기 회차('
new_line = ('            <p class="chk-li"><span class="mu">14:00 정기 회차(14:05~14:41 학습 · 14:42 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 4회 통과</b>(보석 0 · 각 +50 XP = +200 XP) — '
            '① <b>유닛 12</b>(<code>/lesson/unit/44/test</code> · 10문제) — 메이트 방어·가로막기: '
            'Qg7# · g8=Q→(…Qg2+)→Qxg2 · Ra8# · h8=Q→(…Ra1+)→Qxa1 · Qg7#(폰이 받치는 퀸) · Rg1→(…Qg2+)→Rxg2 · Qxg7# · Rg4→(…Qxg4)→hxg4 · Qg7# · f3(메이트 칸 가로막기) → <b>유닛 12 잠금 해제</b> '
            '② <b>유닛 13</b>(<code>/lesson/unit/45/test</code> · 8문제) — 폰 구조: '
            'axb5(폰 섬 합치기) · exf4 · Nxb6(블랙 폰 섬 늘리기) · Qxc5 · Bxc5(…bxc5 더블 폰) · Bxf5(…gxf5 더블 폰) · Nxf6(…gxf6 더블 폰) · Nxb5(…axb5 더블 폰) → <b>유닛 13 잠금 해제</b> '
            '③ <b>유닛 14</b>(<code>/lesson/unit/46/test</code> · 10문제) — 핀으로 포크 막기·나이트 포크: '
            'Be4(나이트 핀) · Bb4 · Re1 · Rc4 · Ng6+→Nxf8 · Rg1(g3 포크 칸 방어) · Nd6+→Nxb5 · Be2(d3 포크 칸 방어) · Ne7+→Nxc8 · Re1(e2 포크 칸 방어) → <b>유닛 14 잠금 해제</b> '
            '④ <b>유닛 15 「강제 수」</b>(<code>/lesson/unit/47/test</code> · 8문제) — 핀에서 벗어나기·나이트 반격: '
            'Kh1(킹을 핀 밖으로) · Qe3(퀸을 핀 밖으로) · Ne7+→Nxg6 · Nd7+→Nxf8 · d4(핀 막기)→Nxf5 · b4(핀 막기) · Qxc5(핀 거는 퀸 포획) · Qxd5 → <b>유닛 15 잠금 해제</b>. '
            '4번째 테스트에서 퀸을 d4로 옮기는 오답 1회(…Nxd4)로 레슨 하트 1개를 썼지만 완주(+50 XP). '
            '일본어 코스 복귀(섹션 8) · 45초 이상 대기 후 리더보드 확인 · <b>토너먼트 2위 16,287 XP</b>(16,087 → +200) · '
            '1위 Margo Bog 22,005(<b>-5,718</b>) · 3위 MTD 7,925(<b>+8,362</b>) · '
            '보석 결제 0(617 그대로) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('13:30 회차 줄 앵커')

# 8) 상세 노트 추가 (13:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 14:00 정기 회차</b>(14:05~14:41 학습 · 14:42 리더보드 확인) — 토요일 오후 2시 정기 회차예요. '
          '<b>+200 XP</b>(16,087 → 16,287)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로), Super 팝업은 거절. '
          '체스 코스에서 <b>무료 점프 테스트 4회</b>를 잇달아 통과했어요(+50 × 4 = +200 XP). '
          '① <b>유닛 12</b>(<code>/lesson/unit/44/test</code>) 10문제 — 메이트 방어·가로막기: '
          'Qg7#(나이트가 받치는 퀸) · g8=Q(…Qg2+ 메이트 칸 방어)→Qxg2 · Ra8# · h8=Q(…Ra1+)→Qxa1 · '
          'Qg7#(f6 폰이 받치는 퀸) · Rg1(…Qg2+)→Rxg2 · Qxg7# · Rg4(…Qxg4)→hxg4 · Qxg7# · f3(g3 포크 칸 차단) → <b>유닛 12 잠금 해제</b> '
          '② <b>유닛 13</b>(<code>/lesson/unit/45/test</code>) 8문제 — 폰 구조(폰 섬·더블 폰): '
          'axb5(폰 섬 2→1) · exf4(폰 섬 3→2) · Nxb6(블랙 폰 섬 늘리기) · Qxc5(블랙 c5 제거로 폰 섬 늘리기) · '
          'Bxc5 bxc5(더블 c 폰) · Bxf5 gxf5(더블 f 폰) · Nxf6 gxf6(더블 f 폰) · Nxb5 axb5(더블 b 폰) → <b>유닛 13 잠금 해제</b> '
          '③ <b>유닛 14</b>(<code>/lesson/unit/46/test</code>) 10문제 — 핀으로 포크 막기·나이트 포크: '
          'Be4(f5 나이트 핀) · Bb4(c5 나이트 핀) · Re1(e4 나이트 핀) · Rc4(d4 나이트 핀) · Ng6+→Nxf8 · '
          'Rg1(g3 포크 칸 방어) · Nd6+→Nxb5(트리플 포크) · Be2(d3 포크 칸 방어) · Ne7+→Nxc8 · Re1(e2 포크 칸 방어) → <b>유닛 14 잠금 해제</b> '
          '④ <b>유닛 15 「강제 수」</b>(<code>/lesson/unit/47/test</code>) 8문제 — 핀에서 벗어나기·나이트 반격: '
          'Kh1(킹을 핀 밖으로) · Qe3(퀸을 핀 밖으로) · Ne7+→Nxg6 · Nd7+→Nxf8 · d4(핀 막기)→Nxf5 · b4(핀 막기) · '
          'Qxc5(핀 거는 퀸 포획) · Qxd5(핀 거는 퀸 포획) → <b>유닛 15 잠금 해제</b> '
          '(이 테스트에서 Qd4?? 1회 오답 · …Nxd4로 퀸을 잃는 수 — 레슨 하트 1개 소모, 전체 하트는 5/5 유지). '
          '일본어 코스(섹션 8)로 복귀하고 45초 이상 대기한 뒤 14:42 리더보드 확인 결과 <b>2위 16,287 XP</b>(14:02 16,087 → <b>+200</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-5,718</b>) · 3위 <b>MTD</b> 7,925(<b>+8,362</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,915 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 3 유닛 15 「강제 수」</b> 시작 노드(«유닛 16 「드러난 체크와 공격»(으)로 건너뜁니다» 점프 링크·섹션 4 점프 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1400.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 13:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 13:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 16,087 XP 🦉</div>', '<div class="head-note">2위 · 16,287 XP 🦉</div>')
rep('현재 <b>2위 16,087 XP</b>(1위 Margo Bog 22,005와 <b>-5,918</b>, 3위 MTD 7,925와 <b>+8,162</b>)',
    '현재 <b>2위 16,287 XP</b>(1위 Margo Bog 22,005와 <b>-5,718</b>, 3위 MTD 7,925와 <b>+8,362</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:73%"></i></div>
            </div>
            <div class="xp">16,087<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:74%"></i></div>
            </div>
            <div class="xp">16,287<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 16,087 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 16,287 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 16,087 XP · 1위와 -5,918</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 16,287 XP · 1위와 -5,718</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 16,087 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 16,287 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 16,087 XP · 1위와 5,918 차 🦉'", "'토너먼트 2위 16,287 XP · 1위와 5,718 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 14:02 확인</div>', '<div class="cap">연속 스트릭 · 12-19 14:42 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 11</b> 「메이트 방어 또는 가로막기」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 15</b> 「강제 수」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 16,087 XP · 825일 · 12-19 14:02 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 617개 · 토너먼트 2위 16,287 XP · 825일 · 12-19 14:42 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 14:02 확인 토너먼트 2위 16,087 XP</b>(13:30 정기 회차 체스 무료 점프 테스트 4회 통과 +210 XP · 유닛 8~11 잠금 해제) · 1위 Margo Bog 22,005(<b>-5,918</b>) · 3위 MTD 7,925(<b>+8,162</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 11 「메이트 방어 또는 가로막기」</li>',
    '<li><b>@꿍이</b> — <b>12-19 14:42 확인 토너먼트 2위 16,287 XP</b>(14:00 정기 회차 체스 무료 점프 테스트 4회 통과 +200 XP · 유닛 12~15 잠금 해제) · 1위 Margo Bog 22,005(<b>-5,718</b>) · 3위 MTD 7,925(<b>+8,362</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 15 「강제 수」</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1402';", "var STATUS_VER = '20261219_1442';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('16,287:', s.count('16,287'), '| 16,087:', s.count('16,087'))
print('-5,718:', s.count('-5,718'), '| -5,918:', s.count('-5,918'))
print('+8,362:', s.count('+8,362'), '| +8,162:', s.count('+8,162'))
print('14:42:', s.count('14:42'), '| 14:02:', s.count('14:02'))
print('14:00 정기 회차:', s.count('14:00 정기 회차'))
print('유닛 15 「강제 수」:', s.count('유닛 15 「강제 수」'))
