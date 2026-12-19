#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 21:48 정기 회차(체스 섹션 6 유닛 37~41 무료 점프 테스트 5회 통과, 22:08 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 19,027 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 19,277 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 21:44 확인 <b>토너먼트 2위</b> · 19,027 XP<br>1위 Margo Bog 29,608(<b>-10,581</b>) · 3위 MTD 8,963(<b>+10,064</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 22:08 확인 <b>토너먼트 2위</b> · 19,277 XP<br>1위 Margo Bog 29,608(<b>-10,331</b>) · 3위 MTD 8,963(<b>+10,314</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 22:08 확인 <b>토너먼트 2위 · 19,277 XP</b>'
            '(19,027 → <b>+250</b> = 이번 회차 체스 무료 점프 테스트 5회 통과) · '
            '1위와 <b>-10,331</b> · 3위와 <b>+10,314</b>예요. 1위 Margo Bog 29,608 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 20시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '21:48 정기 회차로 체스 섹션 6 점프 테스트 5회 — <b>유닛 37 「퀸과 룩의 포크」</b>(<code>/lesson/unit/142/test</code> · 8퍼즐) · '
            '<b>유닛 38 「디스커버드 체크를 피하기」</b>(<code>/lesson/unit/143/test</code> · 8퍼즐) · '
            '<b>유닛 39 「폰과 킹의 포크」</b>(<code>/lesson/unit/144/test</code> · 8퍼즐) · '
            '<b>유닛 40 「포크 방지하기」</b>(<code>/lesson/unit/145/test</code> · 8퍼즐) · '
            '<b>유닛 41 「머티리얼을 노리는 드러난 공격」</b>(<code>/lesson/unit/146/test</code> · 8퍼즐) — 를 통과해 <b>유닛 37~41이 열렸어요</b>(+250 XP). '
            '다음은 <b>체스 섹션 6 유닛 42</b> 점프 링크(<code>/lesson/unit/147/test</code>, 섹션 7 건너뛰기 링크도 남음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 19,027 XP</span>', '<span>토너먼트 2위 · 19,277 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 21:44 · 토너먼트 2위 19,027 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 22:08 · 토너먼트 2위 19,277 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>21:44 확인 · 19,027 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>22:08 확인 · 19,277 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>19,027 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>19,277 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-10,581</b>) · 3위 MTD 8,963(<b>+10,064</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-10,331</b>) · 3위 MTD 8,963(<b>+10,314</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (21:25 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">21:25 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">21:48 정기 회차(21:49~22:06 학습 · 22:08 리더보드 확인): '
            '체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +250 XP) — '
            '① <b>유닛 37 「퀸과 룩의 포크」</b>(<code>/lesson/unit/142/test</code> · 8퍼즐) → <b>유닛 37 잠금 해제</b> '
            '② <b>유닛 38 「디스커버드 체크를 피하기」</b>(<code>/lesson/unit/143/test</code> · 8퍼즐) → <b>유닛 38 잠금 해제</b> '
            '③ <b>유닛 39 「폰과 킹의 포크」</b>(<code>/lesson/unit/144/test</code> · 8퍼즐) → <b>유닛 39 잠금 해제</b> '
            '④ <b>유닛 40 「포크 방지하기」</b>(<code>/lesson/unit/145/test</code> · 8퍼즐) → <b>유닛 40 잠금 해제</b> '
            '⑤ <b>유닛 41 「머티리얼을 노리는 드러난 공격」</b>(<code>/lesson/unit/146/test</code> · 8퍼즐) → <b>유닛 41 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 22:08 리더보드 확인 · <b>토너먼트 2위 19,277 XP</b>(19,027 → <b>+250</b>) · '
            '1위 Margo Bog 29,608(<b>-10,331</b>) · 3위 MTD 8,963(<b>+10,314</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966 · '
            '6위 けっけ 2,080 · 7위 Kei 1,939 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 855 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('21:25 회차 줄 앵커')

