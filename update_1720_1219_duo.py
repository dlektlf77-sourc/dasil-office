#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 16:30 정기 회차(체스 섹션 4 건너뛰기 테스트 + 유닛 3 「포획의 순서」 점프 테스트 통과, 17:20 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 16,607 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 16,967 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 15:58 확인 <b>토너먼트 2위</b> · 16,607 XP<br>1위 Margo Bog 22,005(<b>-5,398</b>) · 3위 MTD 7,925(<b>+8,682</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 17:20 확인 <b>토너먼트 2위</b> · 16,967 XP<br>1위 Margo Bog 22,015(<b>-5,048</b>) · 3위 MTD 8,468(<b>+8,499</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 17:20 확인 <b>토너먼트 2위 · 16,967 XP</b>'
            '(15:58 16,607 → <b>+160</b>, 체스 섹션 4 건너뛰기 +50 · 유닛 3 점프 +50 · 보너스 +60) · '
            '1위와 <b>-5,048</b> · 3위와 <b>+8,499</b>예요. 1위 Margo Bog 22,015 · 3위 MTD 8,468 · 4위 Lena Filyanova 5,910 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '16:30 정기 회차로 <b>체스 섹션 4 건너뛰기 테스트</b>(<code>/lesson/section/4/test</code> · 11분 · 11퍼즐)와 '
            '<b>유닛 3 「포획의 순서」 점프 테스트</b>(<code>/lesson/unit/60/test</code> · 7퍼즐)를 통과해 <b>섹션 4 전체와 유닛 3이 열렸어요</b>(+100 XP). '
            '이어 <b>유닛 4 「체스판 시야」</b>(<code>/lesson/unit/61/test</code>) 테스트는 "올바른 순서대로 포획" 유형에서 정답 순서를 맞히지 못해(오답 2회) 완주하지 못했어요(반영 없음). '
            '다음은 <b>체스 섹션 4 유닛 3</b> 시작 노드(남은 점프 링크는 유닛 4 · 섹션 5), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 16,607 XP</span>', '<span>토너먼트 2위 · 16,967 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 15:58 · 토너먼트 2위 16,607 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 17:20 · 토너먼트 2위 16,967 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>15:58 확인 · 16,607 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>17:20 확인 · 16,967 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>16,607 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>16,967 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,005(<b>-5,398</b>) · 3위 MTD 7,925(<b>+8,682</b>) · 4위 Lena Filyanova 5,760 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 22,015(<b>-5,048</b>) · 3위 MTD 8,468(<b>+8,499</b>) · 4위 Lena Filyanova 5,910 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (15:30 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">15:30 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">16:30 정기 회차(16:32~17:15 학습 · 17:20 리더보드 확인): '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '체스 코스에서 <b>섹션 4 건너뛰기 테스트</b>(<code>/lesson/section/4/test</code> · 11분 · 11퍼즐) 통과 → <b>섹션 4 전체 잠금 해제</b>(+50 XP) — '
            '킹 몰이(Rf5·Qh3) · 나이트 포크(Nd5+→Rxd5 cxd5) · 퀸 활성화(Qxe6·Rxf4) · <b>핀으로 2수 메이트</b>(Qxf8+→…Ng8·Qxg7#) · '
            '차단 후 포획(Qxe5) · 크로스핀(Qa3→Qxb4·Rxb4) · 룩 떼어내기(Rxb2) · 수비 기물 제거(Bb4→axb4) 통과. '
            '이어 <b>유닛 3 「포획의 순서」 점프 테스트</b>(<code>/lesson/unit/60/test</code> · 7퍼즐) 통과 → <b>유닛 3 잠금 해제</b>(+50 XP). '
            '다음 <b>유닛 4 「체스판 시야」</b>(<code>/lesson/unit/61/test</code>)는 "올바른 순서대로 포획해" 유형에서 오답 2회로 완주 실패 → '
            '<b>XP·잠금 해제 반영 없음</b>(레슨 하트 5→2 소모, 계정 하트 표시 5/5). '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 17:20 리더보드 확인 · <b>토너먼트 2위 16,967 XP</b>(15:58 16,607 → <b>+160</b>) · '
            '1위 Margo Bog 22,015(<b>-5,048</b>) · 3위 MTD 8,468(<b>+8,499</b>) · 4위 Lena Filyanova 5,910 · 5위 shizuka 3,734 · '
            '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 Kei 1,791 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + anchor, 1)
else:
    miss.append('15:30 회차 줄 앵커')

