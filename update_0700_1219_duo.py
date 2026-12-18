#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 07:00 정기 회차(체스 점프 테스트 4회 통과: 유닛 8·9·10·11 잠금 해제, 08:17 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 14,558 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 14,767 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 07:02 확인 <b>토너먼트 2위</b> · 14,558 XP<br>1위 Margo Bog 22,005(<b>-7,447</b>) · 3위 MTD 7,925(<b>+6,633</b>) · 하트 4/5 · 보석 617 · 825일</div>',
    '<div class="m">12-19 08:17 확인 <b>토너먼트 2위</b> · 14,767 XP<br>1위 Margo Bog 22,005(<b>-7,238</b>) · 3위 MTD 7,925(<b>+6,842</b>) · 하트 4/5 · 보석 617 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 08:17 확인 <b>토너먼트 2위 · 14,767 XP</b>'
            '(07:02 14,558 → <b>+209</b> = 체스 점프 테스트 4회 +200 + 퀘스트 보너스 9) · '
            '1위와 <b>-7,238</b> · 3위와 <b>+6,842</b>예요. 1위 Margo Bog 22,005 · 3위 MTD 7,925 · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>617개</b>(결제 0)예요. <b>825일 연속</b> · 하트 <b>4/5</b> · 영어 점수 <b>128</b>. '
            '07:00 정기 회차로 <b>체스 무료 점프 테스트 4회</b>를 모두 통과했어요 — '
            '<b>유닛 8 「폰의 규칙과 폰 레이스」</b>(<code>/lesson/unit/14/test</code> · 100%) · '
            '<b>유닛 9 「포크」</b>(<code>/lesson/unit/15/test</code>) · '
            '<b>유닛 10 「메이트 패턴」</b>(<code>/lesson/unit/16/test</code>) · '
            '<b>유닛 11 「절대적인 핀」</b>(<code>/lesson/unit/17/test</code> · 오답 1회) → <b>유닛 8·9·10·11 잠금 해제</b>(+200 XP). '
            '다음은 <b>체스 섹션 2 유닛 11 「절대적인 핀」</b> 시작 노드, 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 14,558 XP</span>', '<span>토너먼트 2위 · 14,767 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 07:02 · 토너먼트 2위 14,558 XP · 825일 · 하트 4/5</small>',
    '<small>12.19 08:17 · 토너먼트 2위 14,767 XP · 825일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>07:02 확인 · 14,558 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>08:17 확인 · 14,767 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>14,558 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>14,767 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-7,447</b>) · 3위 MTD 7,925(<b>+6,633</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-7,238</b>) · 3위 MTD 7,925(<b>+6,842</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (06:30 정기 회차 줄 앞)
