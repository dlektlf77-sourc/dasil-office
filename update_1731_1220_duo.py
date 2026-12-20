#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 다실 오피스 동기화 — 2026-12-20 17:07 회차(스페인어 무료 점프 테스트 5회 시도: 유닛 10~13 통과·유닛 14 실패 · 26,346 XP · 17:31 리더보드)
import io
import re

P = 'index.html'
s = io.open(P, encoding='utf-8').read()
orig = s
miss = []


def rep(old, new, count=1):
    global s
    if s.count(old) < count:
        miss.append('REP:' + old[:90])
        return False
    s = s.replace(old, new, count)
    return True


# ════════════════════════════════════════════════════════════
# 1) 헤더 칩 · 대표 카드 · 오늘의 핵심
# ════════════════════════════════════════════════════════════
rep('<span class="chip p"><i></i>토너먼트 2위 · 26,146 XP</span>',
    '<span class="chip p"><i></i>토너먼트 2위 · 26,346 XP</span>')

rep('<div class="m">12-20 17:04 확인 <b>토너먼트 2위</b> · 26,146 XP<br>1위 Margo Bog 32,071(<b>-5,925</b>) · 3위 MTD 9,463(<b>+16,683</b>) · 하트 5/5 · 보석 777 · 826일</div>',
    '<div class="m">12-20 17:31 확인 <b>토너먼트 2위</b> · 26,346 XP<br>1위 Margo Bog 32,071(<b>-5,725</b>) · 3위 MTD 9,751(<b>+16,595</b>) · 하트 5/5 · 보석 777 · 826일</div>')

rep('<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 17:04 확인 <b>토너먼트 2위 · 26,146 XP</b>(25,886 → <b>+260</b> = 16:37 회차 스페인어 코스 무료 점프 테스트 5회 +50 × 5 포함) · 1위와 <b>-5,925</b> · 3위와 <b>+16,683</b>예요. 1위 Margo Bog 32,071 · 3위 MTD 9,463 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. 목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> 보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 스페인어 점수 <b>34</b>. 스페인어 <b>섹션 4 유닛 5~9 점프 테스트</b>를 통과해 <b>섹션 4 유닛 5~9 잠금 해제</b>예요. 다음 시작점은 <b>스페인어 섹션 4 유닛 9 「자원봉사에 참여하기」</b> Lesson 1(활성)이고 <b>유닛 10 「소지품 찾기」 점프 링크</b>와 <b>섹션 5 점프</b>도 열려 있어요.</p>',
    '<p class="sub" style="margin-top:8px">🦉 <b>오늘의 핵심</b> · 17:31 확인 <b>토너먼트 2위 · 26,346 XP</b>(26,146 → <b>+200</b> = 17:07 회차 스페인어 코스 무료 점프 테스트 4회 통과 +50 × 4) · 1위와 <b>-5,725</b> · 3위와 <b>+16,595</b>예요. 1위 Margo Bog 32,071 · 3위 MTD 9,751 · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966예요. 목표는 <b>2위·상위 10위 결승 사수</b>예요. <b>12-20 19:00 마감까지 1시간</b> · 무료·보석 <b>2배 XP 부스트는 웹 상점에 없어</b> 보석은 <b>777개</b>(0 소모)예요. <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 스페인어 점수 <b>36</b>. 스페인어 <b>섹션 4 유닛 10~13 점프 테스트</b>를 통과해 <b>섹션 4 유닛 10~13 잠금 해제</b>(유닛 14 점프는 오답 5회로 테스트 종료·재시도 가능)예요. 다음 시작점은 <b>스페인어 섹션 4 유닛 14 「행사에서 어울리기」</b>이고 <b>유닛 14 점프 링크</b>·<b>유닛 15 점프 링크</b>·<b>섹션 5 점프</b>도 열려 있어요.</p>')

# 오늘 정리된 것 줄(위버스 줄 안)
rep('듀오링고 <b>2위 추격</b>(26,146 XP · 826일) · 스페인어 코스 섹션 4 유닛 5~9 잠금 해제',
    '듀오링고 <b>2위 추격</b>(26,346 XP · 826일) · 스페인어 코스 섹션 4 유닛 10~13 잠금 해제')

rep('          <span>토너먼트 2위 · 26,146 XP</span>', '          <span>토너먼트 2위 · 26,346 XP</span>')

# ════════════════════════════════════════════════════════════
# 2) 오늘의 점검 요약
# ════════════════════════════════════════════════════════════
rep('<small>12.20 17:04 갱신 · 토너먼트 2위 26,146 XP · 826일 · 하트 5/5</small>',
    '<small>12.20 17:31 갱신 · 토너먼트 2위 26,346 XP · 826일 · 하트 5/5</small>')

