#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 04:00 정기 회차(체스 섹션 7 유닛 38~42 무료 점프 테스트 5회 통과 · 04:24 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 21,547 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 21,797 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-20 03:54 확인 <b>토너먼트 2위</b> · 21,547 XP<br>1위 Margo Bog 32,062(<b>-10,515</b>) · 3위 MTD 9,463(<b>+12,084</b>) · 하트 5/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 04:24 확인 <b>토너먼트 2위</b> · 21,797 XP<br>1위 Margo Bog 32,062(<b>-10,265</b>) · 3위 MTD 9,463(<b>+12,334</b>) · 하트 5/5 · 보석 777 · 826일</div>')

# 3) 오늘의 핵심 문단
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 04:24 확인 <b>토너먼트 2위 · 21,797 XP</b>'
            '(21,547 → <b>+250</b> = 04:00 정기 회차 체스 무료 점프 테스트 5회 통과 × 50) · '
            '1위와 <b>-10,265</b> · 3위와 <b>+12,334</b>예요. 1위 Margo Bog 32,062 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. '
            '목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 14시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> '
            '보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b>. '
            '04:00 정기 회차는 체스 <b>섹션 7 유닛 38 「갇힌 기물 II」</b>(<code>/lesson/unit/191/test</code>) · '
            '<b>유닛 39 「질식 메이트」</b>(<code>/lesson/unit/192/test</code>) · '
            '<b>유닛 40 「근접 퀸 체크메이트」</b>(<code>/lesson/unit/193/test</code>) · '
            '<b>유닛 41 「기물 교환 희생」</b>(<code>/lesson/unit/194/test</code>) · '
            '<b>유닛 42 「도브테일 메이트」</b>(<code>/lesson/unit/195/test</code>) 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 '
            '<b>유닛 38~42 잠금 해제</b>예요. '
            '다음은 <b>체스 섹션 7 유닛 43 「퀸과 나이트 메이트」</b> 점프 링크(코스 맵에 「유닛 43(으)로 건너뜁니다」 링크 있음, <code>/lesson/unit/196/test</code> 예상), '
            '영어는 <b>유닛 180 스토리</b> 노드예요.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 21,547 XP</span>', '<span>토너먼트 2위 · 21,797 XP</span>')

# 4-1) 위버스 줄 속 오늘 정리 듀오링고 수치
rep('듀오링고 <b>2위 추격</b>(21,547 XP · 826일)', '듀오링고 <b>2위 추격</b>(21,797 XP · 826일)')

