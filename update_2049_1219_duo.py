#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 20:25 정기 회차(체스 섹션 6 유닛 22~26 무료 점프 테스트 5회 통과, 20:49 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 18,277 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 18,527 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 20:20 확인 <b>토너먼트 2위</b> · 18,277 XP<br>1위 Margo Bog 29,608(<b>-11,331</b>) · 3위 MTD 8,963(<b>+9,314</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 20:49 확인 <b>토너먼트 2위</b> · 18,527 XP<br>1위 Margo Bog 29,608(<b>-11,081</b>) · 3위 MTD 8,963(<b>+9,564</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 20:49 확인 <b>토너먼트 2위 · 18,527 XP</b>'
            '(20:20 18,277 → <b>+250</b> = 이번 회차 체스 무료 점프 테스트 5회 통과) · '
            '1위와 <b>-11,081</b> · 3위와 <b>+9,564</b>예요. 1위 Margo Bog 29,608 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 22시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '20:25 정기 회차로 체스 섹션 6 점프 테스트 5회 — <b>유닛 22 「적의 위협을 파악하세요」</b>(<code>/lesson/unit/127/test</code> · 8퍼즐) · '
            '<b>유닛 23 「고급 체크메이트 시야」</b>(<code>/lesson/unit/128/test</code> · 8퍼즐) · '
            '<b>유닛 24 「전술적 메이트 위협」</b>(<code>/lesson/unit/129/test</code> · 8퍼즐) · '
            '<b>유닛 25 「스큐어」</b>(<code>/lesson/unit/130/test</code> · 8퍼즐) · '
            '<b>유닛 26 「후퇴하는 수」</b>(<code>/lesson/unit/131/test</code> · 8퍼즐) — 를 통과해 <b>유닛 22~26이 열렸어요</b>(+250 XP). '
            '다음은 <b>체스 섹션 6 유닛 27 「나이트와 비숍의 포크」</b> 점프 링크(<code>/lesson/unit/132/test</code>, 섹션 7 건너뛰기 링크도 남음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 18,277 XP</span>', '<span>토너먼트 2위 · 18,527 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 20:20 · 토너먼트 2위 18,277 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 20:49 · 토너먼트 2위 18,527 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>20:20 확인 · 18,277 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>20:49 확인 · 18,527 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>18,277 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>18,527 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-11,331</b>) · 3위 MTD 8,963(<b>+9,314</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-11,081</b>) · 3위 MTD 8,963(<b>+9,564</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (19:55 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">19:55 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">20:25 정기 회차(20:26~20:47 학습 · 20:49 리더보드 확인): '
            '체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +250 XP) — '
            '① <b>유닛 22 「적의 위협을 파악하세요」</b>(<code>/lesson/unit/127/test</code> · 8퍼즐) → <b>유닛 22 잠금 해제</b> '
            '② <b>유닛 23 「고급 체크메이트 시야」</b>(<code>/lesson/unit/128/test</code> · 8퍼즐) → <b>유닛 23 잠금 해제</b> '
            '③ <b>유닛 24 「전술적 메이트 위협」</b>(<code>/lesson/unit/129/test</code> · 8퍼즐) → <b>유닛 24 잠금 해제</b> '
            '④ <b>유닛 25 「스큐어」</b>(<code>/lesson/unit/130/test</code> · 8퍼즐) → <b>유닛 25 잠금 해제</b> '
            '⑤ <b>유닛 26 「후퇴하는 수」</b>(<code>/lesson/unit/131/test</code> · 8퍼즐) → <b>유닛 26 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 20:49 리더보드 확인 · <b>토너먼트 2위 18,527 XP</b>(20:20 18,277 → <b>+250</b>) · '
            '1위 Margo Bog 29,608(<b>-11,081</b>) · 3위 MTD 8,963(<b>+9,564</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966 · '
            '6위 けっけ 2,080 · 7위 Kei 1,939 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('19:55 회차 줄 앵커')

