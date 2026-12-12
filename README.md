# Leel Roll

르엘 UI의 「르엘 주사위」를 혼자 도는 애드온으로 떼어 낸 것이에요. (WoW Forever)

- 입찰 · 차비 · 포기 주사위 창 · 결과 보드 · 토끼 추천 (장비 비교 판정)
- 주사위 기록장 · 블랙리스트 · 파티 인사 말풍선
- 르엘 UI(통합판)가 켜져 있고 그 안에 르엘 주사위가 있으면 겹치지 않게 쉬어요

## 만들기

```
python3 tools/build.py ../leelui      # 르엘 UI 소스에서 파일 만들기
lua5.1 tools/mockrun.lua              # 가짜 환경에서 불러 보기 (오류만)
```

손으로 고치는 파일은 `tools/src/` 에 있어요 (Compat.lua · Options.lua · Launcher.lua · 단독판 그림).

## 출처

- 장비 무게: [WoWSims Forever](https://github.com/wowsims/forever) (MIT) · LICENSE-WoWSims.txt
- 글꼴: 나눔고딕 · Barlow Condensed (SIL OFL)
