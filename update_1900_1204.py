#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-04 19:00 저녁 현황 브리핑 반영 (다실 오피스)"""
import io, sys

PATH = "index.html"
with io.open(PATH, encoding="utf-8") as f:
    html = f.read()

orig = html
edits = []


def rep(old, new, count=1):
    edits.append((old, new, count))


# ── 헤더 스냅샷 · 버전 ─────────────────────────────────────────
rep('<div class="snap"><i></i>SNAPSHOT · 12.04 18:32</div>',
    '<div class="snap"><i></i>SNAPSHOT · 12.04 19:00</div>')
rep("var STATUS_VER = '20261204_1832';",
    "var STATUS_VER = '20261204_1900';")

# ── 오피스 히어로 칩 ──────────────────────────────────────────
rep('<span class="chip a"><i></i>오늘 카카오 10건 · 아누아 15:00</span>',
    '<span class="chip a"><i></i>오늘 발표 14건 전부 미당첨</span>')

# ── 브리핑 카드 기준 시각 ─────────────────────────────────────
rep('<div class="eyebrow">오늘 브리핑 · 12.04 FRI</div>\n          <div class="head-note">09:00 기준</div>',
    '<div class="eyebrow">오늘 브리핑 · 12.04 FRI</div>\n          <div class="head-note">19:00 기준</div>')

# ── 날씨 (18:53 관측) ─────────────────────────────────────────
rep("""            <div class="k">서울 방이동 날씨</div>
            <div class="v">2<small>℃</small></div>
            <div class="m">맑음 · 최고 10℃ · 최저 1℃ · 체감 6℃<br>강수확률 0% · 일몰 17:13</div>""",
    """            <div class="k">서울 방이동 날씨</div>
            <div class="v">7<small>℃</small></div>
            <div class="m">구름 조금 · 체감 6℃ · 일몰 17:13<br>최저 1℃ · 최고 10℃ · 강수확률 0%</div>""")

# ── 미세먼지 (18:00 송파구) ───────────────────────────────────
rep("""            <div class="k">미세먼지</div>
            <div class="v">보통</div>
            <div class="m">PM10 38 · PM2.5 26 µg/m³<br>08:00 송파구 측정 · 보통</div>""",
    """            <div class="k">미세먼지</div>
            <div class="v">보통</div>
            <div class="m">PM10 29 · PM2.5 21 µg/m³<br>18:00 송파구 측정 · 바깥 공기 괜찮아요</div>""")

# ── 지도 범례 · ROOM INDEX ────────────────────────────────────
rep('<span>5개 방 · 12.04 아침 기준</span>',
    '<span>5개 방 · 12.04 저녁 기준</span>')
rep('<span class="desc">카카오 92 · 네이버 30 · 무신사 20 확인</span>',
    '<span class="desc">카카오 96 · 네이버 35 · 무신사 20 확인</span>')
rep('<span class="desc">답변 완료 · 소비자원 검토중 · 신문고 접수</span>',
    '<span class="desc">조정 불성립 · 소비자원 검토중 · KB 이의제기</span>')

# ── 체험단 히어로 · 플랫폼 버튼 ───────────────────────────────
rep('<h2>체험단 <b>142건</b>을<br>플랫폼별로 나눠 뒀어요</h2>',
    '<h2>체험단 <b>151건</b>을<br>플랫폼별로 나눠 뒀어요</h2>')
rep('<span class="chip a"><i></i>카카오 92</span>',
    '<span class="chip a"><i></i>카카오 96</span>')
rep('<span class="chip g"><i></i>네이버 30</span>',
    '<span class="chip g"><i></i>네이버 35</span>')

rep("""          <span class="pv">92<small>건</small></span>
          <span class="pm">응모 14 · 선정중 17<br>미당첨 61 · 당첨 0</span>""",
    """          <span class="pv">96<small>건</small></span>
          <span class="pm">응모 18 · 선정중 5<br>미당첨 73 · 당첨 0</span>""")

rep("""          <span class="pv">30<small>건</small></span>
          <span class="pm">대기 12 · 당첨 1<br>미당첨 17</span>""",
    """          <span class="pv">35<small>건</small></span>
          <span class="pm">대기 12 · 당첨 1<br>미당첨 18</span>""")