# 5) 점검 요약 머리
rep('<small>12.20 03:54 · 토너먼트 2위 21,547 XP · 826일 · 하트 5/5</small>',
    '<small>12.20 04:24 · 토너먼트 2위 21,797 XP · 826일 · 하트 5/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>03:54 확인 · 21,547 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>04:24 확인 · 21,797 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>21,547 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>21,797 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-10,515</b>) · 3위 MTD 9,463(<b>+12,084</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,062(<b>-10,265</b>) · 3위 MTD 9,463(<b>+12,334</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

# 7) 새 회차 줄 삽입 (03:30 회차 줄 앞)
anchor = '<p class="chk-li"><span class="mu">03:30 정기 회차('
new_line = ('<p class="chk-li"><span class="mu">04:00 정기 회차(04:03~04:22 학습 · 04:24 리더보드 확인): 체스 무료 점프 테스트 <b>5회 통과</b>(보석 0 · +50 × 5 = +250 XP) — '
            '① <b>유닛 38 「갇힌 기물 II」</b>(<code>/lesson/unit/191/test</code> · 8퍼즐) → <b>유닛 38 잠금 해제</b> '
            '② <b>유닛 39 「질식 메이트」</b>(<code>/lesson/unit/192/test</code> · 8퍼즐) → <b>유닛 39 잠금 해제</b> '
            '③ <b>유닛 40 「근접 퀸 체크메이트」</b>(<code>/lesson/unit/193/test</code> · 8퍼즐) → <b>유닛 40 잠금 해제</b> '
            '④ <b>유닛 41 「기물 교환 희생」</b>(<code>/lesson/unit/194/test</code> · 8퍼즐) → <b>유닛 41 잠금 해제</b> '
            '⑤ <b>유닛 42 「도브테일 메이트」</b>(<code>/lesson/unit/195/test</code> · 8퍼즐) → <b>유닛 42 잠금 해제</b>. '
            '이번 회차에도 잠금 해제 뒤 광고·Super 팝업이 뜨지 않았어요. '
            '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b> (Super 팝업 없음). '
            '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 04:24 리더보드 확인 · <b>토너먼트 2위 21,797 XP</b>(21,547 → <b>+250</b>) · '
            '1위 Margo Bog 32,062(<b>-10,265</b>, 직전 03:54 이후 점수 변동 없음) · 3위 MTD 9,463(<b>+12,334</b>) · '
            '4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · 6위 Kei 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · 9위 Yıldız 1,683 · 10위 sumaiya mahdia 905 · '
            '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 다음은 <b>체스 섹션 7 유닛 43</b> 점프 링크</span></p>\n')
if anchor in s:
    s = s.replace(anchor, new_line + '            ' + anchor, 1)
else:
    miss.append('03:30 회차 줄 앵커')

# 8) 상세 노트 추가 (03:30 노트 앞)
detail = ('        <p class="note">🆕 <b>12-20 04:00 정기 회차</b>(04:03~04:22 학습 · 04:24 리더보드 확인) — 일요일 새벽 04시 정기 회차예요. '
          '체스 섹션 7 무료 점프 테스트 <b>5회를 모두 오답 없이 통과</b>해 21,547 → <b>21,797 XP</b>(<b>+250</b> · 점프 5×50=+250)를 냈어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>, 이번 회차에도 잠금 해제 뒤 광고·Super 팝업은 뜨지 않았어요. '
          '① <b>유닛 38 「갇힌 기물 II」 점프 테스트</b>(<code>/lesson/unit/191/test</code> · 8퍼즐) → <b>유닛 38 잠금 해제</b> — '
          '1. f3c6 (…b7c6) c4a6 · 2. f3c6 (…b7c6) d3a6 · 3. e4c6 (…b7c6) c4a6 · 4. d3a6 · 5. e3h6 · 6. b5a6 · 7. d5c6 · '
          '8. e2b5 (…a6b5) f1b5 (…b7c6) b5c6 (8퍼즐 모두 체크메이트). '
          '② <b>유닛 39 「질식 메이트」 점프 테스트</b>(<code>/lesson/unit/192/test</code> · 8퍼즐) → <b>유닛 39 잠금 해제</b> — '
          '1. c3a4 (…b2a1) d1a1 · 2. e2d3 (…c6b4) d3c2 · 3. f3g4 (…h3g4) d1g4 · 4. b1a1 (…a2b2) f1b1 (…b2a1) b1a1 · '
          '5. d1b3 (…c4c5) d4c5 · 6. e2d2 (…c3d3) d2d3 · 7. f2f4 (…g5g4) h3g4 · 8. f3e3 (…e2e3) g1f2 (…e3h3) g2h3. '
          '③ <b>유닛 40 「근접 퀸 체크메이트」 점프 테스트</b>(<code>/lesson/unit/193/test</code> · 8퍼즐) → <b>유닛 40 잠금 해제</b> — '
          '1. d2h6 (…g7g8) g4f6 · 2. g5h6 (…h7g8) f5e7 · 3. e4g6 (…g7f8) e5d7 · 4. h5h6 (…h8g8) d5e7 · '
          '5. h2g4 (…f6g7) h5h6 (…g7g8) g4f6 · 6. c4d6 (…f7g6) c8g4 (…g6h6) d6f5 · 7. e7f6 (…d4f6) f7f6 (…h8g8) d5e7 · '
          '8. e2e6 (…g8f8) b2g7 (…f8g7) e6f6 (…g7g8) g4h6 (8퍼즐 모두 체크메이트). '
          '④ <b>유닛 41 「기물 교환 희생」 점프 테스트</b>(<code>/lesson/unit/194/test</code> · 8퍼즐) → <b>유닛 41 잠금 해제</b> — '
          '1. e5h8 · 2. d8h8 · 3. e7f8 · 4. f6h8 · 5. d1d8 (…c8d8) c7d8 · 6. h4h7 (…h8h7) e8h5 · 7. h3h7 (…h8h7) f7h5 · '
          '8. c7c8 (…a8c8) d7c8 (…e7d8) c8d8 (8퍼즐 모두 체크메이트 · 앞 4퍼즐은 한 수 메이트). '
          '⑤ <b>유닛 42 「도브테일 메이트」 점프 테스트</b>(<code>/lesson/unit/195/test</code> · 8퍼즐) → <b>유닛 42 잠금 해제</b> — '
          '1. e8f8 (…f7f8) e4e8 · 2. b3b4 (…b5b4) e5e6 (…b4c5) e6e7 · 3. d1d7 (…e7d7) e4f6 (…g8g7) f6d7 · '
          '4. h6f6 (…c6f6) c5d7 (…b8c7) d7f6 · 5. f7f5 (…g6f5) g5g6 (…a6c7) g6g7 · 6. f3e3 (…d4e3) f2f6 (…d7d4) b2d4 · '
          '7. c5d5 (…d7d5) e4f6 (…g8f8) f6d5 · 8. e1e6 (…g6e6) c6d5 (…e6d5) c4d5. '
          '일본어 코스(섹션 8 유닛 200)로 복귀하고 45초 이상 대기한 뒤 04:24 리더보드 확인 결과 <b>2위 21,797 XP</b>(21,547 → <b>+250</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 32,062(<b>-10,265</b> · 03:54 32,062에서 점수 변동 없음) · 3위 <b>MTD</b> 9,463(<b>+12,334</b>) · '
          '4위 <b>Lena Filyanova</b> 7,352 · 5위 <b>shizuka</b> 3,966 · 6위 <b>Kei</b> 2,728 · 7위 けっけ 2,080 · 8위 조성호 1,938 · '
          '9위 <b>Yıldız</b> 1,683 · 10위 <b>sumaiya mahdia</b> 905 (마감 12-20 19:00 · 리더보드 표시 <b>14시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · '
          '오늘의 퀘스트 2종 완료(50 XP 50/50 · 레슨 5개 90% 이상 5/5 · 콤보 보너스 5/15). '
          '다음 시작점은 <b>체스 섹션 7 유닛 43 「퀸과 나이트 메이트」</b> 점프 링크(코스 맵에 「유닛 43(으)로 건너뜁니다」 링크 확인 · 예상 경로 <code>/lesson/unit/196/test</code>) · '
          '영어는 <b>유닛 180 스토리</b> 노드. 리더보드 <code>downloads/duolingo/2026-12-20/리더보드_0400.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 03:30 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-20 03:30 정기 회차</b>')

# 9) 듀오링고 탭 머리·설명
rep('<div class="head-note">2위 · 21,547 XP 🦉</div>', '<div class="head-note">2위 · 21,797 XP 🦉</div>')
rep('현재 <b>2위 21,547 XP</b>(1위 Margo Bog 32,062와 <b>-10,515</b>, 3위 MTD 9,463와 <b>+12,084</b>)',
    '현재 <b>2위 21,797 XP</b>(1위 Margo Bog 32,062와 <b>-10,265</b>, 3위 MTD 9,463와 <b>+12,334</b>)')

# 10) 리더보드 표
rep('''              <div class="bar"><i style="width:67%"></i></div>
            </div>
            <div class="xp">21,547<small>XP</small></div>''', '''              <div class="bar"><i style="width:68%"></i></div>
            </div>
            <div class="xp">21,797<small>XP</small></div>''')

# 11) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 21,547 XP!</span>', '<span class="t">🦉 토너먼트 2위 · 21,797 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 21,547 XP · 1위와 -10,515</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 21,797 XP · 1위와 -10,265</span>')

# 12) 탭 타이머
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 21,547 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 21,797 XP</div>')

# 13) 올빼미 대사
rep("'토너먼트 2위 21,547 XP · 1위와 10,515 차 🦉'", "'토너먼트 2위 21,797 XP · 1위와 10,265 차 🦉'")

# 14) 스트릭 캡션
rep('<div class="cap">연속 스트릭 · 12-20 03:54 확인</div>', '<div class="cap">연속 스트릭 · 12-20 04:24 확인</div>')

# 15) 점검 요약 하단 현재 상태 줄
rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(15시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 38</b> 점프 링크(코스 맵에 「유닛 38(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/191/test</code>, 유닛 33~37 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 마감 <b>12-20 19:00</b>(14시간 남음 · 상위 10위 준결승) · <b>다음은 체스 섹션 7 유닛 43</b> 점프 링크(코스 맵에 「유닛 43(으)로 건너뜁니다」 링크 · 예상 경로 <code>/lesson/unit/196/test</code>, 유닛 38~42 잠금 해제) · 영어는 <b>유닛 180 스토리</b> 노드</p>')

# 16) 하단 요약
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 21,547 XP · 826일 · 12-20 03:54 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 21,797 XP · 826일 · 12-20 04:24 기준</p>')

# 17) 셋톡 요약 최신 줄
rep('<li><b>@꿍이</b> — <b>12-20 03:54 확인 토너먼트 2위 21,547 XP</b>(03:30 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP — 섹션 7 유닛 33~37 잠금 해제) · 1위 Margo Bog 32,062(<b>-10,515</b>) · 3위 MTD 9,463(<b>+12,084</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 38 점프 링크</li>',
    '<li><b>@꿍이</b> — <b>12-20 04:24 확인 토너먼트 2위 21,797 XP</b>(04:00 정기 회차 체스 무료 점프 테스트 5회 통과 +250 XP — 섹션 7 유닛 38~42 잠금 해제) · 1위 Margo Bog 32,062(<b>-10,265</b>) · 3위 MTD 9,463(<b>+12,334</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · 다음은 체스 섹션 7 유닛 43 점프 링크</li>')

# 18) STATUS_VER
rep("var STATUS_VER = '20261220_0354';", "var STATUS_VER = '20261220_0424';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('21,797:', s.count('21,797'), '| 21,547:', s.count('21,547'))
print('-10,265:', s.count('-10,265'), '| +12,334:', s.count('+12,334'), '| -10,515:', s.count('-10,515'))
print('32,062:', s.count('32,062'))
print('826일:', s.count('826일'))
print('리더보드_0400:', s.count('리더보드_0400'))
print('/lesson/unit/195/test:', s.count('/lesson/unit/195/test'))
print('width:68%:', s.count('width:68%'))
print('04:24:', s.count('04:24'), '| 03:54:', s.count('03:54'))
