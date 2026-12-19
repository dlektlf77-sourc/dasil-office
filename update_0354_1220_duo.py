#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 03:30 정기 회차(체스 섹션 7 유닛 33~37 무료 점프 테스트 5회 통과 · 03:54 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 21,297 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 21,547 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-20 03:25 확인 <b>토너먼트 2위</b> · 21,297 XP<br>1위 Margo Bog 30,608(<b>-9,311</b>) · 3위 MTD 9,463(<b>+11,834</b>) · 하트 5/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 03:54 확인 <b>토너먼트 2위</b> · 21,547 XP<br>1위 Margo Bog 32,062(<b>-10,515</b>) · 3위 MTD 9,463(<b>+12,084</b>) · 하트 5/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 03:54 확인 <b>토너먼트 2위 · 21,547 XP</b>'
            '(21,297 → <b>+250</b> = 03:30 정기 회차 체스 무료 점프 테스트 5회 통과 × 50) · '
            '1위와 <b>-10,515</b> · 3위와 <b>+12,084</b>예요. 1위 Margo Bog 32,062 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 15시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '03:30 정기 회차는 체스 <b>섹션 7 유닛 33 「그레코 메이트」</b>(<code>/lesson/unit/186/test</code>) · '
            '<b>유닛 34 「홍보」</b>(<code>/lesson/unit/187/test</code>) · '
            '<b>유닛 35 「평행한 비숍들로 메이트하다」</b>(<code>/lesson/unit/188/test</code>) · '
            '<b>유닛 36 「유인 스큐어」</b>(<code>/lesson/unit/189/test</code>) · '
            '<b>유닛 37 「보덴 메이트」</b>(<code>/lesson/unit/190/test</code>) 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 '
            '<b>유닛 33~37 잠금 해제</b>예요. '
            '다음은 <b>체스 섹션 7 유닛 38 「갇힌 기물 II」</b> 점프 링크(코스 맵에 「유닛 38(으)로 건너뜁니다」 링크 있음, <code>/lesson/unit/191/test</code> 예상), '
            '영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 21,297 XP</span>', '<span>토너먼트 2위 · 21,547 XP</span>')

# 4-1) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(21,297 XP · 826일)', '듀오링고 <b>2위 추격</b>(21,547 XP · 826일)')