rep('<h3><span class="n">4</span>듀오링고<small>17:04 확인 · 26,146 XP</small></h3>',
    '<h3><span class="n">4</span>듀오링고<small>17:31 확인 · 26,346 XP</small></h3>')
rep('<div class="chk-duo"><b>2위</b><span>26,146 XP</span></div>',
    '<div class="chk-duo"><b>2위</b><span>26,346 XP</span></div>')
rep('<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,071(<b>-5,925</b>) · 3위 MTD 9,463(<b>+16,683</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>',
    '<p class="chk-li"><b>다이아몬드 토너먼트 2위</b> · 1위 Margo Bog 32,071(<b>-5,725</b>) · 3위 MTD 9,751(<b>+16,595</b>) · 4위 Lena Filyanova 7,352 · 5위 shizuka 3,966</p>')

new_round = ('                        <p class="chk-li"><span class="mu">17:07 회차(17:09~17:29 학습 · 17:31 리더보드 확인): 스페인어 코스 무료 점프 테스트 '
             '<b>5회 시도 — 4회 통과·1회 실패</b>(보석 0 · +50 × 4 = +200 XP, 리더보드 +200 XP) — '
             '① <b>섹션 4 유닛 10 「소지품 찾기」</b>(<code>/lesson/unit/81/test</code> · 오답 2 · +50 XP) → <b>유닛 10 잠금 해제</b> '
             '② <b>섹션 4 유닛 11 「식료품 쇼핑하기」</b>(<code>/lesson/unit/82/test</code> · 오답 2 · +50 XP) → <b>유닛 11 잠금 해제</b> '
             '③ <b>섹션 4 유닛 12 「선물에 대해 이야기하기」</b>(<code>/lesson/unit/83/test</code> · 오답 3 · +50 XP) → <b>유닛 12 잠금 해제</b> '
             '④ <b>섹션 4 유닛 13 「현재시제로 "saber" 사용하기」</b>(<code>/lesson/unit/84/test</code> · 오답 4 · +50 XP) → <b>유닛 13 잠금 해제</b> '
             '⑤ <b>섹션 4 유닛 14 「행사에서 어울리기」</b>(<code>/lesson/unit/85/test</code> · 오답 5) → <b>테스트 종료·미잠금 해제</b>(유닛 14·15 점프 링크 유지·재시도 가능)'
             ' · 스페인어 점수 <b>34→36</b>. '
             '오답 16회(유닛 10에서 2 · 유닛 11에서 2 · 유닛 12에서 3 · 유닛 13에서 4 · 유닛 14에서 5). '
             '<code>/shop</code>·<code>/quests</code> 확인 결과 무료·보석 2배 XP 부스트가 없어 <b>보석 결제 0</b> · '
             '회차 시작·종료·리더보드 하트 <b>5/5</b> · '
             '일본어 코스(섹션 8 유닛 200) 복귀 · 45초 이상 대기 후 17:31 리더보드 확인 · <b>토너먼트 2위 26,346 XP</b>(26,146 → <b>+200</b>) · '
             '1위 Margo Bog 32,071(<b>-5,725</b>, 변동 없음) · 3위 MTD 9,751(<b>+16,595</b>) · '
             '4위 Lena Filyanova 7,352 · 5위 shizuka 3,966 · 6위 Kei 2,728 · 7위 けっけ 2,520 · 8위 조성호 2,004 · 9위 Yıldız 1,721 · '
             '10위 sumaiya mahdia 905 · 11위 Jenny He 851 · 12위 Sneha Dey 397 · 13위 Janice 366 · 14위 naorion 282 · 15위 cuevas 263 · '
             '보석 <b>777</b>(0 소모) · <b>826일 연속</b> · 하트 <b>5/5</b> · 영어 점수 128 · 스페인어 점수 <b>36</b> · 마감까지 <b>1시간</b> · '
             '다음은 <b>스페인어 섹션 4 유닛 14 「행사에서 어울리기」</b> 점프 재도전(또는 레슨 1) · <b>유닛 15 점프</b>·<b>섹션 5 점프</b> 열림'
             '<br>리더보드 <code>downloads/duolingo/2026-12-20/리더보드_1707.png</code></span></p>\n')
anchor_1637 = '                        <p class="chk-li"><span class="mu">16:37 회차('
if anchor_1637 in s:
    s = s.replace(anchor_1637, new_round + anchor_1637, 1)
else:
    miss.append('16:37 회차 줄 앵커')

