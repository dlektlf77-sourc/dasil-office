#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 10:00 정기 회차(체스 점프 테스트 2회 통과: 유닛 17 발견 공격·유닛 18 후진 이동 잠금 해제, 10:26 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 15,017 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 15,117 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 09:44 확인 <b>토너먼트 2위</b> · 15,017 XP<br>1위 Margo Bog 22,005(<b>-6,988</b>) · 3위 MTD 7,925(<b>+7,092</b>) · 하트 4/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 10:26 확인 <b>토너먼트 2위</b> · 15,117 XP<br>1위 Margo Bog 22,005(<b>-6,888</b>) · 3위 MTD 7,925(<b>+7,192</b>) · 하트 4/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 10:26 확인 <b>토너먼트 2위 · 15,117 XP</b>'
            '(09:44 15,017 → <b>+100</b> = 체스 점프 테스트 2회) · '
            '1위와 <b>-6,888</b> · 3위와 <b>+7,192</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>4/5</b> · 영어 점수 <b>128</b>. '
            '10:00 정기 회차로 <b>체스 무료 점프 테스트 2회</b>를 모두 통과했어요 — '
            '<b>유닛 17 「발견 공격」</b>(<code>/lesson/unit/23/test</code> · 9문제, 퀸·룩 희생 메이트·승격) · '
            '<b>유닛 18 「후진 이동」</b>(<code>/lesson/unit/24/test</code> · 9문제, 디스커버드 체크·공격) → <b>유닛 17·18 잠금 해제</b>(+100 XP). '
            '다음은 <b>체스 섹션 2 유닛 18 「후진 이동」</b> 시작 노드, 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 15,017 XP</span>', '<span>토너먼트 2위 · 15,117 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 09:44 · 토너먼트 2위 15,017 XP · 825일 · 하트 4/5</small>',
    '<small>12.19 10:26 · 토너먼트 2위 15,117 XP · 825일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>09:44 확인 · 15,017 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>10:26 확인 · 15,117 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>15,017 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>15,117 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,988</b>) · 3위 MTD 7,925(<b>+7,092</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-6,888</b>) · 3위 MTD 7,925(<b>+7,192</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (09:00 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">09:00 정기 회차(09:28~09:44 학습 · 09:44 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">10:00 정기 회차(10:05~10:19 학습 · 10:26 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 2회 모두 통과</b>(보석 0 · 각 +50 XP = 100) — '
            '① <b>유닛 17 「발견 공격」</b>(<code>/lesson/unit/23/test</code>) 9문제 — Qd8+→Rxd8·Rxd8# · Qc8+→Rxc8·Rxc8# · Qe8+→Rxe8·Rxe8# · Qxf8+→Nxf8·Rxf8# · Rxd7→Rxd7·e8=Q · Rxc7→Rxc7·a8=Q · Rxf6+→Rxf6·b8=Q · Qxe6+→Kxe6·c8=Q · Rxb2→Rxb2·h8=Q → 유닛 17 잠금 해제 '
            '② <b>유닛 18 「후진 이동」</b>(<code>/lesson/unit/24/test</code>) 9문제 — e6+발견체크 · Nxd5+(룩 포획) · Nxg5+(룩 포획) · Bxf7+(폰 포획) · Rxb4(비숍 포획) · Bxc3(나이트 포획) · f4(발견 공격) · e6(발견 공격) · e5(발견 공격) → «총 XP 50» · 100% 정확도 → 유닛 18 잠금 해제. '
            '일본어 섹션 8 유닛 199 복귀 확인 · 40초 이상 대기 후 리더보드 확인 · 오늘의 퀘스트 3종 모두 완료(50/50 · 3/3 · 4/4) · 보석 결제 0(617 그대로) · '
            '<b>825일 연속</b> 유지 · <b>토너먼트 2위 15,117 XP</b>(15,017 → +100) · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('09:00 회차 줄 앵커')