# 5) 점검 요약 머리
rep('<small>12.20 03:25 · 토너먼트 2위 21,297 XP · 826일 · 하트 5/5</small>',
    '<small>12.20 03:54 · 토너먼트 2위 21,547 XP · 826일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>03:25 확인 · 21,297 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>03:54 확인 · 21,547 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>21,297 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>21,547 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 30,608(<b>-9,311</b>) · 3위 MTD 9,463(<b>+11,834</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-10,515</b>) · 3위 MTD 9,463(<b>+12,084</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (03:02 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">03:02 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">03:30 정기 회차(03:32~03:52 학습 · 03:54 리더보드 확인): 체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
            '① <b>유닛 33 「그레코 메이트」</b>(<code>/lesson/unit/186/test</code> · 8퍼즐) → <b>유닛 33 잠금 해제</b> '
            '② <b>유닛 34 「홍보」</b>(<code>/lesson/unit/187/test</code> · 8퍼즐) → <b>유닛 34 잠금 해제</b> '
            '③ <b>유닛 35 「평행한 비숍들로 메이트하다」</b>(<code>/lesson/unit/188/test</code> · 8퍼즐 · 8퍼즐 모두 퀸 승격 메이트) → <b>유닛 35 잠금 해제</b> '
            '④ <b>유닛 36 「유인 스큐어」</b>(<code>/lesson/unit/189/test</code> · 8퍼즐) → <b>유닛 36 잠금 해제</b> '
            '⑤ <b>유닛 37 「보덴 메이트」</b>(<code>/lesson/unit/190/test</code> · 8퍼즐) → <b>유닛 37 잠금 해제</b>. '
            '유닛 34·37 잠금 해제 뒤 광고(Super 홍보) 팝업을 X로 닫고 「아니요, 괜찮아요」로 거절. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
            '일본어 코스(섹션 8 유닛 199) 복귀 · 45초 이상 대기 후 03:54 리더보드 확인 · <b>토너먼트 2위 21,547 XP</b>(21,297 → <b>+250</b>) · '
            '1위 Margo Bog 32,062(<b>-10,515</b>) · 3위 MTD 9,463(<b>+12,084</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · '
            '6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 905 · '
            '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 다음은 <b>체스 섹션 7 유닛 38</b> 점프 링크</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('03:02 회차 줄 앵커')

# 8) 상세 노트 추가 (03:02 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 03:30 정기 회차</b>(03:32~03:52 학습 · 03:54 리더보드 확인) — 일요일 새벽 03시 30분 정기 회차예요. '
          '체스 섹션 7 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 21,297 → <b>21,547 XP</b>(<b>+250</b> · 점프 5×50=+250)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, Super 팝업은 거절. '
          '① <b>유닛 33 「그레코 메이트」 점프 테스트</b>(<code>/lesson/unit/186/test</code> · 8퍼즐) → <b>유닛 33 잠금 해제</b> — '
          '1. c2h7 (…h8h7) e5h5 · 2. h6h7 (…h8h7) g4h4 · 3. h4h7 (…h8h7) f3h3 · 4. h1h7 (…h8h7) a1h1 · 5. f6g6 (…f7g6) c3h8 · '
          '6. h3h7 (…h8h7) d1h5 (…h7g7) h5h6 · 7. c4f7 (…g8f7) d4d5(대안 d4c4) · 8. d5f6 (…g7f6). '
          '② <b>유닛 34 「홍보」 점프 테스트</b>(<code>/lesson/unit/187/test</code> · 8퍼즐) → <b>유닛 34 잠금 해제</b> — '
          '1. g5h6 (…g7h8) e6e8 · 2. g6f7 (…g8h8) f7h5 · 3. e1h4 (…e3h6) h4h6 · 4. a5c7 (…b8a8) d7a4 · '
          '5. h5f7 (…g8h8) f7f8 (…d8f8) f1f8 · 6. e5g6 (…h7g6) b3h3 (…e7h4) h3h4 · '
          '7. e5g6 (…h7g6) f1h1 (…c3h3) h1h3 · 8. f5f6 (…e6f6) d1d8 (…c6e8) d8e8 (…g6f8) e8f8. '
          '③ <b>유닛 35 「평행한 비숍들로 메이트하다」 점프 테스트</b>(<code>/lesson/unit/188/test</code> · 8퍼즐) → <b>유닛 35 잠금 해제</b> — '
          '1. e8f6 (…h4f6) e6f6 (…f4g4) d7d8q · 2. d6f5 (…g4f5) e4f5 (…f4f5) c7c8q · 3. g6g8 (…f8g8) h7g8q · '
          '4. f5f6 (…e5f6) g6f6 (…f8e8) h7h8q · 5. e6e5 (…f5e5) f7f8q · 6. d3d4 (…c4d4) c7c8q · '
          '7. c6d6 (…d2d6) c5d6 (…e5d6) d7d8q · 8. d4c4 (…c2c4) d5c4 (…f6g7) c7c8q. '
          '(유닛 35는 8퍼즐 모두 마지막 수가 퀸 승격 메이트 · 승격 창에서 퀸 선택.) '
          '④ <b>유닛 36 「유인 스큐어」 점프 테스트</b>(<code>/lesson/unit/189/test</code> · 8퍼즐) → <b>유닛 36 잠금 해제</b> — '
          '1. e3e6 (…f7e6) d3g6 · 2. e5f6 (…f8f6) d4f6 · 3. e1e8 (…g7f8) h4f6 · 4. c3f6 · 5. b2f6 · 6. d3a6 · 7. g5f6 · '
          '8. c3d4 (…c5d4) b2d4 (…f8f6) d4f6. '
          '⑤ <b>유닛 37 「보덴 메이트」 점프 테스트</b>(<code>/lesson/unit/190/test</code> · 8퍼즐) → <b>유닛 37 잠금 해제</b> — '
          '1. g4g5 (…f6g5) h3g3 (…g5f6) g3g8 · 2. e6d7 (…c8d7) b1b7 (…d7d6) b7g7 · 3. g6f7 (…e7f7) h4h7 (…f7g6) h7c7 · '
          '4. d6e6 (…f7e6) g2h3 (…e6d6) h3c8 · 5. c1c5 (…b6c5) b2a3 (…c5b6) a3e7 · 6. e5e6 (…f6e6) b1a2 (…e6d7) a2g8 · '
          '7. f4f5 (…e5f5) h6h5 (…f5e6) h5a5 · 8. e1e8 (…d8e8) d5g8 (…e8e7) g8a8. '
          '유닛 34·37 잠금 해제 뒤 광고(Super 홍보) 팝업을 X로 닫고 「아니요, 괜찮아요」로 거절. '
          '일본어 코스(섹션 8 유닛 199)로 복귀하고 45초 이상 대기한 뒤 03:54 리더보드 확인 결과 <b>2위 21,547 XP</b>(21,297 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 32,062(<b>-10,515</b>) · 3위 <b>MTD</b> 9,463(<b>+12,084</b>) · 4위 <b>Lena Filyanova</b> 7,352 · '
          '5위 <b>shizuka</b> 3,966 · 6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 <b>Yıldız</b> 1,683 · '
          '10위 <b>sumaiya mahdia</b> 905 (마감 12-20 19:00 · 리더보드 표시 <b>15시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 2종 완료(50 XP 50/50 · 레슨 5개 90% 이상 5/5 · 콤보 보너스 5/15). '
          '다음 시작점은 <b>체스 섹션 7 유닛 38 「갇힌 기물 II」</b> 점프 링크(코스 맵에 「유닛 38(으)로 건너뜁니다」 링크 확인 · 예상 경로 <code>/lesson/unit/191/test</code>) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0330.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 03:02 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-20 03:02 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 21,297 XP 🦉</div>', '<div class="head-note">2위 · 21,547 XP 🦉</div>')
