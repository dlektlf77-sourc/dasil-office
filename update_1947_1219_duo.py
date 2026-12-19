#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 19:22 정기 회차(체스 섹션 6 유닛 12~16 무료 점프 테스트 5회 통과, 19:47 리더보드 확인)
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


# 0) 18:50 회차에 잘못 적힌 유닛 이름 바로잡기 (유닛 8~11: 실제 = 8 포크에서 탈출하기 / 9 폰 구조 / 10 폰 고정과 폰 돌파 / 11 나이트와 비숍 교환하기)
s = s.replace('유닛 8 「폰 구조」', '유닛 8 「포크에서 탈출하기」')
s = s.replace('유닛 9 「폰 고정과 폰 돌파」', '유닛 9 「폰 구조」')
s = s.replace('유닛 10 「나이트와 비숍 교환하기」', '유닛 10 「폰 고정과 폰 돌파」')
s = s.replace('유닛 11 「포획을 계산」', '유닛 11 「나이트와 비숍 교환하기」')

# 1) 히어로 칩
rep('<span class="chip p"><i></i>토너먼트 2위 · 17,767 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 18,017 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 19:15 확인 <b>토너먼트 2위</b> · 17,767 XP<br>1위 Margo Bog 28,433(<b>-10,666</b>) · 3위 MTD 8,963(<b>+8,804</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 19:47 확인 <b>토너먼트 2위</b> · 18,017 XP<br>1위 Margo Bog 29,608(<b>-11,591</b>) · 3위 MTD 8,963(<b>+9,054</b>) · 하트 5/5 · 보석 777 · 825일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 19:47 확인 <b>토너먼트 2위 · 18,017 XP</b>'
            '(19:15 17,767 → <b>+250</b> = 이번 회차 체스 무료 점프 테스트 5회 × +50) · '
            '1위와 <b>-11,591</b> · 3위와 <b>+9,054</b>예요. 1위 Margo Bog 29,608 · 3위 MTD 8,963 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 23시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '19:22 정기 회차로 체스 섹션 6 점프 테스트 5회 — <b>유닛 12 「포획을 계산」</b>(<code>/lesson/unit/117/test</code> · 8퍼즐) · '
            '<b>유닛 13 「나이트 체크메이트」</b>(<code>/lesson/unit/118/test</code> · 8퍼즐) · '
            '<b>유닛 14 「겉보기에 방어된 기물」</b>(<code>/lesson/unit/119/test</code> · 8퍼즐) · '
            '<b>유닛 15 「전초기지 만들기」</b>(<code>/lesson/unit/120/test</code> · 8퍼즐) · '
            '<b>유닛 16 「중간수」</b>(<code>/lesson/unit/121/test</code> · 8퍼즐) — 를 통과해 <b>유닛 12~16이 열렸어요</b>(+250 XP). '
            '다음은 <b>체스 섹션 6 유닛 17</b> 점프 링크(<code>/lesson/unit/122/test</code>, 섹션 7 건너뛰기 링크도 남음), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 17,767 XP</span>', '<span>토너먼트 2위 · 18,017 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 19:15 · 토너먼트 2위 17,767 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 19:47 · 토너먼트 2위 18,017 XP · 825일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>19:15 확인 · 17,767 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>19:47 확인 · 18,017 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>17,767 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>18,017 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 28,433(<b>-10,666</b>) · 3위 MTD 8,963(<b>+8,804</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,734</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-11,591</b>) · 3위 MTD 8,963(<b>+9,054</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (18:50 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">18:50 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">19:22 정기 회차(19:24~19:45 학습 · 19:47 리더보드 확인): '
            '체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
            '① <b>유닛 12 「포획을 계산」</b>(<code>/lesson/unit/117/test</code> · 8퍼즐) → <b>유닛 12 잠금 해제</b> '
            '② <b>유닛 13 「나이트 체크메이트」</b>(<code>/lesson/unit/118/test</code> · 8퍼즐) → <b>유닛 13 잠금 해제</b> '
            '③ <b>유닛 14 「겉보기에 방어된 기물」</b>(<code>/lesson/unit/119/test</code> · 8퍼즐) → <b>유닛 14 잠금 해제</b>(퍼즐 3에서 1회 오답·하트 1 감소 → 재시도 성공) '
            '④ <b>유닛 15 「전초기지 만들기」</b>(<code>/lesson/unit/120/test</code> · 8퍼즐) → <b>유닛 15 잠금 해제</b> '
            '⑤ <b>유닛 16 「중간수」</b>(<code>/lesson/unit/121/test</code> · 8퍼즐) → <b>유닛 16 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 19:47 리더보드 확인 · <b>토너먼트 2위 18,017 XP</b>(19:15 17,767 → <b>+250</b>) · '
            '1위 Margo Bog 29,608(<b>-11,591</b>) · 3위 MTD 8,963(<b>+9,054</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966 · '
            '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 Kei 1,791 · 9위 Yıldız 1,683 · 10위 Jenny He 851 · '
            '보석 <b>777</b>(0 소모) · <b>825일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('18:50 회차 줄 앵커')

# 8) 상세 노트 추가 (18:50 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 19:22 정기 회차</b>(19:24~19:45 학습 · 19:47 리더보드 확인) — 토요일 저녁 7시 22분 정기 회차예요. '
          '체스 섹션 6의 무료 점프 테스트 <b>5회를 통과</b>해 17,767 → <b>18,017 XP</b>(<b>+250</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 12 「포획을 계산」 점프 테스트</b>(<code>/lesson/unit/117/test</code> · 8퍼즐) → <b>유닛 12 잠금 해제</b>(+50 XP) — '
          'a4b6 · a4c5 · c3e4 · e5e7 · d1d7 · e1e7 · g2e4 · e3d4. '
          '② <b>유닛 13 「나이트 체크메이트」 점프 테스트</b>(<code>/lesson/unit/118/test</code> · 8퍼즐) → <b>유닛 13 잠금 해제</b>(+50 XP) — '
          'd1d6 · c7e8 · g3g7 · a1a3 · g5f6→f6d8 · g5f6→f6d8 · c2d4→d4e6 · f6g7→g7h8q. '
          '③ <b>유닛 14 「겉보기에 방어된 기물」 점프 테스트</b>(<code>/lesson/unit/119/test</code> · 8퍼즐) → <b>유닛 14 잠금 해제</b>(+50 XP) — '
          'g6e7→h5g6→d6f7 · e4f6→e2e8 · b5d6→b3b4→b4b7 · a5e5→e5d6→f7d8→d6a3 · c1a3→a3c5 · e5g7→e4d5→d5e6 · d5e7→e7g6 · e2h5→h5g6→a5b7. '
          '(퍼즐 3에서 b7 대신 경계선을 눌러 1회 오답·하트 1 감소 → 재시도 성공, 유닛 완료 후 하트 회복) '
          '④ <b>유닛 15 「전초기지 만들기」 점프 테스트</b>(<code>/lesson/unit/120/test</code> · 8퍼즐) → <b>유닛 15 잠금 해제</b>(+50 XP) — '
          'g2e4→d1d8 · e2g4→h1h8 · g4g6→g6g7 · g4b4→a1a8 · e2d4→d3b5→d1d4 · c3d5→d3h7→d1d5 · f3d4→d3b5→b5d7 · f4d6→d5f6→d1d6. '
          '⑤ <b>유닛 16 「중간수」 점프 테스트</b>(<code>/lesson/unit/121/test</code> · 8퍼즐) → <b>유닛 16 잠금 해제</b>(+50 XP) — '
          'b4b5→c3d5 · b4b5→c3d5 · g4g5→f3e5 · b4b5→c3d5 · g5f6→c3d5 · h4f6→c3d5 · b5c6→f3e5 · e3b6→c3d5. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 19:47 리더보드 확인 결과 <b>2위 18,017 XP</b>(19:15 17,767 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,608(<b>-11,591</b>) · 3위 <b>MTD</b> 8,963(<b>+9,054</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,966 · '
          '6위 けっけ 2,080 · 7위 조성호 1,938 · 8위 <b>Kei</b> 1,791 · 9위 <b>Yıldız</b> 1,683 · 10위 Jenny He 851 · 11위 sumaiya mahdia 795 · 12위 Sneha Dey 347 · '
          '13위 naorion 268 · 14위 Janice 226 · 15위 cuevas 222 (마감 12-20 19:00 · <b>23시간</b> 남음 · 상위 10위 준결승). '
          '<b>825일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 3종 완료(50/50 · 3/3 · 4/4). '
          '다음 시작점은 <b>체스 섹션 6 유닛 17 「프로모션 전술」</b> 점프 링크(<code>/lesson/unit/122/test</code>, 섹션 7 건너뛰기 링크도 남음) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_1922.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 18:50 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 18:50 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 17,767 XP 🦉</div>', '<div class="head-note">2위 · 18,017 XP 🦉</div>')
