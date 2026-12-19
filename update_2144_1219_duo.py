#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 21:25 정기 회차(체스 섹션 6 유닛 32~36 무료 점프 테스트 5회 통과, 21:44 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 18,777 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 19,027 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 21:18 확인 <b>토너먼트 2위</b> · 18,777 XP<br>1위 Margo Bog 29,608(<b>-10,831</b>) · 3위 MTD 8,963(<b>+9,814</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 21:44 확인 <b>토너먼트 2위</b> · 19,027 XP<br>1위 Margo Bog 29,608(<b>-10,581</b>) · 3위 MTD 8,963(<b>+10,064</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 21:44 확인 <b>토너먼트 2위 · 19,027 XP</b>'
            '(18,777 → <b>+250</b> = 이번 회차 체스 무료 점프 테스트 5회 통과) · '
            '1위와 <b>-10,581</b> · 3위와 <b>+10,064</b>예요. 1위 Margo Bog 29,608 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 21시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '21:25 정기 회차로 체스 섹션 6 점프 테스트 5회 — <b>유닛 32 「오페라 메이트」</b>(<code>/lesson/unit/137/test</code> · 8퍼즐) · '
            '<b>유닛 33 「캐쓸링 막기」</b>(<code>/lesson/unit/138/test</code> · 8퍼즐) · '
            '<b>유닛 34 「체크하는 인터메조」</b>(<code>/lesson/unit/139/test</code> · 8퍼즐) · '
            '<b>유닛 35 「훅 메이트」</b>(<code>/lesson/unit/140/test</code> · 8퍼즐) · '
            '<b>유닛 36 「이름이 붙은 메이트 막기」</b>(<code>/lesson/unit/141/test</code> · 8퍼즐) — 를 통과해 <b>유닛 32~36이 열렸어요</b>(+250 XP). '
            '다음은 <b>체스 섹션 6 유닛 37 「퀸과 룩의 포크」</b> 점프 링크(<code>/lesson/unit/142/test</code>, 섹션 7 건너뛰기 링크도 남음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 18,777 XP</span>', '<span>토너먼트 2위 · 19,027 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 21:18 · 토너먼트 2위 18,777 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 21:44 · 토너먼트 2위 19,027 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>21:18 확인 · 18,777 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>21:44 확인 · 19,027 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>18,777 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>19,027 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-10,831</b>) · 3위 MTD 8,963(<b>+9,814</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-10,581</b>) · 3위 MTD 8,963(<b>+10,064</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (20:55 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">20:55 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">21:25 정기 회차(21:26~21:42 학습 · 21:44 리더보드 확인): '
            '체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +250 XP) — '
            '① <b>유닛 32 「오페라 메이트」</b>(<code>/lesson/unit/137/test</code> · 8퍼즐) → <b>유닛 32 잠금 해제</b> '
            '② <b>유닛 33 「캐쓸링 막기」</b>(<code>/lesson/unit/138/test</code> · 8퍼즐) → <b>유닛 33 잠금 해제</b> '
            '③ <b>유닛 34 「체크하는 인터메조」</b>(<code>/lesson/unit/139/test</code> · 8퍼즐) → <b>유닛 34 잠금 해제</b> '
            '④ <b>유닛 35 「훅 메이트」</b>(<code>/lesson/unit/140/test</code> · 8퍼즐) → <b>유닛 35 잠금 해제</b> '
            '⑤ <b>유닛 36 「이름이 붙은 메이트 막기」</b>(<code>/lesson/unit/141/test</code> · 8퍼즐) → <b>유닛 36 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 21:44 리더보드 확인 · <b>토너먼트 2위 19,027 XP</b>(18,777 → <b>+250</b>) · '
            '1위 Margo Bog 29,608(<b>-10,581</b>) · 3위 MTD 8,963(<b>+10,064</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966 · '
            '6위 けっけ 2,080 · 7위 Kei 1,939 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('20:55 회차 줄 앵커')

