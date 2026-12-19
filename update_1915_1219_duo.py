#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 18:50 정기 회차(체스 섹션 6 유닛 7~11 무료 점프 테스트 5회 통과, 19:15 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 17,517 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 17,767 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 18:48 확인 <b>토너먼트 2위</b> · 17,517 XP<br>1위 Margo Bog 26,764(<b>-9,247</b>) · 3위 MTD 8,963(<b>+8,554</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 19:15 확인 <b>토너먼트 2위</b> · 17,767 XP<br>1위 Margo Bog 28,433(<b>-10,666</b>) · 3위 MTD 8,963(<b>+8,804</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 19:15 확인 <b>토너먼트 2위 · 17,767 XP</b>'
            '(18:48 17,517 → <b>+250</b> = 이번 회차 체스 무료 점프 테스트 5회 × +50) · '
            '1위와 <b>-10,666</b> · 3위와 <b>+8,804</b>예요. 1위 Margo Bog 28,433 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,734예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1일</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '18:50 정기 회차로 체스 섹션 6 점프 테스트 5회 — <b>유닛 7 「종반전 킹 활동」</b>(<code>/lesson/unit/112/test</code> · 8퍼즐) · '
            '<b>유닛 8 「폰 구조」</b>(<code>/lesson/unit/113/test</code> · 8퍼즐) · '
            '<b>유닛 9 「폰 고정과 폰 돌파」</b>(<code>/lesson/unit/114/test</code> · 8퍼즐) · '
            '<b>유닛 10 「나이트와 비숍 교환하기」</b>(<code>/lesson/unit/115/test</code> · 8퍼즐) · '
            '<b>유닛 11 「포획을 계산」</b>(<code>/lesson/unit/116/test</code> · 8퍼즐) — 를 통과해 <b>유닛 7~11이 열렸어요</b>(+250 XP). '
            '다음은 <b>체스 섹션 6 유닛 12</b> 점프 링크(<code>/lesson/unit/117/test</code>, 섹션 7 건너뛰기 링크도 남음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 17,517 XP</span>', '<span>토너먼트 2위 · 17,767 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 18:48 · 토너먼트 2위 17,517 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 19:15 · 토너먼트 2위 17,767 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>18:48 확인 · 17,517 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>19:15 확인 · 17,767 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>17,517 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>17,767 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 26,764(<b>-9,247</b>) · 3위 MTD 8,963(<b>+8,554</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 28,433(<b>-10,666</b>) · 3위 MTD 8,963(<b>+8,804</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,734</p>')

# 7) 새 회차 줄 삽입 (18:20 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">18:20 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">18:50 정기 회차(18:51~19:14 학습 · 19:15 리더보드 확인): '
            '체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
            '① <b>유닛 7 「종반전 킹 활동」</b>(<code>/lesson/unit/112/test</code> · 8퍼즐) → <b>유닛 7 잠금 해제</b> '
            '② <b>유닛 8 「폰 구조」</b>(<code>/lesson/unit/113/test</code> · 8퍼즐) → <b>유닛 8 잠금 해제</b> '
            '③ <b>유닛 9 「폰 고정과 폰 돌파」</b>(<code>/lesson/unit/114/test</code> · 8퍼즐) → <b>유닛 9 잠금 해제</b> '
            '④ <b>유닛 10 「나이트와 비숍 교환하기」</b>(<code>/lesson/unit/115/test</code> · 8퍼즐) → <b>유닛 10 잠금 해제</b> '
            '⑤ <b>유닛 11 「포획을 계산」</b>(<code>/lesson/unit/116/test</code> · 8퍼즐) → <b>유닛 11 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 19:15 리더보드 확인 · <b>토너먼트 2위 17,767 XP</b>(18:48 17,517 → <b>+250</b>) · '
            '1위 Margo Bog 28,433(<b>-10,666</b>) · 3위 MTD 8,963(<b>+8,804</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,734 · '
            '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 Kei 1,791 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('18:20 회차 줄 앵커')

