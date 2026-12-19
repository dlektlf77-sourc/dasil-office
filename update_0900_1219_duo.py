#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 09:00 정기 회차(체스 점프 테스트 2회 통과: 유닛 15 스큐어·유닛 16 희생 잠금 해제, 09:44 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 14,917 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 15,017 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 09:19 확인 <b>토너먼트 2위</b> · 14,917 XP<br>1위 Margo Bog 22,005(<b>-7,088</b>) · 3위 MTD 7,925(<b>+6,992</b>) · 하트 4/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 09:44 확인 <b>토너먼트 2위</b> · 15,017 XP<br>1위 Margo Bog 22,005(<b>-6,988</b>) · 3위 MTD 7,925(<b>+7,092</b>) · 하트 4/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 09:44 확인 <b>토너먼트 2위 · 15,017 XP</b>'
            '(09:19 14,917 → <b>+100</b> = 체스 점프 테스트 2회) · '
            '1위와 <b>-6,988</b> · 3위와 <b>+7,092</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>4/5</b> · 영어 점수 <b>128</b>. '
            '09:00 정기 회차로 <b>체스 무료 점프 테스트 2회</b>를 모두 통과했어요 — '
            '<b>유닛 15 「스큐어」</b>(<code>/lesson/unit/21/test</code> · 8문제 완벽) · '
            '<b>유닛 16 「희생」</b>(<code>/lesson/unit/22/test</code> · 9문제 완벽) → <b>유닛 15·16 잠금 해제</b>(+100 XP). '
            '다음은 <b>체스 섹션 2 유닛 16 「희생」</b> 시작 노드, 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 14,917 XP</span>', '<span>토너먼트 2위 · 15,017 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 09:19 · 토너먼트 2위 14,917 XP · 825일 · 하트 4/5</small>',
    '<small>12.19 09:44 · 토너먼트 2위 15,017 XP · 825일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>09:19 확인 · 14,917 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>09:44 확인 · 15,017 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>14,917 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>15,017 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-7,088</b>) · 3위 MTD 7,925(<b>+6,992</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,988</b>) · 3위 MTD 7,925(<b>+7,092</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (08:00 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">08:00 정기 회차(08:23~09:17 학습 · 09:19 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">09:00 정기 회차(09:28~09:44 학습 · 09:44 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 2회 모두 통과</b>(보석 0 · 각 +50 XP = 100) — '
            '① <b>유닛 15 「스큐어」</b>(<code>/lesson/unit/21/test</code>) 8문제 — Rd1→Rxd2(비숍 핀·포획) · Bf3(d5 나이트 핀) · Ba3·Bg5·Bg3(나이트를 룩에 핀) · Rb5→Rxc5(폰 핀·포획) · Bb2→Bxg7 · Bd6→Bxe5 → «완벽한 레슨이었어요!» → 유닛 15 잠금 해제 '
            '② <b>유닛 16 「희생」</b>(<code>/lesson/unit/22/test</code>) 9문제 — Qa8+→Qxh8 · Qh8+→Qxh3 · Rg5+→Rxa5 · Rb7+→Rxh7 · Rc8+→Rxc3 · Bc5+→Bxf8 · Bh4→Bxe7 · Ba3→Bxd6 · Be8+→Bxb5 → «완벽한 레슨이었어요!» → 유닛 16 잠금 해제. '
            '일본어 섹션 8 유닛 199 복귀 확인 · 40초 이상 대기 후 리더보드 확인 · 오늘의 퀘스트 3종 모두 완료(50/50 · 3/3 · 4/4) · 보석 결제 0(617 그대로) · '
            '<b>825일 연속</b> 유지 · <b>토너먼트 2위 15,017 XP</b>(14,917 → +100) · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('08:00 회차 줄 앵커')

