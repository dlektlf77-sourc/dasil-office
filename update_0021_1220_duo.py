#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 00:21 정기 회차(체스 섹션 7 유닛 3~7 무료 점프 테스트 5회 통과 · 00:51 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 19,737 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 20,037 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-19 22:45 확인 <b>토너먼트 2위</b> · 19,737 XP<br>1위 Margo Bog 29,798(<b>-10,061</b>) · 3위 MTD 9,183(<b>+10,554</b>) · 하트 5/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 00:51 확인 <b>토너먼트 2위</b> · 20,037 XP<br>1위 Margo Bog 29,798(<b>-9,761</b>) · 3위 MTD 9,463(<b>+10,574</b>) · 하트 5/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 00:51 확인 <b>토너먼트 2위 · 20,037 XP</b>'
            '(19,737 → <b>+300</b> = 00:21 정기 회차 체스 무료 점프 테스트 5회 통과 +250 · 5회차 유닛 7은 퀘스트 2배 XP 부스트 +100) · '
            '1위와 <b>-9,761</b> · 3위와 <b>+10,574</b>예요. 1위 Margo Bog 29,798 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 18시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '00:21 정기 회차는 체스 <b>섹션 7 유닛 3 「드러난 더블 체크 I」</b>(<code>/lesson/unit/156/test</code>) · '
            '<b>유닛 4 「승진을 위한 디플렉션」</b>(<code>/lesson/unit/157/test</code>) · '
            '<b>유닛 5 「폰 구조를 망가뜨리기」</b>(<code>/lesson/unit/158/test</code>) · '
            '<b>유닛 6 「포크로 유인 II」</b>(<code>/lesson/unit/159/test</code>) · '
            '<b>유닛 7 「1수 메이트 막기」</b>(<code>/lesson/unit/160/test</code>) 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 '
            '<b>유닛 3~7 잠금 해제</b>예요. 유닛 6 완료로 오늘의 퀘스트 「레슨 5개에서 90% 이상」 5/5 달성 → <b>무료 15분 2배 XP 부스트</b>로 유닛 7이 +100 XP. '
            '다음은 <b>체스 섹션 7 유닛 8 「\'체크하다\'인가요, 아니면 \'메이트하다\'인가요?」</b> 점프 링크(코스 맵에 「유닛 8(으)로 건너뜁니다」 링크 있음, 예상 경로 <code>/lesson/unit/161/test</code>), '
            '영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 19,737 XP</span>', '<span>토너먼트 2위 · 20,037 XP</span>')

