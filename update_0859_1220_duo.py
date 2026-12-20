#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 08:30 정기 회차(스페인어 코스 섹션 2 유닛 17~21 무료 점프 테스트 5회 통과 · +250 XP · 08:59 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 23,366 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 23,616 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-20 08:23 확인 <b>토너먼트 2위</b> · 23,366 XP<br>1위 Margo Bog 32,062(<b>-8,696</b>) · 3위 MTD 9,463(<b>+13,903</b>) · 하트 4/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 08:59 확인 <b>토너먼트 2위</b> · 23,616 XP<br>1위 Margo Bog 32,062(<b>-8,446</b>) · 3위 MTD 9,463(<b>+14,153</b>) · 하트 4/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 08:59 확인 <b>토너먼트 2위 · 23,616 XP</b>'
            '(23,366 → <b>+250</b> = 08:30 정기 회차 스페인어 코스 무료 점프 테스트 5회 +50 × 5) · '
            '1위와 <b>-8,446</b> · 3위와 <b>+14,153</b>예요. 1위 Margo Bog 32,062 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 10시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>4/5</b> · 영어 점수 <b>128</b>. '
            '스페인어 코스 <b>섹션 2 유닛 17~21</b> 무료 점프 테스트 5회를 통과해 <b>유닛 17~21 잠금 해제</b>(오답 3 · 오타 1)예요. '
            '다음 시작점은 <b>스페인어 섹션 2 유닛 22</b> 점프 링크(섹션 3 점프도 열림)예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 23,366 XP</span>', '<span>토너먼트 2위 · 23,616 XP</span>')

# 4-1) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(23,366 XP · 826일)', '듀오링고 <b>2위 추격</b>(23,616 XP · 826일)')

# 5) 점검 요약 머리
rep('<small>12.20 08:23 · 토너먼트 2위 23,366 XP · 826일 · 하트 4/5</small>',
    '<small>12.20 08:59 · 토너먼트 2위 23,616 XP · 826일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>08:23 확인 · 23,366 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>08:59 확인 · 23,616 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>23,366 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>23,616 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-8,696</b>) · 3위 MTD 9,463(<b>+13,903</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-8,446</b>) · 3위 MTD 9,463(<b>+14,153</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (08:00 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">08:00 정기 회차('
new_lines = (
    '<p class="chk-li"><span class="mu">08:30 정기 회차(08:36~08:57 학습 · 08:59 리더보드 확인): 스페인어 코스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
    '① <b>섹션 2 유닛 17</b>(<code>/lesson/unit/27/test</code> · 오답 0) → <b>유닛 17 잠금 해제</b> '
    '② <b>유닛 18</b>(<code>/lesson/unit/28/test</code> · 오답 1) → <b>유닛 18 잠금 해제</b> '
    '③ <b>유닛 19</b>(<code>/lesson/unit/29/test</code> · 오답 0) → <b>유닛 19 잠금 해제</b> '
    '④ <b>유닛 20</b>(<code>/lesson/unit/30/test</code> · 오답 2 · 오타 1) → <b>유닛 20 잠금 해제</b> '
    '⑤ <b>유닛 21</b>(<code>/lesson/unit/31/test</code> · 오답 0) → <b>유닛 21 잠금 해제</b>. '
    '<code>/shop</code>·<code>/quests</code> 확인 결과 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>. '
    '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 08:59 리더보드 확인 · <b>토너먼트 2위 23,616 XP</b>(23,366 → <b>+250</b>) · '
    '1위 Margo Bog 32,062(<b>-8,446</b>, 08:23 이후 변동 없음) · 3위 MTD 9,463(<b>+14,153</b>) · '
    '4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · 6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 905 · '
    '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>4/5</b> · 영어 점수 128 · 마감까지 <b>10시간</b> · 다음은 <b>스페인어 섹션 2 유닛 22</b></span></p>\n'
)
if anchor in s:
    s = s.replace(anchor, '            ' + new_lines + '            ' + anchor, 1)
else:
    miss.append('08:00 회차 줄 앵커')

# 8) 상세 노트 추가 (08:00 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 08:30 정기 회차</b>(08:36~08:57 학습 · 08:59 리더보드 확인) — 일요일 오전 8시 30분 정기 회차예요. '
          '지난 08:00 회차에 스페인어 섹션 2 유닛 12~16을 통과했으므로 이어서 <b>섹션 2 유닛 17부터 무료 점프 테스트</b>를 5회 진행했어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>(Super 팝업 없음). '
          '① <b>섹션 2 유닛 17 「파티에서 자기소개하기」 점프 테스트</b>(<code>/lesson/unit/27/test</code> · 오답 0) → <b>유닛 17 잠금 해제</b>(+50 XP) '
          '② <b>유닛 18 「외모 묘사하기」 점프 테스트</b>(<code>/lesson/unit/28/test</code> · 오답 1: 「봐, 초록색 신발이야!」를 「¡Mira, unos zapatos verdes!」로 써서 정답 「Mira, ¡zapatos verdes!」와 불일치) → <b>유닛 18 잠금 해제</b> '
          '③ <b>유닛 19 「시간 표현에 정관사 사용하기」 점프 테스트</b>(<code>/lesson/unit/29/test</code> · 오답 0) → <b>유닛 19 잠금 해제</b> '
          '④ <b>유닛 20 「정중하게 자기소개하기」 점프 테스트</b>(<code>/lesson/unit/30/test</code> · 오답 2: 「¿Tu novio llega el sábado?」를 「너의 남자친구는…」로 써서 정답 「네 남자친구는 토요일에 도착하니?」와 불일치 · 「나는 월요일에 바빠요.」를 「Estoy ocupada los lunes.」로 써서 정답 「Yo estoy ocupado el lunes.」와 불일치 · 오타 1: Uy→Ay 수용) → <b>유닛 20 잠금 해제</b> '
          '⑤ <b>유닛 21 「감정 표현하기」 점프 테스트</b>(<code>/lesson/unit/31/test</code> · 오답 0) → <b>유닛 21 잠금 해제</b>. '
          '다섯 테스트 모두 마지막 문제 뒤 「계속하기」 스피너가 멈춰 <code>/learn</code>으로 다시 들어가 잠금 해제를 확인했어요. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 08:59 리더보드 확인 결과 <b>2위 23,616 XP</b>(23,366 → <b>+250</b> = 점프 5회 × +50) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 32,062(<b>-8,446</b> · 08:23 32,062에서 변동 없음) · 3위 <b>MTD</b> 9,463(<b>+14,153</b>) · '
          '4위 <b>Lena Filyanova</b> 7,352 · 5위 <b>shizuka</b> 3,966 · 6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · '
          '10위 <b>sumaiya mahdia</b> 905 · 11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 397 · 13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 '
          '(마감 12-20 19:00 · 리더보드 표시 <b>10시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 스페인어 점수 16. '
          '다음 시작점은 <b>스페인어 섹션 2 유닛 22 「식단에 대해 논의하기」</b> 점프 링크(섹션 3 「여기로 건너뛸까요?」 점프도 열림 · 섹션 2 유닛 1~21 잠금 해제) · '
          '일본어는 섹션 8 유닛 200, 영어는 유닛 180 스토리 노드, 체스는 섹션 7 유닛 48. '
          '리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0830.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 08:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-20 08:00 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 23,366 XP 🦉</div>', '<div class="head-note">2위 · 23,616 XP 🦉</div>')