rep('현재 <b>2위 17,767 XP</b>(1위 Margo Bog 28,433와 <b>-10,666</b>, 3위 MTD 8,963와 <b>+8,804</b>)',
    '현재 <b>2위 18,017 XP</b>(1위 Margo Bog 29,608와 <b>-11,591</b>, 3위 MTD 8,963와 <b>+9,054</b>)')

# 10) 리더보드 표: 1위 + 내 행 + 3·4·5위 + 기타 행 바 비율
rep('''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">28,433<small>XP</small></div>''',
    '''              <div class="nm">Margo Bog минхоша and Lixx</div>
              <div class="bar"><i style="width:100%"></i></div>
            </div>
            <div class="xp">29,608<small>XP</small></div>''')
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:63%"></i></div>
            </div>
            <div class="xp">17,767<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:61%"></i></div>
            </div>
            <div class="xp">18,017<small>XP</small></div>''')
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:32%"></i></div>
            </div>
            <div class="xp">8,963<small>XP</small></div>''',
    '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:30%"></i></div>
            </div>
            <div class="xp">8,963<small>XP</small></div>''')
rep('''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:25%"></i></div>
            </div>
            <div class="xp">7,096<small>XP</small></div>''',
    '''              <div class="nm">Lena Filyanova</div>
              <div class="bar"><i style="width:24%"></i></div>
            </div>
            <div class="xp">7,096<small>XP</small></div>''')
rep('''              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:18%"></i></div>
            </div>
            <div class="xp">3,734<small>XP</small></div>''',
    '''              <div class="nm">shizuka</div>
              <div class="bar"><i style="width:13%"></i></div>
            </div>
            <div class="xp">3,966<small>XP</small></div>''')
rep('''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:9%"></i></div>''',
    '''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:7%"></i></div>''')