# 5) 점검 요약 머리
rep('<small>12.19 22:45 · 토너먼트 2위 19,737 XP · 826일 · 하트 5/5</small>',
    '<small>12.20 00:51 · 토너먼트 2위 20,037 XP · 826일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>00:17 확인 · 19,737 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>00:51 확인 · 20,037 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>19,737 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>20,037 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,798(<b>-10,061</b>) · 3위 MTD 9,183(<b>+10,554</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 29,798(<b>-9,761</b>) · 3위 MTD 9,463(<b>+10,574</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (22:45 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">22:45 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">00:21 정기 회차(00:21~00:51 학습 · 00:51 리더보드 확인): 체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 4 + 2배 부스트 +100 = +300 XP) — '
            '① <b>유닛 3 「드러난 더블 체크 I」</b>(<code>/lesson/unit/156/test</code> · 8퍼즐) → <b>유닛 3 잠금 해제</b> '
            '② <b>유닛 4 「승진을 위한 디플렉션」</b>(<code>/lesson/unit/157/test</code> · 8퍼즐) → <b>유닛 4 잠금 해제</b> '
            '③ <b>유닛 5 「폰 구조를 망가뜨리기」</b>(<code>/lesson/unit/158/test</code> · 8퍼즐 · «완벽한 레슨이었어요!») → <b>유닛 5 잠금 해제</b> '
            '④ <b>유닛 6 「포크로 유인 II」</b>(<code>/lesson/unit/159/test</code> · 8퍼즐 · «완벽한 레슨이었어요!») → <b>유닛 6 잠금 해제</b> — 이때 오늘의 퀘스트 「레슨 5개에서 90% 이상」 5/5 달성으로 <b>무료 15분 2배 XP 부스트</b> 획득 '
            '⑤ <b>유닛 7 「1수 메이트 막기」</b>(<code>/lesson/unit/160/test</code> · 8퍼즐 · «완벽한 레슨이었어요!» · 2배 XP <b>+100</b>) → <b>유닛 7 잠금 해제</b>. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 00:51 리더보드 확인 · <b>토너먼트 2위 20,037 XP</b>(19,737 → <b>+300</b>) · '
            '1위 Margo Bog 29,798(<b>-9,761</b>) · 3위 MTD 9,463(<b>+10,574</b>) · 4위 Lena Filyanova 7,096 · 5위 shizuka 3,966 · '
            '6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 855 · '
            '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 오늘의 퀘스트 2종 완료(50/50 · 5/5) · '
            '다음은 <b>체스 섹션 7 유닛 8</b> 점프 링크</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('22:45 회차 줄 앵커')

# 8) 상세 노트 추가 (22:45 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 00:21 정기 회차</b>(00:21~00:51 학습 · 00:51 리더보드 확인) — 일요일 자정 직후 00시 21분 정기 회차예요. '
          '체스 섹션 7 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 19,737 → <b>20,037 XP</b>(<b>+300</b>)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 3 「드러난 더블 체크 I」 점프 테스트</b>(<code>/lesson/unit/156/test</code> · 8퍼즐 · 지난 회차 6번 퍼즐에서 중단했던 테스트를 처음부터 완주) → <b>유닛 3 잠금 해제</b> — '
          '1. h4h6 g7h6 h1h6 · 2. h4h7 h8h7 d3h3 · 3. a8f8 f5f8 f1f8 · 4. f5f7 f8f7 e1e8 · 5. f3f8 d6f8 f1f8 · 6. h4h8 g7h8 h1h8 · 7. c6a8 b6a8 f1f8 · 8. b7c8 e6c8 d1d8. '
          '② <b>유닛 4 「승진을 위한 디플렉션」 점프 테스트</b>(<code>/lesson/unit/157/test</code> · 8퍼즐) → <b>유닛 4 잠금 해제</b> — '
          '1. d5e7 g8h7 e7c6 b5b3 c6d8 · 2. d5e7 g8h7 e7g6 · 3. f5e6 f7e6 c1e3 · 4. e4d5 · 5. h4f6 · 6. c3b4 c5b5 b4f8 · 7. g6f7 · 8. c5c6 d6d7 c6d6 d7e8 d6d5. '
          '③ <b>유닛 5 「폰 구조를 망가뜨리기」 점프 테스트</b>(<code>/lesson/unit/158/test</code> · 8퍼즐 · «완벽한 레슨이었어요!») → <b>유닛 5 잠금 해제</b> — '
          '1. g1g2 g8g2 b7b8q · 2. d5e7 e8e7 c7c8q · 3. e5e6 f7e6 g7g8q · 4. e4c6 d7c6 e7e8q · 5. f8d7 b6d7 a7a8q · 6. e6g5 h7g5 f7f8q · 7. e4d6 f7d6 h7h8q · 8. d1d4 e5d4 b7b8q. '
          '④ <b>유닛 6 「포크로 유인 II」 점프 테스트</b>(<code>/lesson/unit/159/test</code> · 8퍼즐 · «완벽한 레슨이었어요!») → <b>유닛 6 잠금 해제</b> — '
          '1. g4g5 f6f5 f3e5 · 2. b4b5 c6b5 c3d5 · 3. e2a6 b7a6 · 4. c1h6 g7h6 · 5. f4h6 g7h6 · 6. c1h6 g7h6 · 7. b3a5 b6a5 · 8. c3d5 c6d5. '
          '유닛 6 완료 직후 오늘의 퀘스트 「레슨 5개에서 90% 이상의 점수 받기」 5/5 달성 → <b>무료 15분 2배 XP 부스트</b> 획득(«앞으로 15분 동안 XP를 두 배로 획득하세요!»). '
          '⑤ <b>유닛 7 「1수 메이트 막기」 점프 테스트</b>(<code>/lesson/unit/160/test</code> · 8퍼즐 · «완벽한 레슨이었어요!» · 2배 XP <b>+100</b>) → <b>유닛 7 잠금 해제</b> — '
          '1. c1c6 c8c6 b3d5 g8h8 d5c6 · 2. f7g7 h8g7 d5f7 g7h6 f7e8 · 3. c4f7 g8f7 d1b3 d6d5 b3b4 · 4. b5b6 a7b6 e8e6 b6a5 e6g6 · 5. e7f8 g8f8 f2f3 h3f3 e2f3 · '
          '6. e7f8 g8f8 f1f2 a2f2 g1f2 · 7. f4e5 d6e5 d3d4 e5f6 d4c5 · 8. h7f7 e7f7 e5e6 f7f6 e6d7. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 00:51 리더보드 확인 결과 <b>2위 20,037 XP</b>(19,737 → <b>+300</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 29,798(<b>-9,761</b>) · 3위 <b>MTD</b> 9,463(<b>+10,574</b>) · 4위 <b>Lena Filyanova</b> 7,096 · 5위 <b>shizuka</b> 3,966 · '
          '6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · 10위 <b>sumaiya mahdia</b> 855 · 11위 <b>Jenny He</b> 851 · '
          '12위 <b>Sneha Dey</b> 347 · 13위 naorion 282 · 14위 Janice 280 · 15위 cuevas 222 (마감 12-20 19:00 · <b>18시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 오늘의 퀘스트 2종 완료(50 XP 50/50 · 레슨 5개 90% 이상 5/5 · 콤보 보너스 0/15). '
          '다음 시작점은 <b>체스 섹션 7 유닛 8</b> 「\'체크하다\'인가요, 아니면 \'메이트하다\'인가요?」 점프 링크(코스 맵에 "유닛 8(으)로 건너뜁니다" 링크 확인 · 예상 경로 <code>/lesson/unit/161/test</code>, 별도 클릭 확인은 생략) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0021.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-19 22:45 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-19 22:45 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 19,737 XP 🦉</div>', '<div class="head-note">2위 · 20,037 XP 🦉</div>')