anchor = '            <p class="chk-li"><span class="mu">06:30 정기 회차(06:33~07:01 학습 · 07:02 리더보드 확인):'
new_line = ('            <p class="chk-li"><span class="mu">07:00 정기 회차(07:08~08:13 학습 · 08:17 리더보드 확인): '
            '체스 코스 <b>무료 점프 테스트 4회 모두 통과</b>(보석 0 · 각 +50 XP = 200) — '
            '① <b>유닛 8 「폰의 규칙과 폰 레이스」</b>(<code>/lesson/unit/14/test</code> · «유닛 8로 건너뜁니다» · 정확도 100% · 총 XP 50) → «유닛 8을(를) 잠금 해제했습니다!» '
            '② <b>유닛 9 「포크」</b>(<code>/lesson/unit/15/test</code> · 폰 승격·앙파상 10문제) 통과 → 유닛 9 잠금 해제 '
            '③ <b>유닛 10 「메이트 패턴」</b>(<code>/lesson/unit/16/test</code> · 나이트·퀸·비숍·룩 포크 9문제) 통과 → «유닛 10을(를) 잠금 해제했습니다!» '
            '④ <b>유닛 11 「절대적인 핀」</b>(<code>/lesson/unit/17/test</code> · 스칼라 메이트 Qxf7# ×4 · 방어 Qe2 ×2(첫 시도 Qf3 오답 1회) · 스모더드 메이트 Nd6# ×2 · Nc7#) 통과 → 유닛 11 잠금 해제. '
            '유닛 7 점프(<code>/lesson/unit/13/test</code>)는 건너뛰고 유닛 8 링크부터 진행했어요. '
            '일본어 섹션 8 유닛 199 복귀 확인 · 오늘의 퀘스트 «레슨 4개에서 연속 10개 정답» 4/4 완료 · 보석 결제 0(617 그대로) · '
            '<b>825일 연속</b> 유지 · 영어 점수 128 유지 · <b>토너먼트 2위 14,767 XP</b>(14,558 → +209)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('06:30 회차 줄 앵커')

# 8) 상세 노트 추가 (06:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 07:00 정기 회차</b>(07:08~08:13 학습 · 08:17 리더보드 확인) — 토요일 아침 07시 회차예요. '
          '<b>+209 XP</b>(14,558 → 14,767)를 냈어요. '
          '① <code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(617 그대로). '
          '② 체스 코스 <b>무료 점프 테스트 4회</b>를 차례로 통과했어요(어제 06:30 회차에서 결과 화면이 멈췄던 유닛 7 점프 <code>/lesson/unit/13/test</code>는 건너뜀). '
          '<b>유닛 8 「폰의 규칙과 폰 레이스」</b>(<code>/lesson/unit/14/test</code>): 「교환과 놓인 기물」 10문제(룩 교환 Rxe1·Rxe6·Rxc4/Rxc4·Rxa2 · 퀸 교환 Qxd5→Kg1 · '
          '나이트 포크 Nxd7 · Ne8+→Rxe8 · 룩·퀸 포크 Rxf8+→Qxf8 · Rxd8+→Qxd8 · Nxe5→Bxe5) — 정확도 100% · 총 XP 50 → «유닛 8을(를) 잠금 해제했습니다!». '
          '<b>유닛 9 「포크」</b>(<code>/lesson/unit/15/test</code>): 「폰을 승격하는 방법」 10문제(g7–g8=Q+ · h6–h7–h8=Q · b7–b8=Q+ · exf8=Q+ · Re8+→dxe8=Q · '
          '「어떤 폰을 승격시킬까」 g8=Q# · a8=Q→Qxh1 · 앙파상 cxb6·exd6·cxd6) 통과. '
          '<b>유닛 10 「메이트 패턴」</b>(<code>/lesson/unit/16/test</code>): 「나이트 포크」 9문제(Ne7+→Nxd5 · Nxf6+→Nxe8 · Nd5+→Nxc3 · Nxe5+→Nxd7 · '
          '퀸 포크 Qe8+→Qxh5 · Qe8+→Qxd7 · Qb8+→Qxc8 · 비숍 Bc4+→Bxb3 · 룩 Rd8+→Rxb8) 통과 → «유닛 10을(를) 잠금 해제했습니다!». '
          '<b>유닛 11 「절대적인 핀」</b>(<code>/lesson/unit/17/test</code>): 「스칼라 메이트」 Qxf7# 4문제 · 「방어하라」 Qe2 2문제(첫 시도 Qf3은 오답 — Qe2가 정답) · '
          '「숨막히게」 스모더드 메이트 Nd6#·Nd6#·Nc7# 3문제 통과 → 유닛 11 잠금 해제. '
          '③ 일본어 코스(섹션 8 유닛 199)로 복귀하고 45초 이상 뒤 08:17 리더보드 확인 결과 <b>2위 14,767 XP</b>(07:02 14,558 → <b>+209</b> = 점프 4×50 200 + 퀘스트 보너스 9) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,005(<b>-7,238</b>) · 3위 <b>MTD</b> 7,925(<b>+6,842</b>) · 4위 <b>Lena Filyanova</b> 5,760 · 5위 <b>shizuka</b> 3,734 · '
          '6위 조성호 1,915 · 7위 けっけ 1,885 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 '
          '(마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). <b>825일 연속</b> · <b>보석 617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> 유지 · '
          '오늘의 퀘스트 «50 XP» 50/50 · «레슨 3개 90% 이상» 3/3 · «레슨 4개 연속 10개 정답» 4/4(완료). '
          '다음 시작점은 <b>체스 섹션 2 유닛 11 「절대적인 핀」</b> 시작 노드(유닛 12 「오프닝 후의 전략」 건너뛰기 링크·섹션 3 건너뛰기 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드. '
          '리더보드 <code>downloads/duolingo/2026-12-19/리더보드_0700.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 06:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 06:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 14,558 XP 🦉</div>', '<div class="head-note">2위 · 14,767 XP 🦉</div>')
rep('현재 <b>2위 14,558 XP</b>(1위 Margo Bog 22,005와 <b>-7,447</b>, 3위 MTD 7,925와 <b>+6,633</b>)',
    '현재 <b>2위 14,767 XP</b>(1위 Margo Bog 22,005와 <b>-7,238</b>, 3위 MTD 7,925와 <b>+6,842</b>)')

# 10) 리더보드 표: 내 행 + 9위 Yıldız
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">14,558<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">14,767<small>XP</small></div>''')
rep('''              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,648<small>XP</small></div>''',
    '''              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:8%"></i></div>
            </div>
            <div class="xp">1,683<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 14,558 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 14,767 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 14,558 XP · 1위와 -7,447</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 14,767 XP · 1위와 -7,238</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 14,558 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 14,767 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 14,558 XP · 1위와 7,447 차 🦉'", "'토너먼트 2위 14,767 XP · 1위와 7,238 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 07:02 확인</div>', '<div class="cap">연속 스트릭 · 12-19 08:17 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 6</b> 「이탈리안 게임」 시작 노드(유닛 7 「교환」 점프 <code>/lesson/unit/13/test</code>는 결과 화면 멈춤 이력) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>617</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 2 유닛 11</b> 「절대적인 핀」 시작 노드(유닛 12 「오프닝 후의 전략」 건너뛰기 링크·섹션 3 건너뛰기 열려 있음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 14,558 XP · 825일 · 12-19 07:02 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 617개 · 토너먼트 2위 14,767 XP · 825일 · 12-19 08:17 기준</p>')

# 17) STATUS_VER
rep("var STATUS_VER = '20261219_0702';", "var STATUS_VER = '20261219_0817';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('14,767:', s.count('14,767'), '| 14,558:', s.count('14,558'))
print('-7,238:', s.count('-7,238'), '| -7,447:', s.count('-7,447'))
print('+6,842:', s.count('+6,842'), '| +6,633:', s.count('+6,633'))
print('08:17:', s.count('08:17'), '| 07:02:', s.count('07:02'))
print('07:00 정기 회차:', s.count('07:00 정기 회차'))
print('1,683:', s.count('1,683'), '| 1,648:', s.count('1,648'))