rep('<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 스페인어 점수 <b>34</b> · 마감 <b>12-20 19:00</b>(1시간 남음 · 상위 10위 준결승) · <b>다음은 스페인어 섹션 4 유닛 9 「자원봉사에 참여하기」 레슨 1</b>(활성 · 섹션 4 잠금 해제 · 유닛 1~9 잠금 해제) · <b>유닛 10 「소지품 찾기」 점프 링크</b>·<b>섹션 5 점프</b> 열림 · 체스는 섹션 1~7뿐(섹션 8 없음 · 유닛 48까지), 영어는 <b>유닛 180 스토리</b> 노드</p>',
    '<p class="chk-li"><b>826일</b> 연속 · 보석 <b>777</b>(결제 0) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 스페인어 점수 <b>36</b> · 마감 <b>12-20 19:00</b>(1시간 남음 · 상위 10위 준결승) · <b>다음은 스페인어 섹션 4 유닛 14 「행사에서 어울리기」 점프 재도전</b>(또는 레슨 1 · 섹션 4 잠금 해제 · 유닛 1~13 잠금 해제) · <b>유닛 14·유닛 15 점프 링크</b>·<b>섹션 5 점프</b> 열림 · 체스는 섹션 1~7뿐(섹션 8 없음 · 유닛 48까지), 영어는 <b>유닛 180 스토리</b> 노드</p>')

rep('<p class="chk-foot">09:00 아침 점검 + 17:04 듀오링고 회차 갱신 기준',
    '<p class="chk-foot">09:00 아침 점검 + 17:31 듀오링고 회차 갱신 기준')

# ════════════════════════════════════════════════════════════
# 3) 우편함 말풍선 · 방 설명
# ════════════════════════════════════════════════════════════
rep('<span class="t">🦉 토너먼트 2위 · 26,146 XP!</span>',
    '<span class="t">🦉 토너먼트 2위 · 26,346 XP!</span>')
rep('<span class="desc">826일 연속 · 토너먼트 2위 26,146 XP · 1위와 -5,925</span>',
    '<span class="desc">826일 연속 · 토너먼트 2위 26,346 XP · 1위와 -5,725</span>')

# ════════════════════════════════════════════════════════════
# 4) 듀오링고 탭
# ════════════════════════════════════════════════════════════
rep('<div class="cap">연속 스트릭 · 12-20 17:04 확인</div>', '<div class="cap">연속 스트릭 · 12-20 17:31 확인</div>')
rep('<div class="head-note">2위 · 26,146 XP 🦉</div>', '<div class="head-note">2위 · 26,346 XP 🦉</div>')
rep('현재 <b>2위 26,146 XP</b>(1위 Margo Bog 32,071와 <b>-5,925</b>, 3위 MTD 9,463와 <b>+16,683</b>)',
    '현재 <b>2위 26,346 XP</b>(1위 Margo Bog 32,071와 <b>-5,725</b>, 3위 MTD 9,751와 <b>+16,595</b>)')
rep('''              <div class="bar"><i style="width:82%"></i></div>
            </div>
            <div class="xp">26,146<small>XP</small></div>''',
    '''              <div class="bar"><i style="width:82%"></i></div>
            </div>
            <div class="xp">26,346<small>XP</small></div>''')
rep('<div class="xp">9,463<small>XP</small></div>', '<div class="xp">9,751<small>XP</small></div>')
rep('<div class="xp">2,080<small>XP</small></div>', '<div class="xp">2,520<small>XP</small></div>')
rep('<div class="xp">1,938<small>XP</small></div>', '<div class="xp">2,004<small>XP</small></div>')
rep('<div class="xp">1,683<small>XP</small></div>', '<div class="xp">1,721<small>XP</small></div>')