# ── 오늘 발표 결과 카드 ───────────────────────────────────────
rep("""          <div class="eyebrow" style="color:#B37E7A">오늘 발표 · 12-04</div>
          <div class="head-note" style="color:#B37E7A">카카오 10건 미게시</div>
        </div>
        <p class="big">카카오 10건 · 네이버 아누아 15:00</p>
        <p class="sub">어제(12-03) 발표분은 모두 미당첨이었어요<br>오늘 카카오 10건은 아직 결과가 안 올라왔어요 · 네이버 아누아 15:00 · 무신사는 오늘 마감 1건</p>
        <div class="kv">
          <span>카카오는 알림톡으로</span>
          <span>낮 12시에 한 번 더 확인</span>
        </div>""",
    """          <div class="eyebrow" style="color:#B37E7A">오늘 발표 결과 · 12-04</div>
          <div class="head-note" style="color:#B37E7A">14건 전원 미당첨</div>
        </div>
        <p class="big">카카오 13건 · 네이버 아누아 1건</p>
        <p class="sub">카카오 13건 모두 미당첨 · 네이버 아누아도 미당첨<br>내일(12-05)은 카카오·네이버 발표 0건 · 다음은 12-07(월) 카카오 9건이에요</p>
        <div class="kv">
          <span>당첨 0 유지 · 96건 중 73건 미당첨</span>
          <span>무신사는 오늘 마감 1건</span>
        </div>""")

# ── 카카오 phead ─────────────────────────────────────────────
rep('<div class="head-note">누적 92건</div>',
    '<div class="head-note">누적 96건</div>')
rep('<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 92건 · 어제 3건 미당첨 · 오늘 10건 미게시 · 당첨 0 유지</p>',
    '<p class="crit">49,990원 미만 · 남성 타깃 제외 · 분홍 / 로즈골드 / 이니셜 D<br>누적 96건 · 오늘 13건 미당첨 · 응모 18 · 선정중 5 · 당첨 0 유지</p>')
rep("""            <div><b>14</b><span>응모중</span></div>
            <div><b>17</b><span>선정중</span></div>
            <div><b>61</b><span>미당첨</span></div>""",
    """            <div><b>18</b><span>응모중</span></div>
            <div><b>5</b><span>선정중</span></div>
            <div><b>73</b><span>미당첨</span></div>""")

# ── 카카오 최근 접수 노트 · 타임라인 ─────────────────────────
rep('<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.<br>오늘 카카오 10건은 아직 미게시예요 · 알림톡이 오면 바로 알려드릴게요.</p>',
    '<p class="note">4건 모두 5만 원 미만 · 발표일은 알림톡으로 확인해요.<br>11-30 접수분(퍼리키·마스마룰즈·러쉬·애프터블로우 외)은 12-07~12-09에 결과가 나와요.<br>오늘 13건은 전부 미당첨이었어요 · 다음 발표는 12-07(월) 9건이에요.</p>')

rep("""              <div class="c">카카오 10건 발표 대기<span>오늘 · 결과 아직 미게시 · 알림톡 확인</span></div>""",
    """              <div class="c">카카오 13건 모두 미당첨<span>오늘 발표 13건 전원 미당첨 · 당첨 0 유지</span></div>""")

rep("""              <div class="c">마스마룰즈 · 러쉬 · 애프터블로우 · 팩토리노멀 외<span>11-30 접수분 다수가 여기서 발표돼요</span></div>""",
    """              <div class="c">카카오 9건 · 팩토리노멀 헤어오일 · 마스마룰즈 · 애프터블로우<span>12-07(월) 9건 · 마크니 바바 · 테소리 · 힌스 · 웨하스 배터리 포함</span></div>""")

# ── 네이버 phead ─────────────────────────────────────────────
rep('<div class="head-note">누적 30건</div>',
    '<div class="head-note">누적 35건</div>')