rep('현재 <b>2위 19,737 XP</b>(1위 Margo Bog 29,798와 <b>-10,061</b>, 3위 MTD 9,183와 <b>+10,554</b>)',
    '현재 <b>2위 20,037 XP</b>(1위 Margo Bog 29,798와 <b>-9,761</b>, 3위 MTD 9,463와 <b>+10,574</b>)')

# 10) 리더보드 표
rep('''              <div class="bar"><i style="width:66%"></i></div>
            </div>
            <div class="xp">19,737<small>XP</small></div>''', '''              <div class="bar"><i style="width:67%"></i></div>
            </div>
            <div class="xp">20,037<small>XP</small></div>''')
rep('''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:31%"></i></div>
            </div>
            <div class="xp">9,183<small>XP</small></div>''', '''              <div class="nm">MTD</div>
              <div class="bar"><i style="width:32%"></i></div>
            </div>
            <div class="xp">9,463<small>XP</small></div>''')
rep('''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:7%"></i></div>
            </div>
            <div class="xp">2,219<small>XP</small></div>''', '''              <div class="nm">Kei</div>
              <div class="bar"><i style="width:9%"></i></div>
            </div>
            <div class="xp">2,728<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 19,737 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 20,037 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 19,737 XP · 1위와 -10,061</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 20,037 XP · 1위와 -9,761</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 19,737 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 20,037 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 19,737 XP · 1위와 10,061 차 🦉'", "'토너먼트 2위 20,037 XP · 1위와 9,761 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-19 22:45 확인</div>', '<div class="cap">연속 스트릭 · 12-20 00:51 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(18시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 3</b> 점프 링크(<code>/lesson/unit/156/test</code>, 유닛 47·48 · 섹션 7 · 유닛 2 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(18시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 8</b> 점프 링크(코스 맵에 「유닛 8(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/161/test</code>, 유닛 3~7 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 19,737 XP · 826일 · 12-19 22:45 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 20,037 XP · 826일 · 12-20 00:51 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-19 22:45 확인 토너먼트 2위 19,737 XP</b>(22:45 정기 회차 체스 무료 점프 테스트 4회 통과 +210 XP — 유닛 47·48 · 섹션 7 건너뛰기 · 유닛 2 잠금 해제, 유닛 3은 5/8 중단) · 1위 Margo Bog 29,798(<b>-10,061</b>) · 3위 MTD 9,183(<b>+10,554</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 3 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-20 00:51 확인 토너먼트 2위 20,037 XP</b>(00:21 정기 회차 체스 무료 점프 테스트 5회 통과 +300 XP — 섹션 7 유닛 3~7 잠금 해제 · 유닛 7은 퀘스트 2배 부스트 +100) · 1위 Margo Bog 29,798(<b>-9,761</b>) · 3위 MTD 9,463(<b>+10,574</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 8 점프 링크</li>')

# 18) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(19,737 XP · 826일)', '듀오링고 <b>2위 추격</b>(20,037 XP · 826일)')

# 19) STATUS_VER
rep("var STATUS_VER = '20261220_0017';", "var STATUS_VER = '20261220_0051';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('20,037:', s.count('20,037'), '| 19,737:', s.count('19,737'))
print('-9,761:', s.count('-9,761'), '| +10,574:', s.count('+10,574'), '| -10,061:', s.count('-10,061'))
print('826일:', s.count('826일'))
print('리더보드_0021:', s.count('리더보드_0021'))
print('/lesson/unit/160/test:', s.count('/lesson/unit/160/test'))
print('width:67%:', s.count('width:67%'), '| width:32%:', s.count('width:32%'), '| width:9%:', s.count('width:9%'))
