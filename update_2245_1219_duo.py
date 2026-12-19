#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-19 22:45 정기 회차(체스 유닛 47·48 → 섹션 7 건너뛰기 → 유닛 2 점프 테스트 4회 통과, 유닛 3 점프 테스트 5/8 중단, 00:17 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 19,527 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 19,737 XP</span>')
rep('<span class="chip"><i></i>🔥 825일 연속 스트릭</span>',
    '<span class="chip"><i></i>🔥 826일 연속 스트릭</span>')

# 2) 대표 카드
rep('<div class="m">12-19 22:38 확인 <b>토너먼트 2위</b> · 19,527 XP<br>1위 Margo Bog 29,608(<b>-10,081</b>) · 3위 MTD 8,963(<b>+10,564</b>) · 하트 5/5 · 보석 777 · 825일</div>',
    '<div class="m">12-19 22:45 확인 <b>토너먼트 2위</b> · 19,737 XP<br>1위 Margo Bog 29,798(<b>-10,061</b>) · 3위 MTD 9,183(<b>+10,554</b>) · 하트 5/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 00:17 확인 <b>토너먼트 2위 · 19,737 XP</b>'
            '(19,527 → <b>+210</b> = 22:45 정기 회차 체스 무료 점프 테스트 4회 통과 +50×4 · 나머지 +10) · '
            '1위와 <b>-10,061</b> · 3위와 <b>+10,554</b>예요. 1위 Margo Bog 29,798 · 3위 MTD 9,183 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 18시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '22:45 정기 회차는 22:51 크레딧 소진으로 멈췄다가 23:30 리셋 티켓 충전 뒤 이어서 진행 — '
            '<b>유닛 47 「츠크츠방」</b>(<code>/lesson/unit/152/test</code>) · '
            '<b>유닛 48 「롤리 메이트」</b>(<code>/lesson/unit/153/test</code>) · '
            '<b>섹션 7 건너뛰기 테스트</b>(<code>/lesson/section/7/test</code>) · '
            '<b>섹션 7 유닛 2 「메이트를 위한 희생 I」</b>(<code>/lesson/unit/155/test</code>) 점프 테스트 4회를 통과해 '
            '<b>유닛 47·48 잠금 해제 → 섹션 7 전체 잠금 해제 → 유닛 2 잠금 해제</b>예요. '
            '이어 <b>섹션 7 유닛 3 점프 테스트</b>(<code>/lesson/unit/156/test</code>)는 8퍼즐 중 5퍼즐까지 풀다가 6번째 퍼즐에서 2회 오답 → 중단(반영 없음). '
            '다음은 <b>체스 섹션 7 유닛 3</b> 점프 링크(<code>/lesson/unit/156/test</code>, 유닛 4 링크도 열림), 영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 19,527 XP</span>', '<span>토너먼트 2위 · 19,737 XP</span>')
rep('<span>825일 연속 · 보석 777</span>', '<span>826일 연속 · 보석 777</span>')