# 8) 상세 노트 추가 (19:55 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 20:25 정기 회차</b>(20:26~20:47 학습 · 20:49 리더보드 확인) — 토요일 밤 8시 25분 정기 회차예요. '
          '체스 섹션 6의 무료 점프 테스트 <b>5회를 통과</b>해 18,277 → <b>18,527 XP</b>(<b>+250</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 22 「적의 위협을 파악하세요」 점프 테스트</b>(<code>/lesson/unit/127/test</code> · 8퍼즐) → <b>유닛 22 잠금 해제</b> — '
          '1. d7b6 a8a7 2. b6a4 b3b2 3. a4b2 · 2. f7e5 c3c2 2. e5d3 c2c1q 3. d3c1 · '
          '3. b7d6 e8d8 2. d6e4 h3h2 3. e4g3 h2h1q 4. g3h1 · 4. h6f7 d8c7 2. f7e5 g3g2 3. e5f3 g2g1q 4. f3g1 · '
          '5. f4h3 f3g3 2. h3g5 h4h3 3. g5h3 · 6. b5a3 c4b3 2. a3b5 a4a3 3. b5a3 · '
          '7. f3h2 f2g2 2. h2g4 g2g3 3. g4e3 h3h2 4. e3f1 g3g2 5. f1h2 · 8. b4a2 c3b2 2. a2b4 a3a2 3. b4a2. '
          '② <b>유닛 23 「고급 체크메이트 시야」 점프 테스트</b>(<code>/lesson/unit/128/test</code> · 8퍼즐) → <b>유닛 23 잠금 해제</b> — '
          '개념 복습 4문제(안전한 재포획) + 4문제(갇힌 기물 풀기): 1. c4d5 · 2. a4c4 · 3. h5f4 · 4. f7b7 · 5. c2c4 · 6. a2a4 · '
          '7. f3f4 g7g6 2. h5e2 · 8. c2c3 a7a5 2. b4c2. '
          '③ <b>유닛 24 「전술적 메이트 위협」 점프 테스트</b>(<code>/lesson/unit/129/test</code> · 8퍼즐) → <b>유닛 24 잠금 해제</b> — '
          '1. g4h4 · 2. c4e6 · 3. d6a3 · 4. g4g5 · 5. a4a8 b6d8 2. a8d8 · 6. d3g6 b3f7 2. g6f7 · 7. b7b8 a8b8 2. b1b8 · 8. d6e5. '
          '④ <b>유닛 25 「스큐어」 점프 테스트</b>(<code>/lesson/unit/130/test</code> · 8퍼즐) → <b>유닛 25 잠금 해제</b> — '
          '1. d4d5 d8f6 2. d5a8 · 2. b5c7 f7f6 2. c7a8 · 3. c6c2 g8f6 2. c2b2 · 4. d1c2 c6b8 2. c2h7 · '
          '5. b2b7 c7c8 2. h5f7 · 6. b1d1 d3e5 2. d1d8 · 7. a3b2 c3d5 2. g4g7 · 8. a1e1 e3a7 2. e1e8. '
          '⑤ <b>유닛 26 「후퇴하는 수」 점프 테스트</b>(<code>/lesson/unit/131/test</code> · 8퍼즐) → <b>유닛 26 잠금 해제</b> — '
          '1. a2a8 b8b7 2. a8g8 · 2. g4g8 f8e7 2. g8c8 · 3. h4h3 d3e4 2. h3a3 · 4. g3e5 f6f5 2. e5h8 · '
          '5. c1g5 e7d7 2. g5d8 · 6. d2c3 e5e6 2. c3f6 · 7. a4b4 b5a5 2. b4b7 · 8. b1a1 a6b5 2. a1a8. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 20:49 리더보드 확인 결과 <b>2위 18,527 XP</b>(20:20 18,277 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,608(<b>-11,081</b>) · 3위 <b>MTD</b> 8,963(<b>+9,564</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,966 · '
          '6위 けっけ 2,080 · 7위 <b>Kei</b> 1,939 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 347 · '
          '13위 naorion 282 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>22시간</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 27 「나이트와 비숍의 포크」</b> 점프 링크(<code>/lesson/unit/132/test</code>, 섹션 7 건너뛰기 링크도 남음) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_2025.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 19:55 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 19:55 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 18,277 XP 🦉</div>', '<div class="head-note">2위 · 18,527 XP 🦉</div>')
