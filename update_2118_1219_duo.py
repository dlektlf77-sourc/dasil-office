#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 20:55 정기 회차(체스 섹션 6 유닛 27~31 무료 점프 테스트 5회 통과, 21:18 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 18,527 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 18,777 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 20:49 확인 <b>토너먼트 2위</b> · 18,527 XP<br>1위 Margo Bog 29,608(<b>-11,081</b>) · 3위 MTD 8,963(<b>+9,564</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 21:18 확인 <b>토너먼트 2위</b> · 18,777 XP<br>1위 Margo Bog 29,608(<b>-10,831</b>) · 3위 MTD 8,963(<b>+9,814</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 21:18 확인 <b>토너먼트 2위 · 18,777 XP</b>'
            '(20:49 18,527 → <b>+250</b> = 이번 회차 체스 무료 점프 테스트 5회 통과) · '
            '1위와 <b>-10,831</b> · 3위와 <b>+9,814</b>예요. 1위 Margo Bog 29,608 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 21시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '20:55 정기 회차로 체스 섹션 6 점프 테스트 5회 — <b>유닛 27 「나이트와 비숍의 포크」</b>(<code>/lesson/unit/132/test</code> · 8퍼즐) · '
            '<b>유닛 28 「핀」</b>(<code>/lesson/unit/133/test</code> · 8퍼즐) · '
            '<b>유닛 29 「핀에서 벗어나기」</b>(<code>/lesson/unit/134/test</code> · 8퍼즐) · '
            '<b>유닛 30 「퀸과 비숍 메이트」</b>(<code>/lesson/unit/135/test</code> · 8퍼즐) · '
            '<b>유닛 31 「과부하 전술」</b>(<code>/lesson/unit/136/test</code> · 8퍼즐) — 를 통과해 <b>유닛 27~31이 열렸어요</b>(+250 XP). '
            '다음은 <b>체스 섹션 6 유닛 32 「오페라 메이트」</b> 점프 링크(<code>/lesson/unit/137/test</code>, 섹션 7 건너뛰기 링크도 남음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 18,527 XP</span>', '<span>토너먼트 2위 · 18,777 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 20:49 · 토너먼트 2위 18,527 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 21:18 · 토너먼트 2위 18,777 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>20:49 확인 · 18,527 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>21:18 확인 · 18,777 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>18,527 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>18,777 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-11,081</b>) · 3위 MTD 8,963(<b>+9,564</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-10,831</b>) · 3위 MTD 8,963(<b>+9,814</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (20:25 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">20:25 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">20:55 정기 회차(20:56~21:08 학습 · 21:18 리더보드 확인): '
            '체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +250 XP) — '
            '① <b>유닛 27 「나이트와 비숍의 포크」</b>(<code>/lesson/unit/132/test</code> · 8퍼즐) → <b>유닛 27 잠금 해제</b> '
            '② <b>유닛 28 「핀」</b>(<code>/lesson/unit/133/test</code> · 8퍼즐) → <b>유닛 28 잠금 해제</b> '
            '③ <b>유닛 29 「핀에서 벗어나기」</b>(<code>/lesson/unit/134/test</code> · 8퍼즐) → <b>유닛 29 잠금 해제</b> '
            '④ <b>유닛 30 「퀸과 비숍 메이트」</b>(<code>/lesson/unit/135/test</code> · 8퍼즐) → <b>유닛 30 잠금 해제</b> '
            '⑤ <b>유닛 31 「과부하 전술」</b>(<code>/lesson/unit/136/test</code> · 8퍼즐) → <b>유닛 31 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 21:18 리더보드 확인 · <b>토너먼트 2위 18,777 XP</b>(20:49 18,527 → <b>+250</b>) · '
            '1위 Margo Bog 29,608(<b>-10,831</b>) · 3위 MTD 8,963(<b>+9,814</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966 · '
            '6위 けっけ 2,080 · 7위 Kei 1,939 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('20:25 회차 줄 앵커')

