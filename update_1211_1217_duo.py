#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-17 12:00 듀오링고 정기 회차 (12:11 리더보드 확인)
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
rep('<span class="chip p"><i></i>토너먼트 2위 · 8,224 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 8,289 XP</span>')

# 2) 대표 카드
rep('<div class="m">12-17 09:38 확인 <b>토너먼트 2위</b> · 8,224 XP<br>1위 Margo Bog 17,742(<b>-9,518</b>) · 3위 MTD 3,608(<b>+4,616</b>) · 하트 4/5 · 보석 462 · 823일</div>',
    '<div class="m">12-17 12:11 확인 <b>토너먼트 2위</b> · 8,289 XP<br>1위 Margo Bog 17,742(<b>-9,453</b>) · 3위 MTD 3,608(<b>+4,681</b>) · 하트 4/5 · 보석 462 · 823일</div>')

# 3) 오늘의 핵심
new_core = ('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 12:11 확인 <b>토너먼트 2위 · 8,289 XP</b>'
            '(09:38 8,224 → <b>+65</b> · 12시 회차는 영어 점프 테스트 진행 중 <b>웹 로딩 정지</b>가 두 번 나 17문항 중 15문항까지 가고도 유닛 완주에 실패 — '
            'XP는 퀘스트·콤보 보상 65만) · 1위와 <b>-9,453</b> · 3위와 <b>+4,681</b>예요. '
            '1위 Margo Bog 17,742와 3위 MTD 3,608은 변동이 없고, 10위 Jenny He가 241 → 482로 올라왔어요. '
            '목표는 <b>2위·상위 10위 준결승 사수</b>예요. <b>12-20 19:00 마감까지 3일</b> · '
            '점프는 <b>다음 15시 회차에 섹션 8 유닛 60</b>부터 다시 시작해요. '
            '<b>823일 연속</b> · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b>.</p>')
s2, n = re.subn(r'<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b>.*?</p>', new_core, s, count=1, flags=re.S)
if n == 1:
    s = s2
else:
    miss.append('오늘의 핵심 문단')

# 4) kv 칩
rep('<span>토너먼트 2위 · 8,224 XP</span>', '<span>토너먼트 2위 · 8,289 XP</span>')
rep('<span>하트 4/5 · 12-20 마감</span>', '<span>하트 4/5 · 12-20 마감</span>')

# 5) 오늘의 점검 요약 머리
rep('<small>12.17 09:38 · 토너먼트 2위 8,224 XP · 823일 · 하트 4/5</small>',
    '<small>12.17 12:11 · 토너먼트 2위 8,289 XP · 823일 · 하트 4/5</small>')

# 6) 점검 요약 듀오링고 섹션
rep('<h3><span class="n">4</span>듀오링고<small>09:38 확인 · 8,224 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>12:11 확인 · 8,289 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>8,224 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>8,289 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,742(<b>-9,518</b>) · 3위 MTD 3,608(<b>+4,616</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 17,742(<b>-9,453</b>) · 3위 MTD 3,608(<b>+4,681</b>) · 4위 Lena Filyanova 3,265 · 5위 shizuka 2,840</p>')

# 12:00 회차 줄 추가 (09:00 회차 줄 앞)
new_row = ('            <p class="chk-li"><span class="mu">12:00 회차: 영어 점프 테스트 <b>미완주</b> — 섹션 8 유닛 60 점프(<code>/lesson/unit/886/test</code>)를 17문항 중 <b>15문항</b>까지 정답으로 진행했지만 '
           '문항 전환 「계속하기」가 <b>로딩 스피너로 멈추는 웹 장애</b>가 두 번(1차 <code>/885/test</code> 15문항째 · 재시도 15문항째) 발생해 새로고침하며 유닛 잠금 해제를 마치지 못했어요(XP 0) · '
           '<b>무료 2배 XP 부스트 없음</b> · 토너먼트 2위 8,289 XP(+65 = 퀘스트·콤보 보상만) · 보석 462 그대로(결제 0) · 하트 4/5 그대로 · 823일 · '
           '10위 Jenny He 241→482 · 퀘스트 3종 50/50·4/4·20/20 완료 · 다음 후보 섹션 8 유닛 60 재도전</span></p>\n'
           '            <p class="chk-li"><span class="mu">09:00 회차')
rep('            <p class="chk-li"><span class="mu">09:00 회차', new_row)