rep('<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 고유 30건(화면 33개 중복 3행) · 오늘 신규 0건 · 이자녹스 3종 응모 가능 · 15:00 아누아 발표</p>',
    '<p class="crit">무료체험 0원 · 알림받기 + 찜 + 댓글 3종 미션<br>남성용 제외 · 고유 31건(화면 35행 중복 4) · 오늘 신규 0건 · 아누아 15:00 미당첨</p>')
rep("""            <div><b>12</b><span>발표 대기</span></div>
            <div><b>1</b><span>당첨</span></div>
            <div><b>17</b><span>미당첨</span></div>""",
    """            <div><b>12</b><span>발표 대기</span></div>
            <div><b>1</b><span>당첨</span></div>
            <div><b>18</b><span>미당첨</span></div>""")

# ── 네이버 닥터시드 후기 카드 ────────────────────────────────
rep('<div class="eyebrow" style="color:#B37E7A">후기 작성 · D-9</div>',
    '<div class="eyebrow" style="color:#B37E7A">후기 등록 완료 · 게시 유지</div>')
rep('<p class="sub">12-01 17:30 배송완료 · 인스타 등록 완료<br>12-13까지 네이버 스마트스토어 포토 리뷰만 남았어요</p>',
    '<p class="sub">스마트스토어 포토 리뷰 · 인스타 후기 등록 완료<br>12-13(일)까지 게시만 유지하면 돼요</p>')
rep('<p class="note">인스타 등록 완료 · <b>@dr.seed_official</b> 팔로우 + 공동작업자 태그 확인했어요.<br>네이버 사진 리뷰 3장+ · 100자+만 올리면 끝나요.</p>',
    '<p class="note">인스타 · 스마트스토어 모두 등록 완료 · <b>@dr.seed_official</b> 태그 확인했어요.<br>12-13 전에 지우지만 않으면 후기 미션은 끝이에요.</p>')

# ── 네이버 타임라인 ──────────────────────────────────────────
rep("""              <div class="c">아누아 다크스팟 세럼 마스크<span>오늘 15:00 발표 · 후기 12-13까지</span></div>""",
    """              <div class="c">아누아 다크스팟 세럼 마스크 미당첨<span>오늘 15:00 발표 · 네이버 오늘 발표는 이 1건</span></div>""")
rep("""              <div class="c">이스프렌 · 산다화 · 과일나라<span>10:00 · 12:00 · 17:00</span></div>""",
    """              <div class="c">이스프렌 · 산다화 · 과일나라 · 뮤에이 2건<span>10:00 · 12:00 · 17:00 · 뮤에이 11:00</span></div>""")

# ── 무신사 ───────────────────────────────────────────────────
rep('<p class="crit">49,900원 미만 · 여성 / 공용만 · 남성전용 제외<br>@꿍나 담당(09·12·19시) · 전체 333건 확인 · 웹 403(Cloudflare) 계속</p>',
    '<p class="crit">49,900원 미만 · 여성 / 공용만 · 남성전용 제외<br>@꿍나 담당(09·12·19시) · 12:01 새 건 0 · 19:00 확인 예정 · 웹 403 계속</p>')

# ── 위버스 ───────────────────────────────────────────────────
rep('<div class="head-note">12.04 09:00 확인</div>',
    '<div class="head-note">12.04 19:00 확인</div>')
rep('<p class="note">10분 감시 정상 · 12-04 08:50 점검도 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>',
    '<p class="note">10분 감시 정상(실패 0) · 19:00 점검도 4종 전 옵션 품절 · 재입고 시 즉시 결제 후 알려드려요.</p>')
rep("""            <div class="m">Blanket Blue 품절<br>12-04 23:59까지</div>""",
    """            <div class="m">품절 10종 · Blanket Blue 등<br>오늘 23:59 판매 종료</div>""")
rep('<div class="head-note" style="color:#B37E7A">오늘 12:00 라스트</div>',
    '<div class="head-note" style="color:#B37E7A">오늘 23:59 종료</div>')