rep('''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:9%"></i></div>''',
    '''              <div class="nm">조성호</div>
              <div class="bar"><i style="width:7%"></i></div>''')
rep('''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:9%"></i></div>''',
    '''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:6%"></i></div>''')
rep('''              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:8%"></i></div>''',
    '''              <div class="nm">Yıldız</div>
              <div class="bar"><i style="width:6%"></i></div>''')
rep('''              <div class="nm">Jenny He · 준결승 마지노선</div>
              <div class="bar"><i style="width:4%"></i></div>''',
    '''              <div class="nm">Jenny He · 준결승 마지노선</div>
              <div class="bar"><i style="width:3%"></i></div>''')
rep('''              <div class="nm">sumaiya mahdia</div>
              <div class="bar"><i style="width:4%"></i></div>''',
    '''              <div class="nm">sumaiya mahdia</div>
              <div class="bar"><i style="width:3%"></i></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 17,767 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 18,017 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 17,767 XP · 1위와 -10,666</span>',
    '<span class="desc">825일 연속 · 토너먼트 2위 18,017 XP · 1위와 -11,591</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 17,767 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 18,017 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 17,767 XP · 1위와 10,666 차 🦉'", "'토너먼트 2위 18,017 XP · 1위와 11,591 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 19:15 확인</div>', '<div class="cap">연속 스트릭 · 12-19 19:47 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(1일 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 12</b> 점프 링크(<code>/lesson/unit/117/test</code>, 유닛 7~11 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(23시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 17 「프로모션 전술」</b> 점프 링크(<code>/lesson/unit/122/test</code>, 유닛 12~16 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 17,767 XP · 825일 · 12-19 19:15 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 18,017 XP · 825일 · 12-19 19:47 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 19:15 확인 토너먼트 2위 17,767 XP</b>(18:50 정기 회차 체스 섹션 6 유닛 7~11 무료 점프 테스트 5회 통과 +250 XP · 유닛 7~11 잠금 해제) · 1위 Margo Bog 28,433(<b>-10,666</b>) · 3위 MTD 8,963(<b>+8,804</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 12 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-19 19:47 확인 토너먼트 2위 18,017 XP</b>(19:22 정기 회차 체스 섹션 6 유닛 12~16 무료 점프 테스트 5회 통과 +250 XP · 유닛 12~16 잠금 해제) · 1위 Margo Bog 29,608(<b>-11,591</b>) · 3위 MTD 8,963(<b>+9,054</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 17 「프로모션 전술」 점프 링크</li>')

# 18) 저녁 브리핑 요약 속 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(17,767 XP · 825일)', '듀오링고 <b>2위 추격</b>(18,017 XP · 825일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261219_1915';", "var STATUS_VER = '20261219_1947';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('18,017:', s.count('18,017'), '| 17,767:', s.count('17,767'))
print('29,608:', s.count('29,608'), '| -11,591:', s.count('-11,591'), '| +9,054:', s.count('+9,054'))
print('8,963:', s.count('8,963'), '| 7,096:', s.count('7,096'), '| 3,966:', s.count('3,966'), '| 3,734:', s.count('3,734'))
print('19:47:', s.count('19:47'), '| 18,017 XP:', s.count('18,017 XP'))
print('19:22 정기 회차:', s.count('19:22 정기 회차'))
print('폰 구조(잘못된 8):', s.count('유닛 8 「폰 구조」'), '| 옛 이름 9:', s.count('유닛 9 「폰 고정과 폰 돌파」'), '| 옛 이름 10:', s.count('유닛 10 「나이트와 비숍 교환하기」'), '| 옛 이름 11:', s.count('유닛 11 「포획을 계산」'))