# 8) 상세 노트 추가 (08:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 09:00 정기 회차</b>(09:28~09:44 학습 · 09:44 리더보드 확인) — 토요일 아침 09시 회차예요. '
          '<b>+100 XP</b>(14,917 → 15,017)를 냈어요. '
          '① <code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로). '
          '② 체스 코스 <b>무료 점프 테스트 2회</b>를 완벽하게 통과했어요. '
          '<b>유닛 15 「스큐어」</b>(<code>/lesson/unit/21/test</code>): «내 퀸에 대한 상대 핀 몇 가지를 보여주게!» 1.Rd1(비숍을 퀸에 핀) → Qg6 → 2.Rxd2 · '
          '«내 퀸에 대한 상대 핀은 어디 있지?» 1.Bf3(나이트를 퀸에 핀) · «내 나이트를 핀 걸어» 1.Ba3(나이트를 룩에 핀) · 1.Bg5 · 1.Bg3 · '
          '«내 폰에 핀을 걸고 그 기물을 잡아» 1.Rb5 → Qe6 → 2.Rxc5 · «내 폰을 내 룩에 핀을 걸고, 그런 다음 그걸 받아» 1.Bb2 → Ne7 → 2.Bxg7 · 1.Bd6 → Kf7 → 2.Bxe5. '
          '8문제 정확도 100% · 총 XP 50 → «완벽한 레슨이었어요!» → «유닛 15을(를) 잠금 해제했습니다!». '
          '<b>유닛 16 「희생」</b>(<code>/lesson/unit/22/test</code>): «내 킹과 룩을 상대로 스큐어를 얼마나 잘 거는지 확인해 볼까?» 1.Qa8+ → Kd7 → 2.Qxh8 · '
          '1.Qh8+ → Kg5 → 2.Qxh3 · «자네의 룩이 무엇을 스큐어할 수 있지?» 1.Rg5+ → Ke4 → 2.Rxa5 · 1.Rb7+ → Ke6 → 2.Rxh7 · 1.Rc8+ → Kd5 → 2.Rxc3 · '
          '«최고의 비숍 스큐어를 보여주게» 1.Bc5+ → Ke6 → 2.Bxf8 · 1.Bh4 → Rh5 → 2.Bxe7 · 1.Ba3 → Rb5 → 2.Bxd6 · 1.Be8+ → Kc7 → 2.Bxb5. '
          '9문제 정확도 100% · 총 XP 50 → «완벽한 레슨이었어요!» → «유닛 16을(를) 잠금 해제했습니다!». '
          '③ 일본어 코스(섹션 8 유닛 199)로 복귀하고 40초 이상 대기한 뒤 09:44 리더보드 확인 결과 <b>2위 15,017 XP</b>(09:19 14,917 → <b>+100</b> = 점프 2×50) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-6,988</b>) · 3위 <b>MTD</b> 7,925(<b>+7,092</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 조성호 1,915 · 7위 けっけ 1,885 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 «50 XP» 50/50 · «레슨 3개 90% 이상» 3/3 · «레슨 4개 연속 10개 정답» 4/4(완료). '
          '다음 시작점은 <b>체스 섹션 2 유닛 16 「희생」</b> 시작 노드(«유닛 17(으)로 건너뜁니다» 점프 링크 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0900.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 08:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 08:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 14,917 XP 🦉</div>', '<div class="head-note">2위 · 15,017 XP 🦉</div>')
rep('현재 <b>2위 14,917 XP</b>(1위 Margo Bog 22,005와 <b>-7,088</b>, 3위 MTD 7,925와 <b>+6,992</b>)',
    '현재 <b>2위 15,017 XP</b>(1위 Margo Bog 22,005와 <b>-6,988</b>, 3위 MTD 7,925와 <b>+7,092</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:68%"></i></div>
            </div>
            <div class="xp">14,917<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:68%"></i></div>
            </div>
            <div class="xp">15,017<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 14,917 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 15,017 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 14,917 XP · 1위와 -7,088</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 15,017 XP · 1위와 -6,988</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 14,917 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 15,017 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 14,917 XP · 1위와 7,088 차 🦉'", "'토너먼트 2위 15,017 XP · 1위와 6,988 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 09:19 확인</div>', '<div class="cap">연속 스트릭 · 12-19 09:44 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 14</b> 「상대 핀」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 16</b> 「희생」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 14,917 XP · 825일 · 12-19 09:19 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 15,017 XP · 825일 · 12-19 09:44 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 09:19 확인 토너먼트 2위 14,917 XP</b>(08:00 회차 체스 무료 점프 테스트 3회 통과 +150 XP · 유닛 12~14 잠금 해제) · 1위 Margo Bog 22,005(<b>-7,088</b>) · 3위 MTD 7,925(<b>+6,992</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>4/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 14 「상대 핀」</li>',
    '<li><b>@꿍이</b> — <b>12-19 09:44 확인 토너먼트 2위 15,017 XP</b>(09:00 회차 체스 무료 점프 테스트 2회 통과 +100 XP · 유닛 15~16 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,988</b>) · 3위 MTD 7,925(<b>+7,092</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>4/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 16 「희생」</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_0919';", "var STATUS_VER = '20261219_0944';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('15,017:', s.count('15,017'), '| 14,917:', s.count('14,917'))
print('-6,988:', s.count('-6,988'), '| -7,088:', s.count('-7,088'))
print('+7,092:', s.count('+7,092'), '| +6,992:', s.count('+6,992'))
print('09:44:', s.count('09:44'), '| 09:19:', s.count('09:19'))
print('09:00 정기 회차:', s.count('09:00 정기 회차'))
