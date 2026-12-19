#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 19:55 정기 회차(체스 섹션 6 유닛 17~21 무료 점프 테스트 5회 통과, 20:20 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 18,017 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 18,277 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 19:47 확인 <b>토너먼트 2위</b> · 18,017 XP<br>1위 Margo Bog 29,608(<b>-11,591</b>) · 3위 MTD 8,963(<b>+9,054</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 20:20 확인 <b>토너먼트 2위</b> · 18,277 XP<br>1위 Margo Bog 29,608(<b>-11,331</b>) · 3위 MTD 8,963(<b>+9,314</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 20:20 확인 <b>토너먼트 2위 · 18,277 XP</b>'
            '(19:47 18,017 → <b>+260</b> = 이번 회차 체스 무료 점프 테스트 5회 통과) · '
            '1위와 <b>-11,331</b> · 3위와 <b>+9,314</b>예요. 1위 Margo Bog 29,608 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 22시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '19:55 정기 회차로 체스 섹션 6 점프 테스트 5회 — <b>유닛 17 「프로모션 전술」</b>(<code>/lesson/unit/122/test</code> · 8퍼즐) · '
            '<b>유닛 18 「고급 희생」</b>(<code>/lesson/unit/123/test</code> · 8퍼즐) · '
            '<b>유닛 19 「상대 킹을 끌어내세요」</b>(<code>/lesson/unit/124/test</code> · 8퍼즐) · '
            '<b>유닛 20 「선제적인 킹 안전」</b>(<code>/lesson/unit/125/test</code> · 8퍼즐) · '
            '<b>유닛 21 「나이트와 폰의 종반전」</b>(<code>/lesson/unit/126/test</code> · 8퍼즐) — 를 통과해 <b>유닛 17~21이 열렸어요</b>(+260 XP). '
            '다음은 <b>체스 섹션 6 유닛 22 「적의 위협을 파악하세요」</b> 점프 링크(<code>/lesson/unit/127/test</code>, 섹션 7 건너뛰기 링크도 남음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 18,017 XP</span>', '<span>토너먼트 2위 · 18,277 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 19:47 · 토너먼트 2위 18,017 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 20:20 · 토너먼트 2위 18,277 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>19:47 확인 · 18,017 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>20:20 확인 · 18,277 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>18,017 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>18,277 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-11,591</b>) · 3위 MTD 8,963(<b>+9,054</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-11,331</b>) · 3위 MTD 8,963(<b>+9,314</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (19:22 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">19:22 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">19:55 정기 회차(19:56~20:15 학습 · 20:20 리더보드 확인): '
            '체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +260 XP) — '
            '① <b>유닛 17 「프로모션 전술」</b>(<code>/lesson/unit/122/test</code> · 8퍼즐) → <b>유닛 17 잠금 해제</b> '
            '② <b>유닛 18 「고급 희생」</b>(<code>/lesson/unit/123/test</code> · 8퍼즐) → <b>유닛 18 잠금 해제</b>(퍼즐 7 승격 창에서 퀸 대신 룩을 눌러 1회 오답·하트 1 감소 → 재시도 성공 후 회복) '
            '③ <b>유닛 19 「상대 킹을 끌어내세요」</b>(<code>/lesson/unit/124/test</code> · 8퍼즐) → <b>유닛 19 잠금 해제</b> '
            '④ <b>유닛 20 「선제적인 킹 안전」</b>(<code>/lesson/unit/125/test</code> · 8퍼즐) → <b>유닛 20 잠금 해제</b> '
            '⑤ <b>유닛 21 「나이트와 폰의 종반전」</b>(<code>/lesson/unit/126/test</code> · 8퍼즐) → <b>유닛 21 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 20:20 리더보드 확인 · <b>토너먼트 2위 18,277 XP</b>(19:47 18,017 → <b>+260</b>) · '
            '1위 Margo Bog 29,608(<b>-11,331</b>) · 3위 MTD 8,963(<b>+9,314</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966 · '
            '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 Kei 1,791 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('19:22 회차 줄 앵커')

