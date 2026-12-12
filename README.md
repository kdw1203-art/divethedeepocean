# Dive the deep ocean

스쿠버·프리다이버를 위한 바다 안내서 · https://divedeepocean.com

- 정적 웹앱(PWA)이라 빌드 과정 없이 Vercel이 그대로 배포해요.
- 로그인 · 로그 · 피드 · 업체 등록 · 해양생물 도감은 Supabase(divethedeepocean 프로젝트)에 연결돼요.
- 원본은 `src/`에 있어요. `src/index.html`(화면 틀·CSS·기본 코드)과 `src/life_about.js`, `src/up*.js`(기능 모듈), `src/data/`(스티커·영어 문구 자료).
- `python3 src/build.py`가 모듈을 끼워 넣고 압축해서 `index.html`, `assets/app.<버전>.css·js`, `sw.js`를 만들어요. `--check`를 붙이면 아무것도 쓰지 않고 지금 배포본과 같은지만 확인해요.
- `python3 src/build_pages.py`가 포인트·지역·도감·생물별·글 페이지(한국어·영어)와 사이트맵·RSS를 자료로 다시 만들어요. 자료(SPOTS, assets/spotx·dex 등)를 바꾼 뒤 실행하세요.
- 해양생물 도감 자료 모으기 도구는 `src/tools/dex/`에 있어요(순서는 그 폴더 README).
- `src/`는 배포에서 빠져요(`.vercelignore`).

## 데이터 출처
- 다이빙 센터 · 포인트 · 리조트: © OpenStreetMap contributors (ODbL)
- 해양생물 이름 · 관찰 수 · 사진: iNaturalist (사진은 CC BY · CC BY-SA · CC0 · 퍼블릭 도메인만), 해양 종 판별: OBIS, 한글 이름 일부: Wikidata
- 해안선: Natural Earth