# 8) 상세 노트 추가 (18:20 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 18:50 정기 회차</b>(18:51~19:14 학습 · 19:15 리더보드 확인) — 토요일 저녁 6시 50분 정기 회차예요. '
          '체스 섹션 6의 무료 점프 테스트 <b>5회를 통과</b>해 17,517 → <b>17,767 XP</b>(<b>+250</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 7 「종반전 킹 활동」 점프 테스트</b>(<code>/lesson/unit/112/test</code> · 8퍼즐) → <b>유닛 7 잠금 해제</b>(+50 XP) — '
          'c2c4 d5d6 c4c5 b6c5 b4c5 · e3e4 f5g4 e4e5 e7f5 e5d6 · d2d4 c5b6 d4d5 e6d7 d5c6 · c3c4 d5f7 c4c5 b6c5 b4c5 · '
          'f3e5 c6e5 d2d4 c5d6 d4e5 · f3e5 c6e5 d3d4 c5d6 d4e5 · f3e5 c6e5 d3d4 c5d6 d4e5 · f3e5 c6e5 d2d4 d8e7 d4c5. '
          '② <b>유닛 8 「폰 구조」 점프 테스트</b>(<code>/lesson/unit/113/test</code> · 8퍼즐) → <b>유닛 8 잠금 해제</b>(+50 XP) — '
          'e5f5 f7g7 f5g5 g7h7 g5h5 · c4d6 c7d6 b5a5 · e6d6 · e1e5 f4e5 c4b5 e5d4 b5a5 · f2f4 e5e4 b6e6 · c2d1 e3e2 d1e2 · '
          'c8f8 a7f7 f8f7 · g3g4 e4g4 h3g4. '
          '③ <b>유닛 9 「폰 고정과 폰 돌파」 점프 테스트</b>(<code>/lesson/unit/114/test</code> · 8퍼즐) → <b>유닛 9 잠금 해제</b>(+50 XP) — '
          'd3a6 c8b8 f3e5 · h6h7 e7d8 f2c2 · b3b7 f7e6 f3f4 · d5f7 d7d8 b5e2 · a4c2 b4c4 c2c4 · c2a4 b4a6 a4a6 · '
          'a8d8 b7d5 d8d5 · a3b2 a5c3 b2c3. '
          '④ <b>유닛 10 「나이트와 비숍 교환하기」 점프 테스트</b>(<code>/lesson/unit/115/test</code> · 8퍼즐) → <b>유닛 10 잠금 해제</b>(+50 XP) — '
          'c1h6 g7h6 · f4d6 c7d6 · c3b5 a6b5 · b4c5 d6c5 · d1f3 · e1e3 · h3g4 · d2c3. '
          '⑤ <b>유닛 11 「포획을 계산」 점프 테스트</b>(<code>/lesson/unit/116/test</code> · 8퍼즐) → <b>유닛 11 잠금 해제</b>(+50 XP) — '
          'g4g5 · a4a5 · b2b4 · a2a4 · h5h6 f6g5 h6g7 · a5a6 b7a6 b5c6 · d5d6 c7d6 c5b6 · f4f5 g6f5 g4h5. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 19:15 리더보드 확인 결과 <b>2위 17,767 XP</b>(18:48 17,517 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 28,433(<b>-10,666</b>) · 3위 <b>MTD</b> 8,963(<b>+8,804</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,734 · '
          '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 347 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>1일</b> 남음 · 23시간 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 12</b> 점프 링크(<code>/lesson/unit/117/test</code>, 섹션 7 건너뛰기 링크도 남음) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1850.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 18:20 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 18:20 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 17,517 XP 🦉</div>', '<div class="head-note">2위 · 17,767 XP 🦉</div>')
rep('현재 <b>2위 17,517 XP</b>(1위 Margo Bog 26,764와 <b>-9,247</b>, 3위 MTD 8,963와 <b>+8,554</b>)',
    '현재 <b>2위 17,767 XP</b>(1위 Margo Bog 28,433와 <b>-10,666</b>, 3위 MTD 8,963와 <b>+8,804</b>)')

# 10) 리더보드 표: 1위 + 내 행 + 3·4위
rep('''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">26,764<small>XP</small></div>''',
    '''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">28,433<small>XP</small></div>''')
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:65%"></i></div>
            </div>
            <div class="xp">17,517<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">17,767<small>XP</small></div>''')
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:34%"></i></div>
            </div>
            <div class="xp">8,963<small>XP</small></div>''',
    '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:32%"></i></div>
            </div>
            <div class="xp">8,963<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:27%"></i></div>
            </div>
            <div class="xp">7,096<small>XP</small></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:25%"></i></div>
            </div>
            <div class="xp">7,096<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 17,517 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 17,767 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 17,517 XP · 1위와 -9,247</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 17,767 XP · 1위와 -10,666</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 17,517 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 17,767 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 17,517 XP · 1위와 9,247 차 🦉'", "'토너먼트 2위 17,767 XP · 1위와 10,666 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 18:48 확인</div>', '<div class="cap">연속 스트릭 · 12-19 19:15 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 7</b> 「종반전 킹 활동」 점프 링크(유닛 2~6 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 12</b> 점프 링크(<code>/lesson/unit/117/test</code>, 유닛 7~11 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 17,517 XP · 825일 · 12-19 18:48 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 17,767 XP · 825일 · 12-19 19:15 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 18:48 확인 토너먼트 2위 17,517 XP</b>(18:20 정기 회차 체스 섹션 6 유닛 2~6 무료 점프 테스트 5회 통과 +250 XP · 유닛 2~6 잠금 해제) · 1위 Margo Bog 26,764(<b>-9,247</b>) · 3위 MTD 8,963(<b>+8,554</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 7 「종반전 킹 활동」 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-19 19:15 확인 토너먼트 2위 17,767 XP</b>(18:50 정기 회차 체스 섹션 6 유닛 7~11 무료 점프 테스트 5회 통과 +250 XP · 유닛 7~11 잠금 해제) · 1위 Margo Bog 28,433(<b>-10,666</b>) · 3위 MTD 8,963(<b>+8,804</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 12 점프 링크</li>')

# 18) 저녁 브리핑 요약 속 듀오링고 수치·듀오링고 탭 보석 칩 정합
rep('듀오링고 <b>2위 추격</b>(17,517 XP · 825일)', '듀오링고 <b>2위 추격</b>(17,767 XP · 825일)')
rep('<span class="chip g"><i></i>보석 617</span>', '<span class="chip g"><i></i>보석 777</span>')

# 19) STATUS_VER
rep("var STATUS_VER = '20261219_1900';", "var STATUS_VER = '20261219_1915';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('17,767:', s.count('17,767'), '| 17,517:', s.count('17,517'))
print('28,433:', s.count('28,433'), '| -10,666:', s.count('-10,666'), '| +8,804:', s.count('+8,804'))
print('8,963:', s.count('8,963'), '| 7,096:', s.count('7,096'), '| 26,764:', s.count('26,764'))
print('19:15:', s.count('19:15'), '| 17,767 XP:', s.count('17,767 XP'))
print('18:50 정기 회차:', s.count('18:50 정기 회차'))
print('보석 617 chip:', s.count('<span class="chip g"><i></i>보석 617</span>'))