rep('<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승) · <b>다음 12시 회차는 섹션 8 유닛 60 점프</b> 이어서 진행</p>',
    '<p class="chk-li"><b>823일</b> 연속 · 보석 <b>462</b>(결제 0) · 하트 <b>4/5</b> · 마감 <b>12-20 19:00</b>(3일 남음 · 상위 10위 준결승) · <b>다음 15시 회차는 섹션 8 유닛 60 점프 재도전</b></p>')

# 7) 우편함 말풍선·방 설명
rep('<span class="t">🦉 토너먼트 2위 · 8,224 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 8,289 XP!</span>')
rep('<span class="desc">823일 연속 · 토너먼트 2위 8,224 XP · 1위와 -9,518</span>',
    '<span class="desc">823일 연속 · 토너먼트 2위 8,289 XP · 1위와 -9,453</span>')

# 8) 듀오링고 탭 머리
rep('<div class="cap">연속 스트릭 · 12-17 09:38 확인</div>',
    '<div class="cap">연속 스트릭 · 12-17 12:11 확인</div>')

# 9) 토너먼트 카드 설명·표
rep('<div class="head-note">2위 · 8,224 XP 🦉</div>', '<div class="head-note">2위 · 8,289 XP 🦉</div>')
rep('현재 <b>2위 8,224 XP</b>(1위 Margo Bog 17,742와 <b>-9,518</b>, 3위 MTD 3,608와 <b>+4,616</b>)',
    '현재 <b>2위 8,289 XP</b>(1위 Margo Bog 17,742와 <b>-9,453</b>, 3위 MTD 3,608와 <b>+4,681</b>)')

# 표 2위(다율)
rep('''              <div class="nm">다율</div>
              <div class="bar"><i style="width:46%"></i></div>
            </div>
            <div class="xp">8,224<small>XP</small></div>''',
    '''              <div class="nm">다율</div>
              <div class="bar"><i style="width:47%"></i></div>
            </div>
            <div class="xp">8,289<small>XP</small></div>''')

# 10) 하단 foot
rep('<p class="foot">무료 계정 · 하트 4/5 · 보석 462개 · 토너먼트 2위 8,224 XP · 12-17 09:38 기준</p>',
    '<p class="foot">무료 계정 · 하트 4/5 · 보석 462개 · 토너먼트 2위 8,289 XP · 12-17 12:11 기준</p>')

# 11) 카운트다운 카드
rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 8,224 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 8,289 XP</div>')

# 12) 올빼미 대사
rep("'토너먼트 2위 8,224 XP · 1위와 9,518 차 🦉'",
    "'토너먼트 2위 8,289 XP · 1위와 9,453 차 🦉'")