rep('<p class="sub">행사는 오늘 12-04 23:59까지 · 라스트 세일은 오늘 12:00 시작<br>구매 가능 18종 · 품절 10종 유지 (Name Tag 등) · 12-04 09:00 확인</p>',
    '<p class="sub">행사는 오늘 12-04 23:59 종료 · 12:00 라스트 세일 추가 인하 없음<br>구매 가능 18종 · 품절 10종 유지 (Name Tag 등) · 19:00 확인</p>')

# ── 1372 ────────────────────────────────────────────────────
rep('<span class="chip">소비자원 피해구제 접수</span>',
    '<span class="chip">소비자원 검토중 · KB 이의제기</span>')
rep('<div class="head-note">12-03 15:06 답변 완료</div>',
    '<div class="head-note">12-04 19:00 점검 · 변동 없음</div>')
rep('<p class="note">1372는 답변이 끝나 소비자원 진행 상황만 확인해요.<br>@뮤즈가 08:00·16:00 점검을 이어가요 · 국민신문고 답변도 함께 봐요.</p>',
    '<p class="note">1372는 답변이 끝나 소비자원·국민신문고 진행 상황과 KB카드 이의제기 결과만 확인해요.<br>@뮤즈가 08:00·16:00 점검을 이어가요.</p>')

# 환불 진행 한눈에 카드 (국민신문고 카드 앞에 삽입)
rep("""      <div class="card">
        <div class="card-head">
          <div class="eyebrow">국민신문고 민원</div>""",
    """      <div class="card">
        <div class="card-head">
          <div class="eyebrow">환불 진행 한눈에</div>
          <div class="head-note">12-04 19:00 점검</div>
        </div>
        <div class="rows">
          <div class="row">
            <i class="dot"></i>
            <div class="body">
              <div class="t">1372 분쟁조정 <span class="tag n">불성립</span></div>
              <div class="s">12-03 15:06 답변 · 위버스 일본 법인 주장 · 환불 불가</div>
            </div>
            <div class="when">12-03</div>
          </div>
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">한국소비자원 피해구제 <span class="tag a">신청서 검토중</span></div>
              <div class="s">12-03 접수 · 담당자 배정까지 약 2.5~3개월</div>
            </div>
            <div class="when">대기</div>
          </div>
          <div class="row">
            <i class="dot a"></i>
            <div class="body">
              <div class="t">국민신문고 KCA 이용불편 민원</div>
              <div class="s">12-03 접수 · 답변 대기</div>
            </div>
            <div class="when">대기</div>
          </div>
          <div class="row">
            <i class="dot g"></i>
            <div class="body">
              <div class="t">KB국민카드 해외이의제기 <span class="tag g">1차 진행 중</span></div>
              <div class="s">12-04 10:00 상태 변동 · 1차 이의제기 단계 · 결과 나오면 알려드려요</div>
            </div>
            <div class="when">진행</div>
          </div>
        </div>
        <p class="note">네 갈래 모두 사이트·서면으로만 진행하고 전화는 걸지 않아요.<br>KB 이의제기는 카드사가 가맹점에 확인하는 단계로, 결과는 문자로 와요.</p>
      </div>

      <div class="card">
        <div class="card-head">
          <div class="eyebrow">국민신문고 민원</div>""")

# ── 셋톡 요약 ────────────────────────────────────────────────
rep("""            <li><b>루나 방 캐릭터</b> — 캐릭터 수정과 실제 사진을 요청해 뒀어요 · 반영되면 알려드릴게요</li>
            <li><b>닥터시드 후기</b> — 인스타 등록 완료 · <b>@dr.seed_official</b> 태그·팔로우 확인, 마감 <b>12-13(일)</b>, 네이버 스마트스토어 포토 리뷰만 남았어요</li>
            <li><b>18:00 듀오링고</b> — 유닛 125 스토리를 정확도 100%로 마쳐 <b>5,698 XP</b>(+28) · 1위 격차 +742 · 18:30 브라우저 종료</li>
            <li><b>브리핑 기준</b> — 오늘 09:00부터 <b>1:1 톡방</b>으로 · 루나 09·11·19시 / 꿍나 09·12·19시 / 뮤즈 09·16시</li>""",
    """            <li><b>@all 1:1 브리핑</b> — 각자 1:1 대화창 브리핑 갱신 확인 · <b>@루나 · @꿍나 · @뮤즈 · @꿍이</b> 모두 응답했어요</li>
            <li><b>@루나</b> — 닥터시드 인스타·스마트스토어 후기 조건 정리, 다실 님 등록 완료 확인(<b>12-13</b>까지 유지) · 네이버 모집 중 16건(내일 마감 5건)</li>
            <li><b>@꿍나</b> — 무신사 12:01 확인 새 건 0개 · 19:00 확인 예정</li>
            <li><b>@뮤즈</b> — 1372·소비자원·KB카드 1차 이의제기 진행 중 공유 · 듀오링고 영어 Unit 20 진행 중</li>
            <li><b>@꿍이</b> — 오전 카카오 4건 신청 완료 · 18시 듀오링고 <b>5,698 XP</b> · 19시 브리핑·오피스 반영</li>""")