# 8) 상세 노트 추가 (21:25 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 21:48 정기 회차</b>(21:49~22:06 학습 · 22:08 리더보드 확인) — 토요일 밤 9시 48분 정기 회차예요. '
          '체스 섹션 6의 무료 점프 테스트 <b>5회를 통과</b>해 19,027 → <b>19,277 XP</b>(<b>+250</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 37 「퀸과 룩의 포크」 점프 테스트</b>(<code>/lesson/unit/142/test</code> · 8퍼즐) → <b>유닛 37 잠금 해제</b> — '
          '1. g5f3 c5e7 · 2. e1g1 f6g6 · 3. d1c2 c5b6 · 4. c1a3 c8d7 · 5. b1d1 f4g2 · 6. g1f1 h3h5 · 7. e2f3 a8b8 · 8. h1f3 e4f3. '
          '② <b>유닛 38 「디스커버드 체크를 피하기」 점프 테스트</b>(<code>/lesson/unit/143/test</code> · 8퍼즐) → <b>유닛 38 잠금 해제</b> — '
          '1. d1d5 f4f7 d5e5 e4g5 · 2. c4c2 f6f5 c2d1 g5f4 · 3. f4c7 g7f6 c7c3 d5d4 c3d4 d8d4 · 4. g4g7 h8e8 g7h6 b6a6 h6b6 b4d3 · '
          '5. e1e5 e7f7 e5c5 f8d8 · 6. g4g6 h6h7 g6f6 d7d2 · 7. b7b8 f6f8 b8f8 g8f8 g5e6 f8e7 e6c5 e7d6 · 8. b7b3 a3a4 b3c3 a1b1 e6a2 b1b2. '
          '③ <b>유닛 39 「폰과 킹의 포크」 점프 테스트</b>(<code>/lesson/unit/144/test</code> · 8퍼즐) → <b>유닛 39 잠금 해제</b> — '
          '1. c4d6 g8h8 f1b5 a7a6 · 2. e6e2 c8d8 e2b2 g8g3 h3g3 d6g3 · 3. g5e6 h6h7 e6c7 d4e2 · 4. d5d6 b2b3 d6c7 h7h6 · '
          '5. d6d3 f8g8 d3b3 e8c8 · 6. d7d1 e8e7 d1b1 a7a6 · 7. g6e8 g7h6 e8d7 b7b5 · 8. e4c5 e8d8 c5d3 b8a6. '
          '④ <b>유닛 40 「포크 방지하기」 점프 테스트</b>(<code>/lesson/unit/145/test</code> · 8퍼즐) → <b>유닛 40 잠금 해제</b> — '
          '1. c1d2 d8a5 · 2. f3d4 b4a3 · 3. g1h1 e8g8 · 4. g5e3 d7d5 · 5. e3d2 d8d5 · 6. g4e2 a7a6 · 7. e6d6 f7f8 · 8. e1g1 a7a5. '
          '⑤ <b>유닛 41 「머티리얼을 노리는 드러난 공격」 점프 테스트</b>(<code>/lesson/unit/146/test</code> · 8퍼즐) → <b>유닛 41 잠금 해제</b> — '
          '1. f4e5 f6g7 e5d6 c7d6 · 2. f2f4 e5f6 f4g5 f6g5 · 3. d4e5 d6c5 e5f6 f8f6 c3f6 g6f6 · 4. f2f4 g5g6 f4e5 h6e3 b3e3 d4e3 · '
          '5. f4g3 h2g4 g3h2 h7g6 · 6. b6c5 d4e6 c5c4 e6g5 · 7. h2g3 g8g5 h4g5 f2f1 g3g4 f1g1 · 8. h1h2 c8b7 c6b7 g2b7 h2g3 d6d5. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 22:08 리더보드 확인 결과 <b>2위 19,277 XP</b>(19,027 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,608(<b>-10,331</b>) · 3위 <b>MTD</b> 8,963(<b>+10,314</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,966 · '
          '6위 けっけ 2,080 · 7위 <b>Kei</b> 1,939 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · 10위 <b>sumaiya mahdia</b> 855 · 11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 347 · '
          '13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 (마감 12-20 19:00 · <b>20시간</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 42</b> 점프 링크(<code>/lesson/unit/147/test</code>, 섹션 7 건너뛰기 링크도 남음) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_2148.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 21:25 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 21:25 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 19,027 XP 🦉</div>', '<div class="head-note">2위 · 19,277 XP 🦉</div>')
rep('현재 <b>2위 19,027 XP</b>(1위 Margo Bog 29,608와 <b>-10,581</b>, 3위 MTD 8,963와 <b>+10,064</b>)',
    '현재 <b>2위 19,277 XP</b>(1위 Margo Bog 29,608와 <b>-10,331</b>, 3위 MTD 8,963와 <b>+10,314</b>)')

# 10) 리더보드 표: 내 행 XP·바 비율 (19,277 / 29,608 = 65.1% → 65%)
rep('''            <div class="nm">다율</div>
              <div class="bar"><i style="width:64%"></i></div>
            </div>
            <div class="xp">19,027<small>XP</small></div>''',
    '''            <div class="nm">다율</div>
              <div class="bar"><i style="width:65%"></i></div>
            </div>
            <div class="xp">19,277<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 19,027 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 19,277 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 19,027 XP · 1위와 -10,581</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 19,277 XP · 1위와 -10,331</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 19,027 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 19,277 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 19,027 XP · 1위와 10,581 차 🦉'", "'토너먼트 2위 19,277 XP · 1위와 10,331 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 21:44 확인</div>', '<div class="cap">연속 스트릭 · 12-19 22:08 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(21시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 37 「퀸과 룩의 포크」</b> 점프 링크(<code>/lesson/unit/142/test</code>, 유닛 32~36 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(20시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 42</b> 점프 링크(<code>/lesson/unit/147/test</code>, 유닛 37~41 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 19,027 XP · 825일 · 12-19 21:44 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 19,277 XP · 825일 · 12-19 22:08 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 21:44 확인 토너먼트 2위 19,027 XP</b>(21:25 정기 회차 체스 섹션 6 유닛 32~36 무료 점프 테스트 5회 통과 +250 XP · 유닛 32~36 잠금 해제) · 1위 Margo Bog 29,608(<b>-10,581</b>) · 3위 MTD 8,963(<b>+10,064</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 37 「퀸과 룩의 포크」 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-19 22:08 확인 토너먼트 2위 19,277 XP</b>(21:48 정기 회차 체스 섹션 6 유닛 37~41 무료 점프 테스트 5회 통과 +250 XP · 유닛 37~41 잠금 해제) · 1위 Margo Bog 29,608(<b>-10,331</b>) · 3위 MTD 8,963(<b>+10,314</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 42 점프 링크</li>')

# 18) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(19,027 XP · 825일)', '듀오링고 <b>2위 추격</b>(19,277 XP · 825일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261219_2144';", "var STATUS_VER = '20261219_2208';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('19,277:', s.count('19,277'), '| 19,027:', s.count('19,027'))
print('-10,331:', s.count('-10,331'), '| +10,314:', s.count('+10,314'), '| -10,581:', s.count('-10,581'))
print('22:08:', s.count('22:08'), '| 21:48 정기 회차:', s.count('21:48 정기 회차'))
print('리더보드_2148:', s.count('리더보드_2148'))
print('유닛 147:', s.count('/lesson/unit/147/test'), '| 유닛 37~41:', s.count('유닛 37~41'))
print('65%:', s.count('width:65%'))
