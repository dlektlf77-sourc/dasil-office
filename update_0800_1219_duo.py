#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 08:00 정기 회차(체스 점프 테스트 3회 통과: 유닛 12·13·14 잠금 해제, 09:19 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 14,767 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 14,917 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 08:17 확인 <b>토너먼트 2위</b> · 14,767 XP<br>1위 Margo Bog 22,005(<b>-7,238</b>) · 3위 MTD 7,925(<b>+6,842</b>) · 하트 4/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 09:19 확인 <b>토너먼트 2위</b> · 14,917 XP<br>1위 Margo Bog 22,005(<b>-7,088</b>) · 3위 MTD 7,925(<b>+6,992</b>) · 하트 4/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 09:19 확인 <b>토너먼트 2위 · 14,917 XP</b>'
            '(08:17 14,767 → <b>+150</b> = 체스 점프 테스트 3회) · '
            '1위와 <b>-7,088</b> · 3위와 <b>+6,992</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>4/5</b> · 영어 점수 <b>128</b>. '
            '08:00 정기 회차로 <b>체스 무료 점프 테스트 3회</b>를 모두 통과했어요 — '
            '<b>유닛 12 「오프닝 후의 전략」</b>(<code>/lesson/unit/18/test</code> · 7문제 100%) · '
            '<b>유닛 13 「오프닝 계속하기」</b>(<code>/lesson/unit/19/test</code> · 오답 1회) · '
            '<b>유닛 14 「상대 핀」</b>(<code>/lesson/unit/20/test</code> · 완벽한 레슨) → <b>유닛 12·13·14 잠금 해제</b>(+150 XP). '
            '다음은 <b>체스 섹션 2 유닛 14 「상대 핀」</b> 시작 노드, 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 14,767 XP</span>', '<span>토너먼트 2위 · 14,917 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 09:00 · 토너먼트 2위 14,767 XP · 825일 · 하트 4/5</small>',
    '<small>12.19 09:19 · 토너먼트 2위 14,917 XP · 825일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>08:17 확인 · 14,767 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>09:19 확인 · 14,917 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>14,767 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>14,917 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-7,238</b>) · 3위 MTD 7,925(<b>+6,842</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-7,088</b>) · 3위 MTD 7,925(<b>+6,992</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (07:00 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">07:00 정기 회차(07:08~08:13 학습 · 08:17 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">08:00 정기 회차(08:23~09:17 학습 · 09:19 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 3회 모두 통과</b>(보석 0 · 각 +50 XP = 150) — '
            '① <b>유닛 12 「오프닝 후의 전략」</b>(<code>/lesson/unit/18/test</code>) 판 퍼즐 7문제 — Ba3 · Ba4 · Qc3 · Qc7 · Qc3 · Rb8 핀 · Rd6→Kxd6(퀸 포획) → 유닛 12 잠금 해제 '
            '② <b>유닛 13 「오프닝 계속하기」</b>(<code>/lesson/unit/19/test</code>) 8문제 — Nd5→Nxc7 · Bg5→gxf3 · Ne5→Nxd7 · Ne5→Nxd7 · Bb5→Bxc6 · e6–e7→Kxe7 · b6–b7→Bxb7 · Bf6→Bxb2 · Bf6→b2→Bxb2 (「거의 다 됐어」에서 Nd2 오답 1회 → Nxf2 정답) → 유닛 13 잠금 해제 '
            '③ <b>유닛 14 「상대 핀」</b>(<code>/lesson/unit/20/test</code>) 9문제 — 핀 유지(Bh4) · 막히면 Be3 · 1...d5/f5 대응(exd5·exf5) · 1.e4 e5 2.Nf3 c5→Nxe5 · 흑 차례로 O-O·h6→Bxe3·h6→Bb6→axb6→Rxa4 · 1.g4/1.g3→d5 · 1.e4 e5 2.c4→Nf6 (첫 시도에서 Bg5 오답 1회 → 세션 리로드 후 오답 0 «완벽한 레슨이었어요!») → <b>유닛 14 잠금 해제</b>. '
            '일본어 섹션 8 유닛 199 복귀 확인 · 오늘의 퀘스트 3종 모두 완료(50/50 · 3/3 · 4/4) · 보석 결제 0(617 그대로) · '
            '<b>825일 연속</b> 유지 · <b>토너먼트 2위 14,917 XP</b>(14,767 → +150)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('07:00 회차 줄 앵커')