# ── 우편함 캐릭터 대사 ───────────────────────────────────────
rep("""        '다실님, 12-04 아침 브리핑 올렸어요 🐰',
        '카카오 10건은 아직 미게시 · 아누아 15시예요!',""",
    """        '다실님, 12-04 저녁 브리핑 올렸어요 🐰',
        '카카오 13건 · 아누아 모두 미당첨이었어요',""")
rep("""        '어제는 모두 미당첨 · 오늘 10건은 아직 미게시예요',
        '카카오 92 · 네이버 30 · 무신사 20 🌸',""",
    """        '오늘 발표 14건 전부 미당첨 · 내일은 0건이에요',
        '카카오 96 · 네이버 35 · 무신사 20 🌸',""")
rep("'블프 라스트 세일은 오늘 12시예요!'",
    "'블프는 오늘 23:59에 끝나요!'")
rep("'1372는 답변 완료 · 소비자원 검토중이에요',",
    "'소비자원 검토중 · KB 이의제기도 진행 중이에요',")

# ── 우편함 시드 대화 ────────────────────────────────────────
rep("['kkungi', '다실님, 12-04 아침 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌려요', 0],",
    "['kkungi', '다실님, 12-04 저녁 브리핑 준비됐어요 🐰 오늘도 5개 파트 다 돌았어요', 0],")
rep("['ruby', '체험단 142건 정리 끝! 카카오 92 · 네이버 30 · 무신사 20이에요. 오늘 카카오 10건은 아직 미게시 · 아누아는 15시예요 🌸', 7],",
    "['ruby', '체험단 151건 정리 끝! 카카오 96 · 네이버 35 · 무신사 20이에요. 오늘 발표 14건은 전부 미당첨이었어요 🌸', 7],")
rep("['toomi', '키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프 라스트 세일은 오늘 12시예요 🧸', 47],",
    "['toomi', '키링 4종 전 옵션 품절이에요. 10분 감시 정상이고, 블프는 오늘 23:59에 끝나요 🧸', 47],")
rep("['heart', '1372 답변은 12-03 15:06에 끝났어요. 소비자원은 신청서 검토중이에요 💗', 53],",
    "['heart', '1372는 조정 불성립 · 소비자원 검토중 · KB카드 1차 이의제기 진행 중이에요 💗', 53],")

# ── 적용 ────────────────────────────────────────────────────
fail = []
for old, new, count in edits:
    n = html.count(old)
    if count is not None and n != count:
        fail.append((old[:80].replace("\n", " "), n, count))
        continue
    html = html.replace(old, new)

# 푸터 기준 시각 (페이지 전체)
html = html.replace("2026.12.04 18:32 기준", "2026.12.04 19:00 기준")
html = html.replace("2026-12-04 18:32 기준", "2026-12-04 19:00 기준")

if fail:
    print("FAILED:")
    for f in fail:
        print("  count=%s expected=%s :: %s" % (f[1], f[2], f[0]))
    sys.exit(1)

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(html)

print("OK · %d replacements" % len(edits))
for c in ["카카오 92", "네이버 30", "142건", "카카오 10건", "SNAPSHOT · 12.04 19:00",
          "20261204_1900", "19:00 기준", "18:32"]:
    print(" ", c, html.count(c))