detail = ('        <p class="note">🆕 <b>12-20 17:07 회차</b>(17:07~17:29 학습 · 17:31 리더보드 확인) — 일요일 오후 정기 회차예요. '
          '지난 16:37 회차에 스페인어 섹션 4 유닛 9까지 통과해 <b>유닛 10 「소지품 찾기」 점프 링크</b>가 열려 있었으므로 <b>유닛 10 점프 테스트</b>부터 시작했어요. '
          '<code>/shop</code>·<code>/quests</code> 확인 결과 웹 상점에 무료·보석 2배 XP 부스트는 없어 <b>보석 결제 0</b>. '
          '① <b>섹션 4 유닛 10 「소지품 찾기」 점프 테스트</b>(<code>/lesson/unit/81/test</code> · 오답 2 · +50 XP) → <b>유닛 10 잠금 해제</b> '
          '② <b>섹션 4 유닛 11 「식료품 쇼핑하기」 점프 테스트</b>(<code>/lesson/unit/82/test</code> · 오답 2 · +50 XP) → <b>유닛 11 잠금 해제</b> '
          '③ <b>섹션 4 유닛 12 「선물에 대해 이야기하기」 점프 테스트</b>(<code>/lesson/unit/83/test</code> · 오답 3 · +50 XP) → <b>유닛 12 잠금 해제</b> '
          '④ <b>섹션 4 유닛 13 「현재시제로 "saber" 사용하기」 점프 테스트</b>(<code>/lesson/unit/84/test</code> · 오답 4 · +50 XP) → <b>유닛 13 잠금 해제</b> '
          '⑤ <b>섹션 4 유닛 14 「행사에서 어울리기」 점프 테스트</b>(<code>/lesson/unit/85/test</code> · 오답 5) → <b>테스트 종료·미잠금 해제</b>(유닛 14·15 점프 링크 유지·나중에 재시도 가능). '
          '오답 16회 — '
          '유닛 10: «쓸기 전에 모든 것에 물을 뿌린다.»에 «Antes de barrer, rocía todo.»로 써서 정답 «Regamos todo antes de barrer.»와 불일치 · '
          '유닛 10: «네, 동물을 돌보는 것을 정말 좋아해요.»에 «Sí, me gusta mucho cuidar de los animales.»로 써서 정답 «Sí, me encanta cuidar a los animales.»와 불일치 · '
          '유닛 11: «¡Encontré mi bolso! Resulta que la ___ lo robó.»에 «secretaria»로 써서 정답 «bebé»와 불일치 · '
          '유닛 11: «급해, 일해야 해!»에 «Tengo prisa, ¡tengo que trabajar!»로 써서 정답 «¡Estoy apurado, tengo que trabajar!»와 불일치 · '
          '유닛 12: «양념»에 «condimento»로 써서 정답 «el aderezo»와 불일치 · '
          '유닛 12: «그것들을 거기에 두었어.»에 «Los dejé allí.»로 써서 정답 «Las dejé ahí.»와 불일치 · '
          '유닛 12: «음, 짜네.»에 «Mmm, está salado.»로 써서 정답 «Pues, está salado.»와 불일치 · '
          '유닛 13: «¡Está completamente agotada! De verdad, ___ cansada.»에 «no está»로 써서 정답 «está muy»와 불일치 · '
          '유닛 13: «그것은 그다지 명확하지 않다.»에 «No está muy claro.»로 써서 정답 «Eso no es muy claro.»와 불일치 · '
          '유닛 13: «그 작가를 몰라요.»에 «No conozco a ese escritor.»로 써서 정답 «No conozco a esa autora.»와 불일치 · '
          '유닛 13: «우리에게 끔찍한 선물을 사 줬다.»에 «Nos compró un regalo horrible.»로 써서 정답 «A nosotras nos compraron regalos espantosos.»와 불일치 · '
          '유닛 14: «그리고 물을 넣을까요?»에 «¿Y añado el agua?»로 써서 정답 «¿Y agregamos agua?»와 불일치 · '
          '유닛 14: «이봐, 그 사람들 그거 알아?»에 «Oye, ¿ellos saben eso?»로 써서 정답 «Oye, ¿ellos lo saben?»와 불일치 · '
          '유닛 14: «꿀»에 «la miel»로 써서 정답 «miel»과 불일치 · '
          '유닛 14: «덜 익었어, 역겨워!»에 «Está crudo, ¡qué asco!»로 써서 정답 «No está cocida, ¡qué asco!»와 불일치 · '
          '유닛 14: «나는 절대로 버터를 넣지 않는다.»에 «Nunca agrego mantequilla.»로 써서 정답 «Yo nunca pongo mantequilla.»와 불일치. '
          '스페인어 점수 <b>34 → 36</b>. 회차 시작·종료·리더보드 화면 모두 <b>하트 5/5</b>예요. '
          '<code>/courses</code>에서 <b>일본어 코스(섹션 8 유닛 200)</b>로 복귀했고, 45초 이상 대기한 뒤 17:31 리더보드 확인 결과 '
          '<b>2위 26,346 XP</b>(26,146 → <b>+200</b> = 점프 4회 × +50) · 1위 <b>Margo Bog минхоша and Lixx</b> 32,071(<b>-5,725</b> · 변동 없음) · 3위 <b>MTD</b> 9,751(<b>+16,595</b>) · '
          '4위 <b>Lena Filyanova</b> 7,352 · 5위 <b>shizuka</b> 3,966 · 6위 <b>Kei</b> 2,728 · 7위 けっけ 2,520 · 8위 조성호 2,004 · 9위 <b>Yıldız</b> 1,721 · 10위 <b>sumaiya mahdia</b> 905 · '
          '11위 <b>Jenny He</b> 851 · 12위 <b>Sneha Dey</b> 397 · 13위 Janice 366 · 14위 naorion 282 · 15위 cuevas 263 '
          '(마감 12-20 19:00 · 리더보드 표시 <b>1시간</b> 남음 · 상위 10위 준결승). '
          '<b>826일 연속</b> · <b>보석 777</b>(0 소모) · 하트 <b>5/5</b> · 영어 점수 <b>128</b> · 스페인어 점수 <b>36</b>. '
          '다음 시작점은 <b>스페인어 섹션 4 유닛 14 「행사에서 어울리기」</b> — 유닛 14 점프 링크(재시도 가능)·<b>유닛 15 「주거 조건 평가하기」 점프 링크</b>·<b>섹션 5 점프 링크</b> 열려 있어요 · '
          '일본어는 섹션 8 유닛 200, 영어는 유닛 180 스토리 노드, 체스는 섹션 7 유닛 48. '
          '리더보드 <code>downloads/duolingo/2026-12-20/리더보드_1707.png</code>.</p>\n')