# 8) 상세 노트 추가 (20:25 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 20:55 정기 회차</b>(20:56~21:08 학습 · 21:18 리더보드 확인) — 토요일 밤 8시 55분 정기 회차예요. '
          '체스 섹션 6의 무료 점프 테스트 <b>5회를 통과</b>해 18,527 → <b>18,777 XP</b>(<b>+250</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 27 「나이트와 비숍의 포크」 점프 테스트</b>(<code>/lesson/unit/132/test</code> · 8퍼즐) → <b>유닛 27 잠금 해제</b> — '
          '1. d5d2 c2c8 2. d2b2 · 2. e5f3 d2a2 2. f3h4 · 3. h7h4 · 4. e6h3 · 5. h6e3 · 6. b4e1 f2f3 2. e1h4 · '
          '7. a4d1 g4h3 2. d1h5 · 8. b5c3 d2f3 2. g2f3. '
          '② <b>유닛 28 「핀」 점프 테스트</b>(<code>/lesson/unit/133/test</code> · 8퍼즐) → <b>유닛 28 잠금 해제</b> — '
          '1. d5b4 c6c5 2. b4d3 · 2. e4f6 g8g7 2. f6d5 · 3. d6e8 c7c8 2. e8g7 h5g6 3. e4g6 · '
          '4. e5g6 h8h7 2. g6f4 f8f5 3. e4f5 · 5. d2b4 a3a2 2. b4f8 · 6. f1b5 e8e7 2. b5a6 · '
          '7. c4d3 e5e4 2. d3e4 f5f6 3. e4c2 · 8. a3e7 f6d4 2. e7d8 d4c4 3. e1e8 c4g8 4. e8g8. '
          '③ <b>유닛 29 「핀에서 벗어나기」 점프 테스트</b>(<code>/lesson/unit/134/test</code> · 8퍼즐) → <b>유닛 29 잠금 해제</b> — '
          '1. f1c4 a6b4 2. c4e6 · 2. d3c4 g8f8 2. c4e6 · 3. c3b4 a5b4 2. a1a8 · 4. d3b5 a6b5 2. a1a8 · '
          '5. g3g6 g8h8 2. g6g7 · 6. d3g6 · 7. g1g6 · 8. c4c5 d6c5 2. d1d8. '
          '④ <b>유닛 30 「퀸과 비숍 메이트」 점프 테스트</b>(<code>/lesson/unit/135/test</code> · 8퍼즐) → <b>유닛 30 잠금 해제</b> — '
          '1. c3a1 · 2. e1h1 · 3. g1g3 · 4. c3c1 · 5. d1a4 c8d7 2. a4b4 · 6. h6g6 g8h8 2. g6g4 · '
          '7. d1a4 c8d7 2. a4b4 · 8. h5g4 e5g5 2. g4b4. '
          '⑤ <b>유닛 31 「과부하 전술」 점프 테스트</b>(<code>/lesson/unit/136/test</code> · 8퍼즐) → <b>유닛 31 잠금 해제</b> — '
          '1. e6f7 e8d7 2. b3e6 · 2. h3h7 h8h7 2. f6h6 · 3. e2a6 c8b8 2. c6b7 · 4. h1h8 g8h8 2. g6h7 · '
          '5. f3a8 g8h7 2. a8h8 · 6. a3a8 g8h7 2. a8h8 · 7. e2h5 e8f8 2. h5f7 · 8. d1h5 e8f8 2. h5f7. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 21:18 리더보드 확인 결과 <b>2위 18,777 XP</b>(20:49 18,527 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,608(<b>-10,831</b>) · 3위 <b>MTD</b> 8,963(<b>+9,814</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,966 · '
          '6위 けっけ 2,080 · 7위 <b>Kei</b> 1,939 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 347 · '
          '13위 naorion 282 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>21시간</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 32 「오페라 메이트」</b> 점프 링크(<code>/lesson/unit/137/test</code>, 섹션 7 건너뛰기 링크도 남음) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_2055.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 20:25 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 20:25 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 18,527 XP 🦉</div>', '<div class="head-note">2위 · 18,777 XP 🦉</div>')
rep('현재 <b>2위 18,527 XP</b>(1위 Margo Bog 29,608와 <b>-11,081</b>, 3위 MTD 8,963와 <b>+9,564</b>)',
    '현재 <b>2위 18,777 XP</b>(1위 Margo Bog 29,608와 <b>-10,831</b>, 3위 MTD 8,963와 <b>+9,814</b>)')

# 10) 리더보드 표: 내 행 XP·바 비율 (18,777 / 29,608 = 63.4% → 63% 유지)
rep('''            <div class="nm">다율</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">18,527<small>XP</small></div>''',
    '''            <div class="nm">다율</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">18,777<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 18,527 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 18,777 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 18,527 XP · 1위와 -11,081</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 18,777 XP · 1위와 -10,831</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 18,527 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 18,777 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 18,527 XP · 1위와 11,081 차 🦉'", "'토너먼트 2위 18,777 XP · 1위와 10,831 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 20:49 확인</div>', '<div class="cap">연속 스트릭 · 12-19 21:18 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(22시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 27 「나이트와 비숍의 포크」</b> 점프 링크(<code>/lesson/unit/132/test</code>, 유닛 22~26 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(21시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 32 「오페라 메이트」</b> 점프 링크(<code>/lesson/unit/137/test</code>, 유닛 27~31 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 18,527 XP · 825일 · 12-19 20:49 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 18,777 XP · 825일 · 12-19 21:18 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 20:49 확인 토너먼트 2위 18,527 XP</b>(20:25 정기 회차 체스 섹션 6 유닛 22~26 무료 점프 테스트 5회 통과 +250 XP · 유닛 22~26 잠금 해제) · 1위 Margo Bog 29,608(<b>-11,081</b>) · 3위 MTD 8,963(<b>+9,564</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 27 「나이트와 비숍의 포크」 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-19 21:18 확인 토너먼트 2위 18,777 XP</b>(20:55 정기 회차 체스 섹션 6 유닛 27~31 무료 점프 테스트 5회 통과 +250 XP · 유닛 27~31 잠금 해제) · 1위 Margo Bog 29,608(<b>-10,831</b>) · 3위 MTD 8,963(<b>+9,814</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 32 「오페라 메이트」 점프 링크</li>')

# 18) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(18,527 XP · 825일)', '듀오링고 <b>2위 추격</b>(18,777 XP · 825일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261219_2049';", "var STATUS_VER = '20261219_2118';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('18,777:', s.count('18,777'), '| 18,527:', s.count('18,527'))
print('-10,831:', s.count('-10,831'), '| +9,814:', s.count('+9,814'), '| -11,081:', s.count('-11,081'))
print('21:18:', s.count('21:18'), '| 20:55 정기 회차:', s.count('20:55 정기 회차'))
print('리더보드_2055:', s.count('리더보드_2055'))
print('유닛 137:', s.count('/lesson/unit/137/test'), '| 유닛 27~31:', s.count('유닛 27~31'))
print('21시간:', s.count('21시간'), '| 22시간:', s.count('22시간'))