rep('현재 <b>2위 21,297 XP</b>(1위 Margo Bog 30,608와 <b>-9,311</b>, 3위 MTD 9,463와 <b>+11,834</b>)',
    '현재 <b>2위 21,547 XP</b>(1위 Margo Bog 32,062와 <b>-10,515</b>, 3위 MTD 9,463와 <b>+12,084</b>)')

# 10) 리더보드 표
rep('              <div class="xp">30,608<small>XP</small></div>', '              <div class="xp">32,062<small>XP</small></div>')
rep('''              <div class="bar"><i style="width:70%"></i></div>
            </div>
            <div class="xp">21,297<small>XP</small></div>''', '''              <div class="bar"><i style="width:67%"></i></div>
            </div>
            <div class="xp">21,547<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 21,297 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 21,547 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 21,297 XP · 1위와 -9,311</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 21,547 XP · 1위와 -10,515</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 21,297 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 21,547 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 21,297 XP · 1위와 9,311 차 🦉'", "'토너먼트 2위 21,547 XP · 1위와 10,515 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-20 03:25 확인</div>', '<div class="cap">연속 스트릭 · 12-20 03:54 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(15시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 33</b> 점프 링크(코스 맵에 「유닛 33(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/186/test</code>, 유닛 28~32 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(15시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 38</b> 점프 링크(코스 맵에 「유닛 38(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/191/test</code>, 유닛 33~37 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 21,297 XP · 826일 · 12-20 03:25 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 21,547 XP · 826일 · 12-20 03:54 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-20 03:25 확인 토너먼트 2위 21,297 XP</b>(03:02 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP — 섹션 7 유닛 28~32 잠금 해제) · 1위 Margo Bog 30,608(<b>-9,311</b>) · 3위 MTD 9,463(<b>+11,834</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 33 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-20 03:54 확인 토너먼트 2위 21,547 XP</b>(03:30 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP — 섹션 7 유닛 33~37 잠금 해제) · 1위 Margo Bog 32,062(<b>-10,515</b>) · 3위 MTD 9,463(<b>+12,084</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 38 점프 링크</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261220_0325';", "var STATUS_VER = '20261220_0354';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('21,547:', s.count('21,547'), '| 21,297:', s.count('21,297'))
print('-10,515:', s.count('-10,515'), '| +12,084:', s.count('+12,084'), '| -9,311:', s.count('-9,311'))
print('32,062:', s.count('32,062'), '| 30,608:', s.count('30,608'))
print('826일:', s.count('826일'))
print('리더보드_0330:', s.count('리더보드_0330'))
print('/lesson/unit/190/test:', s.count('/lesson/unit/190/test'))
print('width:67%:', s.count('width:67%'))
print('03:54:', s.count('03:54'), '| 03:25:', s.count('03:25'))