# 8) 상세 노트 추가 (07:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 08:00 정기 회차</b>(08:23~09:17 학습 · 09:19 리더보드 확인) — 토요일 아침 08시 회차예요. '
          '<b>+150 XP</b>(14,767 → 14,917)를 냈어요. '
          '① <code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로). '
          '② 체스 코스 <b>무료 점프 테스트 3회</b>를 차례로 통과했어요. '
          '<b>유닛 12 「오프닝 후의 전략」</b>(<code>/lesson/unit/18/test</code>): «핀» 퍼즐 7문제(Ba3 — 나이트를 킹 d6에 절대 핀 · Ba4 — 퀸을 킹 e8에 핀 · Qc3 — 체크 막으며 퀸 핀 · Qc7 — 체크 막으며 퀸 핀 · Qc3 — 퀸 핀 · Rb8 — 룩을 킹 f8에 핀 · Rd6 — 퀸을 킹 f6에 핀→Qxd6 Kxd6) 정확도 100% · 총 XP 50 → «유닛 12을(를) 잠금 해제했습니다!». '
          '<b>유닛 13 「오프닝 계속하기」</b>(<code>/lesson/unit/19/test</code>): «앞으로 전진하고 내 퀸을 공격» Nd5→Nxc7 · «퀸을 노려라» Bg5→gxf3 · Ne5→Nxd7 · Ne5→Nxd7 · Bb5→Bxc6 · «종반: 폰을 전진» e6–e7→Rxe7+ Kxe7 · b6–b7→Bxb7 Bxb7 · «내 폰을 막아라» Bf6→b2 Bxb2 · «거의 다 됐어» Ne4→f2 Nxf2 8문제(첫 시도에서 Nd2 오답 1회 — 정답 Nxf2) → «유닛 13을(를) 잠금 해제했습니다!». '
          '<b>유닛 14 「상대 핀」</b>(<code>/lesson/unit/20/test</code>): 9문제 — «내 나이트를 핀 해 봐» d3·Bg5·Bh4(Bxf6는 «정확하지 않음») · «핀을 막으면» d3 h6 Be3 · 1...d5/f5→exd5·exf5 · 1.e4 e5 2.Nf3 c5→Nxe5 · 흑 차례 O-O→d3 h6 Be3 Bxe3 · O-O→d3 h6 Be3 Bb6→Bxb6 axb6→Na4 Rxa4 · 1.g4→d5 · 1.g3→d5 · 1.e4 e5 2.c4→Nf6. '
          '첫 시도에서 «핀을 막으면» 퍼즐에 Bg5(오답)를 둬 하트 -1, 이후 세션이 리로드되며 테스트가 처음부터 다시 시작돼 두 번째 도전에서 <b>오답 0 · «완벽한 레슨이었어요!»</b>로 통과 → <b>유닛 14 잠금 해제</b>. '
          '③ 일본어 코스(섹션 8 유닛 199)로 복귀하고 45초 이상 뒤 09:19 리더보드 확인 결과 <b>2위 14,917 XP</b>(08:17 14,767 → <b>+150</b> = 점프 3×50) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-7,088</b>) · 3위 <b>MTD</b> 7,925(<b>+6,992</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 조성호 1,915 · 7위 けっけ 1,885 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 «50 XP» 50/50 · «레슨 3개 90% 이상» 3/3 · «레슨 4개 연속 10개 정답» 4/4(완료). '
          '다음 시작점은 <b>체스 섹션 2 유닛 14 「상대 핀」</b> 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0800.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 07:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 07:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 14,767 XP 🦉</div>', '<div class="head-note">2위 · 14,917 XP 🦉</div>')
rep('현재 <b>2위 14,767 XP</b>(1위 Margo Bog 22,005와 <b>-7,238</b>, 3위 MTD 7,925와 <b>+6,842</b>)',
    '현재 <b>2위 14,917 XP</b>(1위 Margo Bog 22,005와 <b>-7,088</b>, 3위 MTD 7,925와 <b>+6,992</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">14,767<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:68%"></i></div>
            </div>
            <div class="xp">14,917<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 14,767 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 14,917 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 14,767 XP · 1위와 -7,238</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 14,917 XP · 1위와 -7,088</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 14,767 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 14,917 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 14,767 XP · 1위와 7,238 차 🦉'", "'토너먼트 2위 14,917 XP · 1위와 7,088 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 08:17 확인</div>', '<div class="cap">연속 스트릭 · 12-19 09:19 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 11</b> 「절대적인 핀」 시작 노드(유닛 12 「오프닝 후의 전략」 건너뛰기 링크·섹션 3 건너뛰기 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 14</b> 「상대 핀」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 14,767 XP · 825일 · 12-19 08:17 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 14,917 XP · 825일 · 12-19 09:19 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 08:17 확인 토너먼트 2위 14,767 XP</b>(07:00 회차 체스 무료 점프 테스트 4회 통과 +209 XP · 유닛 8~11 잠금 해제) · 1위 Margo Bog 22,005(<b>-7,238</b>) · 3위 MTD 7,925(<b>+6,842</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>4/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 11 「절대적인 핀」</li>',
    '<li><b>@꿍이</b> — <b>12-19 09:19 확인 토너먼트 2위 14,917 XP</b>(08:00 회차 체스 무료 점프 테스트 3회 통과 +150 XP · 유닛 12~14 잠금 해제) · 1위 Margo Bog 22,005(<b>-7,088</b>) · 3위 MTD 7,925(<b>+6,992</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>4/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 14 「상대 핀」</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_0900';", "var STATUS_VER = '20261219_0919';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('14,917:', s.count('14,917'), '| 14,767:', s.count('14,767'))
print('-7,088:', s.count('-7,088'), '| -7,238:', s.count('-7,238'))
print('+6,992:', s.count('+6,992'), '| +6,842:', s.count('+6,842'))
print('09:19:', s.count('09:19'), '| 08:17:', s.count('08:17'))
print('08:00 정기 회차:', s.count('08:00 정기 회차'))