# 8) 상세 노트 추가 (09:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 10:00 정기 회차</b>(10:05~10:19 학습 · 10:26 리더보드 확인) — 토요일 오전 10시 회차예요. '
          '<b>+100 XP</b>(15,017 → 15,117)를 냈어요. '
          '① <code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로). '
          '② 체스 코스 <b>무료 점프 테스트 2회</b>를 통과했어요. '
          '<b>유닛 17 「발견 공격」</b>(<code>/lesson/unit/23/test</code>) — 퀸·룩 희생으로 메이트·승격, 9문제: '
          '«퀸을 희생하세요» 1.Qd8+ → Rxd8 → 2.Rxd8# · 1.Qc8+ → Rxc8 → 2.Rxc8# · 1.Qe8+ → Rxe8 → 2.Rxe8# · 1.Qxf8+ → Nxf8 → 2.Rxf8# · '
          '«프로모션을 위해 희생하십시오» 1.Rxd7 → Rxd7 → 2.e8=Q · 1.Rxc7 → Rxc7 → 2.a8=Q · 1.Rxf6+ → Rxf6 → 2.b8=Q · 1.Qxe6+ → Kxe6 → 2.c8=Q · 1.Rxb2 → Rxb2 → 2.h8=Q → «유닛 17을(를) 잠금 해제했습니다!». '
          '<b>유닛 18 「후진 이동」</b>(<code>/lesson/unit/24/test</code>) — 디스커버드 체크·공격, 9문제: '
          '«체크하는 수를 몇 가지 발견해 보자» 1.e6+ (비숍 f6의 발견 체크) · «기물을 잡아서 디스커버드 체크를 드러내» 1.Nxd5+ (룩 포획) · 1.Nxg5+ (룩 포획) · 1.Bxf7+ (폰 포획) · '
          '«내 룩에 대한 디스커버드 어택을 만들어» 1.Rxb4 (비숍 포획) · 1.Bxc3 (나이트 포획) · «자네의 폰이 비숍의 공격을 드러낼 수 있어» 1.f4 · 1.e6 · '
          '«내 룩을 노리는 공격을 찾아» 1.e5 → «총 XP 50» · 100% 정확도 → «유닛 18을(를) 잠금 해제했습니다!». '
          '③ 일본어 코스(섹션 8 유닛 199)로 복귀하고 40초 이상 대기한 뒤 10:26 리더보드 확인 결과 <b>2위 15,117 XP</b>(09:44 15,017 → <b>+100</b> = 점프 2×50) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-6,888</b>) · 3위 <b>MTD</b> 7,925(<b>+7,192</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,915 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 «50 XP» 50/50 · «레슨 3개 90% 이상» 3/3 · «레슨 4개 연속 10개 정답» 4/4(완료). '
          '다음 시작점은 <b>체스 섹션 2 유닛 18 「후진 이동」</b> 시작 노드(«유닛 19(으)로 건너뜁니다» 점프 링크 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1000.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 09:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 09:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 15,017 XP 🦉</div>', '<div class="head-note">2위 · 15,117 XP 🦉</div>')
rep('현재 <b>2위 15,017 XP</b>(1위 Margo Bog 22,005와 <b>-6,988</b>, 3위 MTD 7,925와 <b>+7,092</b>)',
    '현재 <b>2위 15,117 XP</b>(1위 Margo Bog 22,005와 <b>-6,888</b>, 3위 MTD 7,925와 <b>+7,192</b>)')

# 10) 리더보드 표: 내 행
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:68%"></i></div>
            </div>
            <div class="xp">15,017<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:68%"></i></div>
            </div>
            <div class="xp">15,117<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 15,017 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 15,117 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 15,017 XP · 1위와 -6,988</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 15,117 XP · 1위와 -6,888</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 15,017 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 15,117 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 15,017 XP · 1위와 6,988 차 🦉'", "'토너먼트 2위 15,117 XP · 1위와 6,888 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 09:44 확인</div>', '<div class="cap">연속 스트릭 · 12-19 10:26 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 16</b> 「희생」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 18</b> 「후진 이동」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 15,017 XP · 825일 · 12-19 09:44 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 15,117 XP · 825일 · 12-19 10:26 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 09:44 확인 토너먼트 2위 15,017 XP</b>(09:00 회차 체스 무료 점프 테스트 2회 통과 +100 XP · 유닛 15~16 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,988</b>) · 3위 MTD 7,925(<b>+7,092</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>4/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 16 「희생」</li>',
    '<li><b>@꿍이</b> — <b>12-19 10:26 확인 토너먼트 2위 15,117 XP</b>(10:00 회차 체스 무료 점프 테스트 2회 통과 +100 XP · 유닛 17~18 잠금 해제) · 1위 Margo Bog 22,005(<b>-6,888</b>) · 3위 MTD 7,925(<b>+7,192</b>) · 보석 <b>617</b>(0 소모) · 하트 <b>4/5</b> · <b>825일</b> · 다음은 체스 섹션 2 유닛 18 「후진 이동」</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_0944';", "var STATUS_VER = '20261219_1026';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('15,117:', s.count('15,117'), '| 15,017:', s.count('15,017'))
print('-6,888:', s.count('-6,888'), '| -6,988:', s.count('-6,988'))
print('+7,192:', s.count('+7,192'), '| +7,092:', s.count('+7,092'))
print('10:26:', s.count('10:26'), '| 09:44:', s.count('09:44'))
print('10:00 정기 회차:', s.count('10:00 정기 회차'))