# 8) 상세 노트 추가 (20:55 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 21:25 정기 회차</b>(21:26~21:42 학습 · 21:44 리더보드 확인) — 토요일 밤 9시 25분 정기 회차예요. '
          '체스 섹션 6의 무료 점프 테스트 <b>5회를 통과</b>해 18,777 → <b>19,027 XP</b>(<b>+250</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 32 「오페라 메이트」 점프 테스트</b>(<code>/lesson/unit/137/test</code> · 8퍼즐) → <b>유닛 32 잠금 해제</b> — '
          '1. a4c5 d6c5 f3e5 · 2. e3h6 g7h6 f3f6 · 3. d2e4 f5e4 d1g4 · 4. e1e7 d6e7 d4d5 · 5. e1e5 e7e5 b6d8 · '
          '6. f3d4 c5d4 d1c2 · 7. d2c3 c8c3 f3a8 · 8. c7b7 b8b7 a4e8. '
          '② <b>유닛 33 「캐쓸링 막기」 점프 테스트</b>(<code>/lesson/unit/138/test</code> · 8퍼즐) → <b>유닛 33 잠금 해제</b> — '
          '1. d1d8 · 2. f6f8 · 3. d1d8 · 4. d5c7 c8c7 d1d8 · 5. f2f8 e8f8 f1f8 · 6. d6d8 h8d8 d1d8 · '
          '7. e2a6 c8b8 d1d8 e6c8 d8c8 · 8. f2f8 g7g8 f8g8 h8g8 f1f8. '
          '③ <b>유닛 34 「체크하는 인터메조」 점프 테스트</b>(<code>/lesson/unit/139/test</code> · 8퍼즐) → <b>유닛 34 잠금 해제</b> — '
          '1. d1d5 · 2. c1a3 · 3. g5e6 · 4. c1a3 · 5. h4g6 · 6. d4e6 · 7. g3d6 · 8. f1c4. '
          '④ <b>유닛 35 「훅 메이트」 점프 테스트</b>(<code>/lesson/unit/140/test</code> · 8퍼즐) → <b>유닛 35 잠금 해제</b> — '
          '1. f3f7 e8d7 d3c4 · 2. f3c6 e8f7 b6c7 · 3. f7g8 h8g8 g2h3 · 4. c3e5 f8f6 h2h3 · 5. g3g6 g8h8 d1d5 · '
          '6. c5e6 f7e6 g2a8 · 7. f3f7 e8d8 g7h8 · 8. c4d5 f7g7 c6a7. '
          '⑤ <b>유닛 36 「이름이 붙은 메이트 막기」 점프 테스트</b>(<code>/lesson/unit/141/test</code> · 8퍼즐) → <b>유닛 36 잠금 해제</b> — '
          '1. f7d6 e8e7 f1f7 · 2. e5e6 f7e6 e1e6 · 3. e2e8 h8g7 e8g8 · 4. f8f7 g7h6 f7h7 · '
          '5. h2h6 g7h6 h1h6 h8g7 h6h7 · 6. h3h6 g7h6 f3h3 h6g7 h3h7 · 7. a4g4 g7f8 g4g8 f8e7 g8e8 · '
          '8. b7b8 c8d7 b1b7 d7d6 d4b5 d6c6 b7c7. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 21:44 리더보드 확인 결과 <b>2위 19,027 XP</b>(18,777 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,608(<b>-10,581</b>) · 3위 <b>MTD</b> 8,963(<b>+10,064</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,966 · '
          '6위 けっけ 2,080 · 7위 <b>Kei</b> 1,939 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 347 · '
          '13위 naorion 282 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>21시간</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 37 「퀸과 룩의 포크」</b> 점프 링크(<code>/lesson/unit/142/test</code>, 섹션 7 건너뛰기 링크도 남음) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_2125.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 20:55 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 20:55 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 18,777 XP 🦉</div>', '<div class="head-note">2위 · 19,027 XP 🦉</div>')
rep('현재 <b>2위 18,777 XP</b>(1위 Margo Bog 29,608와 <b>-10,831</b>, 3위 MTD 8,963와 <b>+9,814</b>)',
    '현재 <b>2위 19,027 XP</b>(1위 Margo Bog 29,608와 <b>-10,581</b>, 3위 MTD 8,963와 <b>+10,064</b>)')

# 10) 리더보드 표: 내 행 XP·바 비율 (19,027 / 29,608 = 64.3% → 64%)
rep('''            <div class="nm">다율</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">18,777<small>XP</small></div>''',
    '''            <div class="nm">다율</div>
              <div class="bar"><i style="width:64%"></i></div>
            </div>
            <div class="xp">19,027<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 18,777 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 19,027 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 18,777 XP · 1위와 -10,831</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 19,027 XP · 1위와 -10,581</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 18,777 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 19,027 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 18,777 XP · 1위와 10,831 차 🦉'", "'토너먼트 2위 19,027 XP · 1위와 10,581 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 21:18 확인</div>', '<div class="cap">연속 스트릭 · 12-19 21:44 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(21시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 32 「오페라 메이트」</b> 점프 링크(<code>/lesson/unit/137/test</code>, 유닛 27~31 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(21시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 37 「퀸과 룩의 포크」</b> 점프 링크(<code>/lesson/unit/142/test</code>, 유닛 32~36 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 18,777 XP · 825일 · 12-19 21:18 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 19,027 XP · 825일 · 12-19 21:44 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 21:18 확인 토너먼트 2위 18,777 XP</b>(20:55 정기 회차 체스 섹션 6 유닛 27~31 무료 점프 테스트 5회 통과 +250 XP · 유닛 27~31 잠금 해제) · 1위 Margo Bog 29,608(<b>-10,831</b>) · 3위 MTD 8,963(<b>+9,814</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 32 「오페라 메이트」 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-19 21:44 확인 토너먼트 2위 19,027 XP</b>(21:25 정기 회차 체스 섹션 6 유닛 32~36 무료 점프 테스트 5회 통과 +250 XP · 유닛 32~36 잠금 해제) · 1위 Margo Bog 29,608(<b>-10,581</b>) · 3위 MTD 8,963(<b>+10,064</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 37 「퀸과 룩의 포크」 점프 링크</li>')

# 18) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(18,777 XP · 825일)', '듀오링고 <b>2위 추격</b>(19,027 XP · 825일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261219_2118';", "var STATUS_VER = '20261219_2144';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('19,027:', s.count('19,027'), '| 18,777:', s.count('18,777'))
print('-10,581:', s.count('-10,581'), '| +10,064:', s.count('+10,064'), '| -10,831:', s.count('-10,831'))
print('21:44:', s.count('21:44'), '| 21:25 정기 회차:', s.count('21:25 정기 회차'))
print('리더보드_2125:', s.count('리더보드_2125'))
print('유닛 142:', s.count('/lesson/unit/142/test'), '| 유닛 32~36:', s.count('유닛 32~36'))
print('64%:', s.count('width:64%'))
