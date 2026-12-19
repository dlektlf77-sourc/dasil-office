#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 22:12 정기 회차(체스 섹션 6 유닛 42~46 무료 점프 테스트 5회 통과, 22:38 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 19,277 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 19,527 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 22:08 확인 <b>토너먼트 2위</b> · 19,277 XP<br>1위 Margo Bog 29,608(<b>-10,331</b>) · 3위 MTD 8,963(<b>+10,314</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 22:38 확인 <b>토너먼트 2위</b> · 19,527 XP<br>1위 Margo Bog 29,608(<b>-10,081</b>) · 3위 MTD 8,963(<b>+10,564</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 22:38 확인 <b>토너먼트 2위 · 19,527 XP</b>'
            '(19,277 → <b>+250</b> = 이번 회차 체스 무료 점프 테스트 5회 통과) · '
            '1위와 <b>-10,081</b> · 3위와 <b>+10,564</b>예요. 1위 Margo Bog 29,608 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 20시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '22:12 정기 회차로 체스 섹션 6 점프 테스트 5회 — <b>유닛 42 「머티리얼을 노리는 드러난 공격」</b>(<code>/lesson/unit/147/test</code> · 8퍼즐) · '
            '<b>유닛 43 「유인으로 포크하기 I」</b>(<code>/lesson/unit/148/test</code> · 8퍼즐) · '
            '<b>유닛 44 「머티리얼을 노린 디플렉션 I」</b>(<code>/lesson/unit/149/test</code> · 8퍼즐) · '
            '<b>유닛 45 「핀 위에 쌓기」</b>(<code>/lesson/unit/150/test</code> · 8퍼즐) · '
            '<b>유닛 46 「간섭」</b>(<code>/lesson/unit/151/test</code> · 8퍼즐) — 를 통과해 <b>유닛 42~46이 열렸어요</b>(+250 XP). '
            '다음은 <b>체스 섹션 6 유닛 47 「츠크츠방」</b> 점프 링크(<code>/lesson/unit/152/test</code>, 섹션 7 건너뛰기 링크도 남음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 19,277 XP</span>', '<span>토너먼트 2위 · 19,527 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 22:08 · 토너먼트 2위 19,277 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 22:38 · 토너먼트 2위 19,527 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>22:08 확인 · 19,277 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>22:38 확인 · 19,527 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>19,277 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>19,527 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-10,331</b>) · 3위 MTD 8,963(<b>+10,314</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-10,081</b>) · 3위 MTD 8,963(<b>+10,564</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (21:48 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">21:48 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">22:12 정기 회차(22:14~22:31 학습 · 22:38 리더보드 확인): '
            '체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +250 XP) — '
            '① <b>유닛 42 「머티리얼을 노리는 드러난 공격」</b>(<code>/lesson/unit/147/test</code> · 8퍼즐) → <b>유닛 42 잠금 해제</b> '
            '② <b>유닛 43 「유인으로 포크하기 I」</b>(<code>/lesson/unit/148/test</code> · 8퍼즐) → <b>유닛 43 잠금 해제</b> '
            '③ <b>유닛 44 「머티리얼을 노린 디플렉션 I」</b>(<code>/lesson/unit/149/test</code> · 8퍼즐) → <b>유닛 44 잠금 해제</b> '
            '④ <b>유닛 45 「핀 위에 쌓기」</b>(<code>/lesson/unit/150/test</code> · 8퍼즐) → <b>유닛 45 잠금 해제</b> '
            '⑤ <b>유닛 46 「간섭」</b>(<code>/lesson/unit/151/test</code> · 8퍼즐) → <b>유닛 46 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 22:38 리더보드 확인 · <b>토너먼트 2위 19,527 XP</b>(19,277 → <b>+250</b>) · '
            '1위 Margo Bog 29,608(<b>-10,081</b>) · 3위 MTD 8,963(<b>+10,564</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966 · '
            '6위 けっけ 2,080 · 7위 Kei 1,939 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 855 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4) · '
            '다음은 <b>체스 섹션 6 유닛 47 「츠크츠방」</b>(<code>/lesson/unit/152/test</code>)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('21:48 회차 줄 앵커')