# 8) 상세 노트 추가 (15:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 16:30 정기 회차</b>(16:32~17:15 학습 · 17:20 리더보드 확인) — 토요일 오후 4시 30분 정기 회차예요. '
          '<b>+160 XP</b>(16,607 → 16,967)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '체스 코스에서 <b>섹션 4 건너뛰기 테스트</b>(<code>/lesson/section/4/test</code> · 11분 · 11퍼즐)를 통과해 <b>섹션 4 전체가 열렸어요</b>(+50 XP) — '
          '킹 몰이(Rf5 · Qh3 → e2e4 Kxg2) · 나이트 포크(Nd5+→Rxd5, cxd5) · 퀸 활성화(Qxe6→Bf4, Rxf4) · <b>핀을 이용한 2수 메이트</b>(Qxf8+→Ng8, Qxg7#) · '
          '차단 뒤 포획(Qxe5→Qg6, Qf5) · <b>크로스핀</b>(Qa3→Qd4, Qxb4→Qxb4, Rxb4) · 룩 떼어내기(Bb4→Rxb4, axb4, Rxb4, Qxf5, Rxb4) · 수비 기물 제거(Rxb2→Qxb2, Qf6) 통과. '
          '이어 <b>유닛 3 「포획의 순서」 점프 테스트</b>(<code>/lesson/unit/60/test</code> · 7퍼즐)를 통과해 <b>유닛 3이 잠금 해제</b>됐어요(+50 XP) — '
          '핀 걸린 기물은 방어하지 않는다(Rxe5+→Kf8, Qxd7) · 핀 계속 활용(Nxf6+→Kh8, Nxh5) · 핀으로 2수 메이트(Qxf8+→Ng8, Qxg7#) · '
          '핀 유지(Qh6→Kg8, Qxg7#) · 크로스핀(Qd4→Bxg3, Qxf6) · 크로스핀으로 머티리얼(Qa3→Qd4, Qxb4, Rxb4) · 크로스핀(Qh2→Kg8, Qxf4) 통과. '
          '이어 <b>유닛 4 「체스판 시야」</b>(<code>/lesson/unit/61/test</code>) 테스트는 첫 퍼즐이 <b>"복습 시간! 올바른 순서대로 포획해"</b> 유형이었는데 '
          'Bxd4→Bxd4→Rxd4 순서가 오답 처리되고 두 번째 시도도 오답이 되어 <b>완주하지 못했어요</b>(XP·유닛 4 잠금 해제 반영 없음, 레슨 하트 5→2 소모 후 계정 표시 하트 5/5). '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 17:20 리더보드 확인 결과 <b>2위 16,967 XP</b>(15:58 16,607 → <b>+160</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 22,015(<b>-5,048</b>) · 3위 <b>MTD</b> 8,468(<b>+8,499</b>) · 4위 <b>Lena Filyanova</b> 5,910 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 297 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>1일</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 4 유닛 3 「포획의 순서」</b> 시작 노드(남은 점프 링크: 유닛 4 「체스판 시야」 <code>/lesson/unit/61/test</code> · 섹션 5 <code>/lesson/section/5/test</code>) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1630.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 15:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 15:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 16,607 XP 🦉</div>', '<div class="head-note">2위 · 16,967 XP 🦉</div>')
rep('현재 <b>2위 16,607 XP</b>(1위 Margo Bog 22,005와 <b>-5,398</b>, 3위 MTD 7,925와 <b>+8,682</b>)',
    '현재 <b>2위 16,967 XP</b>(1위 Margo Bog 22,015와 <b>-5,048</b>, 3위 MTD 8,468와 <b>+8,499</b>)')

# 10) 리더보드 표: 내 행 + 3·4위
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:75%"></i></div>
            </div>
            <div class="xp">16,607<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:75%"></i></div>
            </div>
            <div class="xp">16,967<small>XP</small></div>''')
rep('<div class="xp">7,925<small>XP</small></div>', '<div class="xp">8,468<small>XP</small></div>')
rep('<div class="xp">5,760<small>XP</small></div>', '<div class="xp">5,910<small>XP</small></div>')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 16,607 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 16,967 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 16,607 XP · 1위와 -5,398</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 16,967 XP · 1위와 -5,048</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 16,607 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 16,967 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 16,607 XP · 1위와 5,398 차 🦉'", "'토너먼트 2위 16,967 XP · 1위와 5,048 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 15:58 확인</div>', '<div class="cap">연속 스트릭 · 12-19 17:20 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 3 유닛 21</b> 「폰 다수와 승격」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 4 유닛 3</b> 「포획의 순서」 시작 노드 · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 16,607 XP · 825일 · 12-19 15:58 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 16,967 XP · 825일 · 12-19 17:20 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 15:58 확인 토너먼트 2위 16,607 XP</b>(15:30 정기 회차 체스 무료 점프 테스트 2회 통과 +100 XP · 유닛 20~21 잠금 해제 · 유닛 22 테스트는 6/8에서 보류) · 1위 Margo Bog 22,005(<b>-5,398</b>) · 3위 MTD 7,925(<b>+8,682</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 3 유닛 21</li>',
    '<li><b>@꿍이</b> — <b>12-19 17:20 확인 토너먼트 2위 16,967 XP</b>(16:30 정기 회차 체스 섹션 4 건너뛰기 + 유닛 3 「포획의 순서」 점프 통과 +100 XP · 유닛 4 테스트는 포획 순서 오답으로 미완료) · 1위 Margo Bog 22,015(<b>-5,048</b>) · 3위 MTD 8,468(<b>+8,499</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 4 유닛 3</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261219_1558';", "var STATUS_VER = '20261219_1720';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('16,967:', s.count('16,967'), '| 16,607:', s.count('16,607'))
print('22,015:', s.count('22,015'), '| 22,005:', s.count('22,005'))
print('-5,048:', s.count('-5,048'), '| -5,398:', s.count('-5,398'))
print('+8,499:', s.count('+8,499'), '| +8,682:', s.count('+8,682'))
print('17:20:', s.count('17:20'), '| 15:58:', s.count('15:58'))
print('16:30 정기 회차:', s.count('16:30 정기 회차'))
print('8,468:', s.count('8,468'), '| 7,925:', s.count('7,925'))
print('5,910:', s.count('5,910'), '| 5,760:', s.count('5,760'))