rep('현재 <b>2위 18,277 XP</b>(1위 Margo Bog 29,608와 <b>-11,331</b>, 3위 MTD 8,963와 <b>+9,314</b>)',
    '현재 <b>2위 18,527 XP</b>(1위 Margo Bog 29,608와 <b>-11,081</b>, 3위 MTD 8,963와 <b>+9,564</b>)')

# 10) 리더보드 표: 내 행 XP·바 비율, 7·8위 자리 바뀜
rep('''            <div class="nm">다율</div>
              <div class="bar"><i style="width:62%"></i></div>
            </div>
            <div class="xp">18,277<small>XP</small></div>''',
    '''            <div class="nm">다율</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">18,527<small>XP</small></div>''')
rep('''          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">조성호</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">1,938<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">Kei</div>
              <div class="bar"><i style="width:6%"></i></div>
            </div>
            <div class="xp">1,791<small>XP</small></div>
          </div>''',
    '''          <div class="lb-row">
            <div class="rk">7</div>
            <div class="who">
              <div class="nm">Kei</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">1,939<small>XP</small></div>
          </div>
          <div class="lb-row">
            <div class="rk">8</div>
            <div class="who">
              <div class="nm">조성호</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">1,938<small>XP</small></div>
          </div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 18,277 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 18,527 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 18,277 XP · 1위와 -11,331</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 18,527 XP · 1위와 -11,081</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 18,277 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 18,527 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 18,277 XP · 1위와 11,331 차 🦉'", "'토너먼트 2위 18,527 XP · 1위와 11,081 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 20:20 확인</div>', '<div class="cap">연속 스트릭 · 12-19 20:49 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(22시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 22 「적의 위협을 파악하세요」</b> 점프 링크(<code>/lesson/unit/127/test</code>, 유닛 17~21 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(22시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 27 「나이트와 비숍의 포크」</b> 점프 링크(<code>/lesson/unit/132/test</code>, 유닛 22~26 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 18,277 XP · 825일 · 12-19 20:20 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 18,527 XP · 825일 · 12-19 20:49 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 20:20 확인 토너먼트 2위 18,277 XP</b>(19:55 정기 회차 체스 섹션 6 유닛 17~21 무료 점프 테스트 5회 통과 +260 XP · 유닛 17~21 잠금 해제) · 1위 Margo Bog 29,608(<b>-11,331</b>) · 3위 MTD 8,963(<b>+9,314</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 22 「적의 위협을 파악하세요」 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-19 20:49 확인 토너먼트 2위 18,527 XP</b>(20:25 정기 회차 체스 섹션 6 유닛 22~26 무료 점프 테스트 5회 통과 +250 XP · 유닛 22~26 잠금 해제) · 1위 Margo Bog 29,608(<b>-11,081</b>) · 3위 MTD 8,963(<b>+9,564</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 27 「나이트와 비숍의 포크」 점프 링크</li>')

# 18) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(18,277 XP · 825일)', '듀오링고 <b>2위 추격</b>(18,527 XP · 825일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261219_2020';", "var STATUS_VER = '20261219_2049';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('18,527:', s.count('18,527'), '| 18,277:', s.count('18,277'))
print('-11,081:', s.count('-11,081'), '| +9,564:', s.count('+9,564'), '| -11,331:', s.count('-11,331'))
print('20:49:', s.count('20:49'), '| 20:25 정기 회차:', s.count('20:25 정기 회차'))
print('리더보드_2025:', s.count('리더보드_2025'))