rep('        <p class="note">🆕 <b>12-20 16:37 회차</b>', detail + '        <p class="note">🆕 <b>12-20 16:37 회차</b>')

rep('<div class="tm" style="font-size:12px">토너먼트 2위 · 26,146 XP</div>',
    '<div class="tm" style="font-size:12px">토너먼트 2위 · 26,346 XP</div>')
rep('<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 26,146 XP · 826일 · 12-20 17:04 기준</p>',
    '<p class="foot">무료 계정 · 하트 5/5 · 보석 777개 · 토너먼트 2위 26,346 XP · 826일 · 12-20 17:31 기준</p>')

# ════════════════════════════════════════════════════════════
# 5) 셋톡 요약 · 올빼미 대사
# ════════════════════════════════════════════════════════════
sektok_new = ('            <li><b>@꿍이</b> — <b>12-20 17:31 확인 토너먼트 2위 26,346 XP</b>'
              '(17:07 회차 스페인어 코스 무료 점프 테스트 4회 통과 +50 × 4 = +200 XP — 섹션 4 유닛 10~13 잠금 해제 · 유닛 14는 오답 5회로 종료) · '
              '1위 Margo Bog 32,071(<b>-5,725</b>) · 3위 MTD 9,751(<b>+16,595</b>) · 보석 <b>777</b>(0 소모) · 하트 <b>5/5</b> · <b>826일</b> · '
              '스페인어 점수 36 · 다음은 유닛 14 점프 재도전 · 유닛 15·섹션 5 점프 열림</li>\n')
old_sektok = '            <li><b>@꿍이</b> — <b>12-20 17:04 확인 토너먼트 2위 26,146 XP</b>'
if old_sektok in s:
    s = s.replace(old_sektok, sektok_new + old_sektok, 1)
else:
    miss.append('셋톡 17:04 줄')

rep('<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-20 17:04 기준 · @꿍이 최신</small></div>',
    '<div class="st-sum-head"><span>🦉 셋톡 듀오링고방 최근 요약</span><small>2026-12-20 17:31 기준 · @꿍이 최신</small></div>')

rep("'토너먼트 2위 26,146 XP · 1위와 5,925 차 🦉'", "'토너먼트 2위 26,346 XP · 1위와 5,725 차 🦉'")

# ════════════════════════════════════════════════════════════
# 6) STATUS_VER
# ════════════════════════════════════════════════════════════
rep("var STATUS_VER = '20261220_1704';", "var STATUS_VER = '20261220_1731';")

io.open(P, 'w', encoding='utf-8').write(s)
print('changed:', orig != s, len(orig), '->', len(s))
print('MISS:', len(miss))
for m in miss:
    print('  ', m)

m2 = re.search(r"var STATUS_VER = '[^']*'", s)
print('STATUS_VER:', m2.group(0) if m2 else 'NOT FOUND')
print('26,346:', s.count('26,346'), '| 26,146:', s.count('26,146'))
print('-5,725:', s.count('-5,725'), '| +16,595:', s.count('+16,595'), '| -5,925:', s.count('-5,925'), '| +16,683:', s.count('+16,683'))
print('17:31:', s.count('17:31'), '| 17:04:', s.count('17:04'))
print('리더보드_1707:', s.count('리더보드_1707'))
