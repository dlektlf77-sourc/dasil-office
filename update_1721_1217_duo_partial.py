#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 17시 정기 회차: 유닛 74~77 점프 4회 완주 후 유닛 78 도중 크레딧 소진(리더보드 미확인)
import io, re

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
miss = []

def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        miss.append(old[:80]); return False
    s = s.replace(old, new, count); return True

# 1) 점검 요약에 17:00 회차 줄 추가 (16:00 줄 앞)
new_row = ('            <p class="chk-li"><span class="mu">17:00 회차: 영어 점프 테스트 <b>4회 완주</b> — '
           '섹션 8 <b>유닛 74·75·76·77</b> 구간 점프(<code>/899</code>·<code>/900</code>·<code>/901</code>·<code>/902/test</code>)로 각 50 XP 표시. '
           '이어서 <b>유닛 78</b>(<code>/903/test</code>) 문항 도중 <b>크레딧 소진</b>으로 회차 중단 — '
           '<b>리더보드 반영은 미확인</b>(마지막 확인 16:29 <b>8,854 XP</b>) · 보석 462 그대로 · 하트 5/5 · 823일</span></p>\n'
           '            <p class="chk-li"><span class="mu">16:00 회차')
rep('            <p class="chk-li"><span class="mu">16:00 회차', new_row)

# 2) 오늘의 핵심 다음 회차 문구
rep('다음 17시 회차는 <b>섹션 8 유닛 73 구간 점프</b>부터 이어가요.',
    '17시 회차는 <b>유닛 74~77 점프 4회</b>까지 마치고 <b>유닛 78 도중 크레딧 소진</b>으로 멈췄어요(리더보드 미확인). 다음 18시 회차는 <b>섹션 8 유닛 78 구간 점프</b>부터 이어가요.')

# 3) 요약 하단 통계 줄
rep('<b>다음 18시 회차는 섹션 8 유닛 68·69 점프</b>', '<b>다음 18시 회차는 섹션 8 유닛 78 점프</b>')  # no-op guard
rep('<b>다음 17시 회차는 섹션 8 유닛 73 구간 점프</b>', '<b>다음 18시 회차는 섹션 8 유닛 78 구간 점프</b>')

# 4) 듀오링고 탭 상세 노트
detail = ('        <p class="note">🆕 <b>12-17 17:00 정기 회차</b>(17:02~17:21) — 상점·퀘스트에 무료 2배 XP 부스트 없음 확인(보석 0소모). '
          '영어 코스 <b>점프 테스트 4회 완주</b>: 섹션 8 <b>유닛 74</b>(<code>/lesson/unit/899/test</code>) · <b>유닛 75</b>(<code>/900/test</code>) · '
          '<b>유닛 76</b>(<code>/901/test</code>) · <b>유닛 77</b>(<code>/902/test</code>) — 회차마다 50 XP 표시. 이어서 <b>유닛 78</b>(<code>/903/test</code>)을 '
          '진행하던 중 <b>사용 크레딧이 소진</b>되어 회차가 중단됐어요. <b>리더보드 확인·스크린샷·일본어 코스 복귀·오피스 수치 갱신은 못 했습니다</b> — '
          '표시된 수치는 16:29 확인값(<b>2위 8,854 XP</b> · 1위 17,742 <b>-8,888</b> · 3위 MTD 5,078 <b>+3,776</b>) 그대로예요. '
          '보석 <b>462</b> · 하트 <b>5/5</b> · <b>823일</b>. 다음 회차는 <b>섹션 8 유닛 78</b>(<code>/lesson/unit/903/test</code>)부터 이어가면 돼요.</p>\n')
rep('        <p class="note">🆕 <b>12-17 16:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 16:00 정기 회차</b>')

# 5) 셋톡 듀오링고방 요약
rep('다음 17시 회차 유닛 73 구간 점프</li>', '17시 회차 유닛 74~77 점프 4회 후 유닛 78 도중 크레딧 소진(리더보드 미확인) · 다음 18시 회차는 유닛 78 구간 점프</li>')

# 6) STATUS_VER
rep("var STATUS_VER = '20261217_1629';", "var STATUS_VER = '20261217_1721';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss: print(' MISS ->', m)
print(re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('17:00 회차 count:', s.count('17:00 회차'))