# 5) 점검 요약 머리
rep('<small>12.19 22:38 · 토너먼트 2위 19,527 XP · 825일 · 하트 5/5</small>',
    '<small>12.19 22:45 · 토너먼트 2위 19,737 XP · 826일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>22:38 확인 · 19,527 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>00:17 확인 · 19,737 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>19,527 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>19,737 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,608(<b>-10,081</b>) · 3위 MTD 8,963(<b>+10,564</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,798(<b>-10,061</b>) · 3위 MTD 9,183(<b>+10,554</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (22:12 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">22:12 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">22:45 정기 회차(22:45~22:51 · 23:30~00:17 학습 · 00:17 리더보드 확인): '
            '체스 무료 점프 테스트 <b>4회 통과</b>(보석 0 · +50 × 4 = +200 XP, 리더보드 반영 +210 XP) — '
            '① <b>유닛 47 「츠크츠방」</b>(<code>/lesson/unit/152/test</code> · 8퍼즐) → <b>유닛 47 잠금 해제</b> '
            '② <b>유닛 48 「롤리 메이트」</b>(<code>/lesson/unit/153/test</code> · 8퍼즐) → <b>유닛 48 잠금 해제</b> '
            '③ <b>섹션 7 건너뛰기 테스트</b>(<code>/lesson/section/7/test</code> · 8퍼즐) → <b>섹션 7 전체 잠금 해제</b>(1번 퍼즐에서 Bxh7+ 오답 1회 → Qd3 정답 후 완주) '
            '④ <b>섹션 7 유닛 2 「메이트를 위한 희생 I」</b>(<code>/lesson/unit/155/test</code> · 8퍼즐) → <b>유닛 2 잠금 해제</b>. '
            '이어 <b>유닛 3 점프 테스트</b>(<code>/lesson/unit/156/test</code>)는 8퍼즐 중 1~5번 통과 후 6번째 퍼즐에서 2회 오답 → 중단(XP·잠금 해제 없음). '
            '22:51~22:52 크레딧 소진(<code>energy_exhausted</code>)으로 멈췄다가 23:30 리셋 티켓 충전 뒤 이어서 완료. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 199) 복귀 · 45초 이상 대기 후 00:17 리더보드 확인 · <b>토너먼트 2위 19,737 XP</b>(19,527 → <b>+210</b>) · '
            '1위 Margo Bog 29,798(<b>-10,061</b>) · 3위 MTD 9,183(<b>+10,554</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966 · '
            '6위 Kei 2,219 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 855 · '
            '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · '
            '다음은 <b>체스 섹션 7 유닛 3</b>(<code>/lesson/unit/156/test</code>)</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('22:12 회차 줄 앵커')

# 8) 상세 노트 추가 (22:12 노트 앞)
detail = ('        <p class="note">🆕 <b>12-19 22:45 정기 회차</b>(22:45~22:51 · 23:30~00:17 학습 · 00:17 리더보드 확인) — 토요일 밤 10시 45분 정기 회차예요. '
          '체스 무료 점프 테스트 <b>4회를 통과</b>해 19,527 → <b>19,737 XP</b>(<b>+210</b>)를 냈어요. '
          '22:51 크레딧 소진으로 한 번 멈췄다가 23:30 리셋 티켓 충전 뒤 이어서 마쳤어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 47 「츠크츠방」 점프 테스트</b>(<code>/lesson/unit/152/test</code> · 8퍼즐) → <b>유닛 47 잠금 해제</b> — '
          '1. g5e6 d8c8 b1f5 · 2. f7d6 c6e7 f1f8 · 3. f4f5 e7g5 e2g4 · 4. g2d5 g8h8 e5d4 · 5. f1c4 g8f8 c1c2 · 6. e5d7 f8g8 d1d4 · 7. f5e7 g8h8 f2f7 · 8. d3b5 b8c6 d1d5. '
          '② <b>유닛 48 「롤리 메이트」 점프 테스트</b>(<code>/lesson/unit/153/test</code> · 8퍼즐) → <b>유닛 48 잠금 해제</b> — '
          '1. d5e6 f6e6 e6f6 · 2. e4f5 f7f8 f5f6 · 3. e3f4 g6f7 f4f5 · 4. g2g3 e6d6 g5f5 · 5. a3a4 c6d6 c4b5 d6d5 b5a5 · 6. h3h4 f6e7 f4f5 · '
          '7. f3f4 f6f6 h3h4 g6g7 f4e5 · 8. c2c3 b1c3 b3 c2b3 c3b1 c2b1. '
          '③ <b>섹션 7 건너뛰기 테스트</b>(<code>/lesson/section/7/test</code> · 8퍼즐) → <b>섹션 7 전체 잠금 해제</b> — '
          '1. d1d3 c3e2 d3e2 · 2. d1b3 b2d3 e2d3 · 3. d2f4 f3d2 f4d2 · 4. c5c6 f5f6 c6b7 f6d6 b7a8 · '
          '5. g3f2 f2h3 g2h3 · 6. g3g4 h3f2 b2f2 · 7. a1a2 c2a3 a2a3 · 8. h6g5 f7f6 h3g4 f6g5 h4g5. '
          '④ <b>섹션 7 유닛 2 「메이트를 위한 희생 I」 점프 테스트</b>(<code>/lesson/unit/155/test</code> · 8퍼즐 · «완벽한 레슨이었어요!») → <b>유닛 2 잠금 해제</b> — '
          '1. d3c3 e5e4 b6a5 · 2. c5e6 e8e6 e1e2 · 3. g4f5 d2f1 f5c8 f1e3 f2e3 · 4. b1b3 e3g2 b3d3 g2f4 g3f4 · '
          '5. g2f3 e4f3 e2f3 h4h3 f3e4 · 6. b2b3 a2b3 c2b3 · 7. d3d4 e5h2 g1h2 · 8. e1h1 h3g2 h1h2 g2f3 e2f3. '
          '⑤ <b>섹션 7 유닛 3 점프 테스트</b>(<code>/lesson/unit/156/test</code>)는 1~5번 퍼즐 통과 후 6번째 퍼즐에서 2회 오답 → 중단(반영 없음) — '
          '6번 퍼즐은 백이 열세인 국면이라 해법을 찾지 못했어요. '
          '일본어 코스(섹션 8 유닛 199)로 복귀하고 45초 이상 대기한 뒤 00:17 리더보드 확인 결과 <b>2위 19,737 XP</b>(19,527 → <b>+210</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,798(<b>-10,061</b>) · 3위 <b>MTD</b> 9,183(<b>+10,554</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,966 · '
          '6위 <b>Kei</b> 2,219 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · 10위 <b>sumaiya mahdia</b> 855 · 11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 347 · '
          '13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 (마감 12-20 19:00 · <b>18시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
          '다음 시작점은 <b>체스 섹션 7 유닛 3</b> 점프 링크(<code>/lesson/unit/156/test</code>, 유닛 4 링크도 열림) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-19/리더보드_2245.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 22:12 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 22:12 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 19,527 XP 🦉</div>', '<div class="head-note">2위 · 19,737 XP 🦉</div>')
rep('현재 <b>2위 19,527 XP</b>(1위 Margo Bog 29,608와 <b>-10,081</b>, 3위 MTD 8,963와 <b>+10,564</b>)',
    '현재 <b>2위 19,737 XP</b>(1위 Margo Bog 29,798와 <b>-10,061</b>, 3위 MTD 9,183와 <b>+10,554</b>)')

# 10) 리더보드 표
rep('''            <div class="xp">29,608<small>XP</small></div>''', '''            <div class="xp">29,798<small>XP</small></div>''')
rep('''              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">19,527<small>XP</small></div>''', '''              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">19,737<small>XP</small></div>''')
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:30%"></i></div>
            </div>
            <div class="xp">8,963<small>XP</small></div>''', '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:31%"></i></div>
            </div>
            <div class="xp">9,183<small>XP</small></div>''')