# 8) 상세 노트 추가 (19:22 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 19:55 정기 회차</b>(19:56~20:15 학습 · 20:20 리더보드 확인) — 토요일 저녁 7시 55분 정기 회차예요. '
          '체스 섹션 6의 무료 점프 테스트 <b>5회를 통과</b>해 18,017 → <b>18,277 XP</b>(<b>+260</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 17 「프로모션 전술」 점프 테스트</b>(<code>/lesson/unit/122/test</code> · 8퍼즐) → <b>유닛 17 잠금 해제</b> — '
          '1. Qxf7+ Kd7 2. cxd4 · 2. Rxg7+ Kh8 2. Qe3 · 3. Nxe5+ Ke8 2. Rxd7 · 4. Qh5+ Kd8 2. Bxh8 · 5. Rxd8+ Rxd8 2. Rxe5 · '
          '6·7. Rxd8+ Rxd8 2. Rxc4 · 8. Rxe8+ Rxe8 2. Rxa5. '
          '② <b>유닛 18 「고급 희생」 점프 테스트</b>(<code>/lesson/unit/123/test</code> · 8퍼즐) → <b>유닛 18 잠금 해제</b> — '
          '1. Ng8 Rxg8 2. hxg8=Q · 2. e5 · 3. Qb8+ Qxb8 2. axb8=Q · 4. Bf6 Bxf6 2. Kxf6 · 5. Ra6 Rxa6 2. b8=Q · 6. Nf4 · 7. Rg4 Rxg4 2. h8=Q · 8. Bb3 Rd1 2. b8=Q+. '
          '(퍼즐 7 승격 창에서 퀸 아이콘 대신 오른쪽 룩 아이콘을 눌러 1회 오답·하트 1 감소 → 계속하기로 재시도해 성공, 이후 하트 5/5 회복) '
          '③ <b>유닛 19 「상대 킹을 끌어내세요」 점프 테스트</b>(<code>/lesson/unit/124/test</code> · 8퍼즐) → <b>유닛 19 잠금 해제</b> — '
          '1. Bxf7+ Kxf7 2. Qxd8 · 2. Ba5+ Kxa5 2. Qxc7 · 3. Rh8+ Kxh8 2. Qxg6 · 4. Rxh7+ Kxh7 2. Nxf6+ Kg7 3. Nxd7 · 5. Rg8+ Kxg8 · '
          '6. Qxg4+ Kxg4 · 7. Rc3+ Ka4 2. Ra3+ Kb5 3. Ra5+ Kc4 4. Rc5+. · 8. Qa7+ Kxa7 2. axb6+ Kb8 3. Ra8#. '
          '④ <b>유닛 20 「선제적인 킹 안전」 점프 테스트</b>(<code>/lesson/unit/125/test</code> · 8퍼즐) → <b>유닛 20 잠금 해제</b> — '
          '1. Bxc6 · 2. Nxf6+ · 3. Bxh6 · 4. Nxf6+ · 5. Rxh7+ Kxh7 2. Qh3+ Qh5 3. Qxh5# · 6. Rxg7+ Kxg7 2. Rg1+ Kh8 3. Bf6# · '
          '7. Qxh7+ Kxh7 2. Rh4# · 8. Qa7+ Kxa7 2. axb6+ Kb8 3. Ra8#. '
          '⑤ <b>유닛 21 「나이트와 폰의 종반전」 점프 테스트</b>(<code>/lesson/unit/126/test</code> · 8퍼즐) → <b>유닛 21 잠금 해제</b> — '
          '디스커버드 체크 개념 복습: 1. Be3 · 2. Be3 · 3. Nd2 · 4. Qf4 · 5. Kxc5(희생 수락) · 6. Ke1 · 7. Ka2 · 8. Kd1. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 20:20 리더보드 확인 결과 <b>2위 18,277 XP</b>(19:47 18,017 → <b>+260</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,608(<b>-11,331</b>) · 3위 <b>MTD</b> 8,963(<b>+9,314</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,966 · '
          '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 347 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>22시간</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 22 「적의 위협을 파악하세요」</b> 점프 링크(<code>/lesson/unit/127/test</code>, 섹션 7 건너뛰기 링크도 남음) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1955.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 19:22 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 19:22 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 18,017 XP 🦉</div>', '<div class="head-note">2위 · 18,277 XP 🦉</div>')
rep('현재 <b>2위 18,017 XP</b>(1위 Margo Bog 29,608와 <b>-11,591</b>, 3위 MTD 8,963와 <b>+9,054</b>)',
    '현재 <b>2위 18,277 XP</b>(1위 Margo Bog 29,608와 <b>-11,331</b>, 3위 MTD 8,963와 <b>+9,314</b>)')

# 10) 리더보드 표: 내 행 XP·바 비율
rep('''            <div class="nm">다율</div>
              <div class="bar"><i style="width:61%"></i></div>
            </div>
            <div class="xp">18,017<small>XP</small></div>''',
    '''            <div class="nm">다율</div>
              <div class="bar"><i style="width:62%"></i></div>
            </div>
            <div class="xp">18,277<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 18,017 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 18,277 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 18,017 XP · 1위와 -11,591</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 18,277 XP · 1위와 -11,331</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 18,017 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 18,277 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 18,017 XP · 1위와 11,591 차 🦉'", "'토너먼트 2위 18,277 XP · 1위와 11,331 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 19:47 확인</div>', '<div class="cap">연속 스트릭 · 12-19 20:20 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(23시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 17 「프로모션 전술」</b> 점프 링크(<code>/lesson/unit/122/test</code>, 유닛 12~16 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(22시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 22 「적의 위협을 파악하세요」</b> 점프 링크(<code>/lesson/unit/127/test</code>, 유닛 17~21 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 18,017 XP · 825일 · 12-19 19:47 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 18,277 XP · 825일 · 12-19 20:20 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 19:47 확인 토너먼트 2위 18,017 XP</b>(19:22 정기 회차 체스 섹션 6 유닛 12~16 무료 점프 테스트 5회 통과 +250 XP · 유닛 12~16 잠금 해제) · 1위 Margo Bog 29,608(<b>-11,591</b>) · 3위 MTD 8,963(<b>+9,054</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 17 「프로모션 전술」 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-19 20:20 확인 토너먼트 2위 18,277 XP</b>(19:55 정기 회차 체스 섹션 6 유닛 17~21 무료 점프 테스트 5회 통과 +260 XP · 유닛 17~21 잠금 해제) · 1위 Margo Bog 29,608(<b>-11,331</b>) · 3위 MTD 8,963(<b>+9,314</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 22 「적의 위협을 파악하세요」 점프 링크</li>')

# 18) 저녁 브리핑 요약 속 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(18,017 XP · 825일)', '듀오링고 <b>2위 추격</b>(18,277 XP · 825일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261219_1947';", "var STATUS_VER = '20261219_2020';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('18,277:', s.count('18,277'), '| 18,017:', s.count('18,017'))
print('-11,331:', s.count('-11,331'), '| +9,314:', s.count('+9,314'), '| -11,591:', s.count('-11,591'))
print('20:20:', s.count('20:20'), '| 19:55 정기 회차:', s.count('19:55 정기 회차'))
print('리더보드_1955:', s.count('리더보드_1955'))