# 8) 상세 노트 추가 (21:48 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 22:12 정기 회차</b>(22:14~22:31 학습 · 22:38 리더보드 확인) — 토요일 밤 10시 12분 정기 회차예요. '
          '체스 섹션 6의 무료 점프 테스트 <b>5회를 통과</b>해 19,277 → <b>19,527 XP</b>(<b>+250</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '유닛 이름은 코스 페이지 헤더(섹션 6, 유닛 N)로 확인했어요. '
          '① <b>유닛 42 「머티리얼을 노리는 드러난 공격」 점프 테스트</b>(<code>/lesson/unit/147/test</code> · 8퍼즐) → <b>유닛 42 잠금 해제</b> — '
          '1. f2f4 · 2. f2h4 · 3. f2f4 · 4. c1b2 · 5. e8f7 · 6. b8b5 · 7. g1f1 · 8. d5c5. '
          '② <b>유닛 43 「유인으로 포크하기 I」 점프 테스트</b>(<code>/lesson/unit/148/test</code> · 8퍼즐) → <b>유닛 43 잠금 해제</b> — '
          '1. e4d6 b7f3 e1e8 d8e8 d6e8 a8e8 · 2. e3d4 b6d4 e2e7 e8e7 d3d4 d7f5 · 3. b5a5 a8a5 a4c6 · 4. e5f6 d8d1 g3c7 · '
          '5. c6d4 c3d4 a4e8 g8h7 · 6. f4d6 d7d6 f3f5 e8g8 · 7. f3e5 e7e6 d1h5 · 8. g6f8 h7g7 d3h7 e6e5. '
          '③ <b>유닛 44 「머티리얼을 노린 디플렉션 I」 점프 테스트</b>(<code>/lesson/unit/149/test</code> · 8퍼즐) → <b>유닛 44 잠금 해제</b> — '
          '1. e1e7 d7e7 h4g6 e7f7 g6h8 f7g7 · 2. f1f8 g8f8 g5e6 f8g8 e6c5 c6e5 · 3. d3d8 e8d8 g5f7 d8e8 f7e5 h8a8 · '
          '4. c2c8 d8c8 d5e7 g8h8 e7c8 f8c8 · 5. g2h3 h8h3 f3g4 c8c7 g4h3 f6g5 · 6. c1c6 b3d5 d5c6 · '
          '7. d1d6 g7e5 e5f4 · 8. f6f8 g5e7 e7f8. '
          '④ <b>유닛 45 「핀 위에 쌓기」 점프 테스트</b>(<code>/lesson/unit/150/test</code> · 8퍼즐) → <b>유닛 45 잠금 해제</b> — '
          '1. e4f6 e5f6 g3c7 d7d5 · 2. d5f6 d6f6 d3d8 f5e4 · 3. f4g6 e4f3 · 4. d2h6 f1f6 · 5. g4e6 g1g8 · '
          '6. c4f7 d1d8 · 7. h4f6 d4d8 · 8. e4h7 f1f8. '
          '⑤ <b>유닛 46 「간섭」 점프 테스트</b>(<code>/lesson/unit/151/test</code> · 8퍼즐) → <b>유닛 46 잠금 해제</b> — '
          '1. g5h6 h7g7 · 2. a8a4 a4d4 · 3. g3g6 d7f5 g6f6 f5f6 · 4. g7e7 b1b4 · 5. d1e2 d6d5 f2f3 e8g8 f3e4 f7f6 · '
          '6. d1f1 d4e5 e5f4 · 7. f1e1 f2f3 f3e4 · 8. f1g1 h3h4 h4g5. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 22:38 리더보드 확인 결과 <b>2위 19,527 XP</b>(19,277 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,608(<b>-10,081</b>) · 3위 <b>MTD</b> 8,963(<b>+10,564</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,966 · '
          '6위 けっけ 2,080 · 7위 <b>Kei</b> 1,939 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · 10위 <b>sumaiya mahdia</b> 855 · 11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 347 · '
          '13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 (마감 12-20 19:00 · <b>20시간</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 47 「츠크츠방」</b> 점프 링크(<code>/lesson/unit/152/test</code>, 섹션 7 건너뛰기 링크도 남음) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_2212.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 21:48 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 21:48 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 19,277 XP 🦉</div>', '<div class="head-note">2위 · 19,527 XP 🦉</div>')
rep('현재 <b>2위 19,277 XP</b>(1위 Margo Bog 29,608와 <b>-10,331</b>, 3위 MTD 8,963와 <b>+10,314</b>)',
    '현재 <b>2위 19,527 XP</b>(1위 Margo Bog 29,608와 <b>-10,081</b>, 3위 MTD 8,963와 <b>+10,564</b>)')

# 10) 리더보드 표: 내 행 XP·바 비율 (19,527 / 29,608 = 65.95% → 66%)
rep('''            <div class="nm">다율</div>
              <div class="bar"><i style="width:65%"></i></div>
            </div>
            <div class="xp">19,277<small>XP</small></div>''',
    '''            <div class="nm">다율</div>
              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">19,527<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 19,277 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 19,527 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 19,277 XP · 1위와 -10,331</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 19,527 XP · 1위와 -10,081</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 19,277 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 19,527 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 19,277 XP · 1위와 10,331 차 🦉'", "'토너먼트 2위 19,527 XP · 1위와 10,081 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 22:08 확인</div>', '<div class="cap">연속 스트릭 · 12-19 22:38 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(20시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 42</b> 점프 링크(<code>/lesson/unit/147/test</code>, 유닛 37~41 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(20시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 47 「츠크츠방」</b> 점프 링크(<code>/lesson/unit/152/test</code>, 유닛 42~46 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 19,277 XP · 825일 · 12-19 22:08 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 19,527 XP · 825일 · 12-19 22:38 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 22:08 확인 토너먼트 2위 19,277 XP</b>(21:48 정기 회차 체스 섹션 6 유닛 37~41 무료 점프 테스트 5회 통과 +250 XP · 유닛 37~41 잠금 해제) · 1위 Margo Bog 29,608(<b>-10,331</b>) · 3위 MTD 8,963(<b>+10,314</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 42 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-19 22:38 확인 토너먼트 2위 19,527 XP</b>(22:12 정기 회차 체스 섹션 6 유닛 42~46 무료 점프 테스트 5회 통과 +250 XP · 유닛 42~46 잠금 해제) · 1위 Margo Bog 29,608(<b>-10,081</b>) · 3위 MTD 8,963(<b>+10,564</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 47 「츠크츠방」 점프 링크</li>')

# 18) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(19,277 XP · 825일)', '듀오링고 <b>2위 추격</b>(19,527 XP · 825일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261219_2208';", "var STATUS_VER = '20261219_2238';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('19,527:', s.count('19,527'), '| 19,277:', s.count('19,277'))
print('-10,081:', s.count('-10,081'), '| +10,564:', s.count('+10,564'), '| -10,331:', s.count('-10,331'))
print('22:38:', s.count('22:38'), '| 22:12 정기 회차:', s.count('22:12 정기 회차'))
print('리더보드_2212:', s.count('리더보드_2212'))
print('/lesson/unit/152/test:', s.count('/lesson/unit/152/test'), '| 유닛 42~46:', s.count('유닛 42~46'))
print('width:66%:', s.count('width:66%'))