# 13) 12:00 회차 상세 노트 (09:00 노트 앞에 삽입)
detail = ('        <p class="note">🆕 <b>12-17 12:00 정기 회차</b>(12:01~12:11 리더보드 확인) — 상점·퀘스트에 <b>무료 2배 XP 부스트는 없었어요</b>. '
          '<b>섹션 8 유닛 60 점프 테스트</b>(<code>/lesson/unit/885/test</code> → 두 번째 시도는 <code>/lesson/unit/886/test</code>)를 <b>보석 0개</b>로 시작해 '
          '1차는 <b>17문항 중 15문항</b>까지 정답으로 풀었지만(결정적·총알·발자국·단서·유죄·정의 문항), 15문항째 「계속하기」가 <b>로딩 스피너로 멈춘</b> 웹 장애로 새로고침했고, '
          '다시 시작한 점프 테스트도 <b>또 15문항째</b> 같은 곳에서 멈춰 <b>유닛 60 잠금 해제를 마치지 못했어요</b>(두 시도 모두 <b>XP 0</b> · 하트 차감 없음 4/5). '
          '정답 확인분: «결정적인»=<b>crucial</b> · «총알»=<b>bullet</b> · «발자국»=<b>footprints</b> · «몇 명의 형사가 이 사건을 수사하고 있습니까?»=<b>How many detectives are working on the case?</b> · '
          '«저게 발자국이야?»=<b>Are those footprints?</b> · «그 증거는 그녀가 유죄임을 입증하므로 결정적이다»=<b>This evidence is crucial as it proves that she&#39;s guilty.</b> · '
          '«이 경우 정의를 기대하는 것이 합리적인가?»=<b>Is it reasonable to expect justice in this case?</b> · «그는 그냥 진실에서 우리 시선을 돌리고 있을 뿐이야»=<b>He is just distracting us from the truth.</b> · '
          '«우리는 정의를 위해 계속 싸울 거야»=<b>We will keep fighting for justice.</b> · «증거로 볼 때 그는 유죄라고 생각해»=<b>Based on the evidence, I think he is guilty.</b> — '
          '오답이었던 것: «그녀는 집에 경보 장치가 있었던 걸 눈치채지 못했나 봐»(정답 <b>She must not have realized the house had an alarm.</b> · noticed/alarm in the house 오답) · '
          '«하이힐만이 그런 발자국을 남길 수 있어»(정답 <b>Only high heels could leave a footprint like that.</b>) · «경찰의 주의를 돌리려고 정원사를 탓했을 거야»(주어 <b>She</b> — You로 적어 오답). '
          '12:11 리더보드 확인 결과 <b>2위 8,289 XP</b>(09:38 8,224 → <b>+65</b> · 점프 XP 없이 <b>퀘스트·콤보 보상만</b>) · '
          '1위 <b>Margo Bog минхоша and Lixx</b> 17,742(<b>-9,453</b> · 06:54 이후 변동 없음) · 3위 <b>MTD</b> 3,608(<b>+4,681</b>) · 4위 <b>Lena Filyanova</b> 3,265 · 5위 <b>shizuka</b> 2,840 · '
          '6위 <b>けっけ</b> 1,560 · 7위 조성호 1,361 · 8위 Yıldız 705 · 9위 Kei 532 · <b>10위 Jenny He 482</b>(241 → 482 상승) · 11위 sumaiya mahdia 445 · 12위 Janice 157 · 13위 Sneha Dey 150 · 14위 naorion 138 · '
          '15위 cuevas 119(마감 12-20 19:00 · <b>3일</b> 남음 · 상위 10위 준결승 · 리더보드에 「준결승」 구분선 표시). '
          '오늘의 퀘스트 3종은 모두 완료(50 XP 50/50 · 레슨 4개 4/4 · 콤보 20/20). <b>823일 연속 스트릭</b> · <b>보석 462</b>(결제 0 · 시작 462 그대로) · 하트 <b>4/5</b>(차감 없음). '
          '일본어 코스 복귀는 <code>/courses</code>에서 일본어 카드를 눌렀으나 <code>/enroll/ja/ko</code> 화면이 로딩에서 멈춰 확인하지 못했어요(영어 경로 화면 유지). '
          '다음 후보: <b>섹션 8 유닛 60 점프 재도전</b>(<code>/lesson/unit/886/test</code> · 15문항째 로딩 정지 주의). '
          '리더보드 <code>downloads/duolingo/2026-12-17/리더보드_1200.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-17 09:00 정기 회차</b>', detail + '        <p class="note">🆕 <b>12-17 09:00 정기 회차</b>')

# 14) 셋톡 듀오링고방 요약
rep('<small>2026-12-17 09:38 기준 · @꿍이 최신</small>', '<small>2026-12-17 12:11 기준 · @꿍이 최신</small>')
new_li = ('            <li><b>@꿍이</b> — <b>12-17 12:11 확인 토너먼트 2위 8,289 XP</b>(12:00 회차 영어 점프 미완주 · 15문항째 로딩 정지 2회 · XP +65는 퀘스트 보상) · '
          '1위 17,742(<b>-9,453</b>) · 3위 3,608(<b>+4,681</b>) · 보석 <b>462</b> · 하트 <b>4/5</b> · <b>823일</b> · 다음 15시 회차 유닛 60 재도전</li>\n')
rep('            <li><b>@꿍이</b> — <b>12-17 09:38 확인 토너먼트 2위 8,224 XP</b>', new_li + '            <li><b>@꿍이</b> — <b>12-17 09:38 확인 토너먼트 2위 8,224 XP</b>')

# 15) STATUS_VER
rep("var STATUS_VER = '20261217_0938';", "var STATUS_VER = '20261217_1211';")

io.open(P, 'w', encoding='utf-8').write(s)
print('miss:', len(miss))
for m in miss:
    print(' MISS ->', m)
print('STATUS_VER:', re.search(r"var STATUS_VER = '[^']*'", s).group(0))
print('8,289 count:', s.count('8,289'), '| 9,453:', s.count('9,453'), '| 4,681:', s.count('4,681'))
print('8,224 left:', s.count('8,224'), '| 9,518 left:', s.count('9,518'), '| 4,616 left:', s.count('4,616'))