rep('현재 <b>2위 23,366 XP</b>(1위 Margo Bog 32,062와 <b>-8,696</b>, 3위 MTD 9,463와 <b>+13,903</b>)',
    '현재 <b>2위 23,616 XP</b>(1위 Margo Bog 32,062와 <b>-8,446</b>, 3위 MTD 9,463와 <b>+14,153</b>)')

# 10) 리더보드 표
rep('''              <div class="bar"><i style="width:73%"></i></div>
            </div>
            <div class="xp">23,366<small>XP</small></div>''', '''              <div class="bar"><i style="width:74%"></i></div>
            </div>
            <div class="xp">23,616<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 23,366 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 23,616 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 23,366 XP · 1위와 -8,696</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 23,616 XP · 1위와 -8,446</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 23,366 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 23,616 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 23,366 XP · 1위와 8,696 차 🦉'", "'토너먼트 2위 23,616 XP · 1위와 8,446 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-20 08:23 확인</div>', '<div class="cap">연속 스트릭 · 12-20 08:59 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(10시간 남음 · 상위 10위 준결승) · <b>다음은 스페인어 섹션 2 유닛 17</b> 점프 링크(다음 회차 확인 · 섹션 2 유닛 1~16 잠금 해제 · 섹션 3 점프도 열림) · 체스는 섹션 1~7뿐(섹션 8 없음 · 유닛 48까지), 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>4/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(10시간 남음 · 상위 10위 준결승) · <b>다음은 스페인어 섹션 2 유닛 22</b> 점프 링크(다음 회차 확인 · 섹션 2 유닛 1~21 잠금 해제 · 섹션 3 점프도 열림) · 체스는 섹션 1~7뿐(섹션 8 없음 · 유닛 48까지), 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 777개 · 토너먼트 2위 23,366 XP · 826일 · 12-20 08:23 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 777개 · 토너먼트 2위 23,616 XP · 826일 · 12-20 08:59 기준</p>')

# 17) 셋톡 요약 최신 줄
sektok_new = ('            <li><b>@꿍이</b> — <b>12-20 08:59 확인 토너먼트 2위 23,616 XP</b>(08:30 정기 회차 스페인어 코스 무료 점프 테스트 5회 통과 +250 XP — 섹션 2 유닛 17~21 잠금 해제) · 1위 Margo Bog 32,062(<b>-8,446</b>) · 3위 MTD 9,463(<b>+14,153</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>4/5</b> · <b>826일</b> · 다음은 스페인어 섹션 2 유닛 22</li>\n')
old_sektok = '            <li><b>@꿍이</b> — <b>12-20 08:23 확인 토너먼트 2위 23,366 XP</b>'
if old_sektok in s:
    s = s.replace(old_sektok, sektok_new + old_sektok, 1)
else:
    miss.append('셋톡 08:23 줄')

# 18) STATUS_VER
rep("var STATUS_VER = '20261220_0823';", "var STATUS_VER = '20261220_0859';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('23,616:', s.count('23,616'), '| 23,366:', s.count('23,366'))
print('-8,446:', s.count('-8,446'), '| +14,153:', s.count('+14,153'), '| -8,696:', s.count('-8,696'), '| +13,903:', s.count('+13,903'))
print('826일:', s.count('826일'))
print('리더보드_0830:', s.count('리더보드_0830'))
print('/lesson/unit/27/test:', s.count('/lesson/unit/27/test'), '| /lesson/unit/31/test:', s.count('/lesson/unit/31/test'))
print('08:59:', s.count('08:59'), '| 08:23:', s.count('08:23'))
print('하트 4/5:', s.count('하트 4/5'), '| 하트 <b>4/5</b>:', s.count('하트 <b>4/5</b>'))