rep('''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">2,080<small>XP</small></div>''', '''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">2,219<small>XP</small></div>''')
rep('''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">1,939<small>XP</small></div>''', '''              <div class="nm">けっけ</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">2,080<small>XP</small></div>''')
rep('''              <div class="nm">Jenny He · 준결승 마지노선</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">851<small>XP</small></div>''', '''              <div class="nm">sumaiya mahdia · 준결승 마지노선</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">855<small>XP</small></div>''')
rep('''              <div class="nm">sumaiya mahdia</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">795<small>XP</small></div>''', '''              <div class="nm">Jenny He</div>
              <div class="bar"><i style="width:3%"></i></div>
            </div>
            <div class="xp">851<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 19,527 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 19,737 XP!</span>')
rep('<span class="desc">825일 연속 · 토너먼트 2위 19,527 XP · 1위와 -10,081</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 19,737 XP · 1위와 -10,061</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 19,527 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 19,737 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 19,527 XP · 1위와 10,081 차 🦉'", "'토너먼트 2위 19,737 XP · 1위와 10,061 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="n">825<small>일</small></div>', '<div class="n">826<small>일</small></div>')
rep('<div class="cap">연속 스트릭 · 12-19 22:38 확인</div>', '<div class="cap">연속 스트릭 · 12-19 22:45 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>825일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(20시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 6 유닛 47 「츠크츠방」</b> 점프 링크(<code>/lesson/unit/152/test</code>, 유닛 42~46 잠금 해제 · 섹션 7 건너뛰기 링크도 남음) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(18시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 3</b> 점프 링크(<code>/lesson/unit/156/test</code>, 유닛 47·48 · 섹션 7 · 유닛 2 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 19,527 XP · 825일 · 12-19 22:38 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 19,737 XP · 826일 · 12-19 22:45 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 22:38 확인 토너먼트 2위 19,527 XP</b>(22:12 정기 회차 체스 섹션 6 유닛 42~46 무료 점프 테스트 5회 통과 +250 XP · 유닛 42~46 잠금 해제) · 1위 Margo Bog 29,608(<b>-10,081</b>) · 3위 MTD 8,963(<b>+10,564</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>825일</b> · 다음은 체스 섹션 6 유닛 47 「츠크츠방」 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-19 22:45 확인 토너먼트 2위 19,737 XP</b>(22:45 정기 회차 체스 무료 점프 테스트 4회 통과 +210 XP — 유닛 47·48 · 섹션 7 건너뛰기 · 유닛 2 잠금 해제, 유닛 3은 5/8 중단) · 1위 Margo Bog 29,798(<b>-10,061</b>) · 3위 MTD 9,183(<b>+10,554</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 3 점프 링크</li>')

# 18) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(19,527 XP · 825일)', '듀오링고 <b>2위 추격</b>(19,737 XP · 826일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261219_2238';", "var STATUS_VER = '20261220_0017';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('19,737:', s.count('19,737'), '| 19,527:', s.count('19,527'))
print('-10,061:', s.count('-10,061'), '| +10,554:', s.count('+10,554'), '| -10,081:', s.count('-10,081'))
print('826일:', s.count('826일'), '| 825<small>:', s.count('825<small>'))
print('리더보드_2245:', s.count('리더보드_2245'))
print('/lesson/unit/156/test:', s.count('/lesson/unit/156/test'))
print('width:66%:', s.count('width:66%'), '| width:31%:', s.count('width:31%'))
