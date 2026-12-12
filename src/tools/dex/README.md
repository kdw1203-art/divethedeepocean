# 해양생물 도감 자료 모으기 (src/tools/dex)

iNaturalist·WoRMS·OBIS·위키데이터에서 바다 생물을 골라 `assets/dex/`에 넣는 도구예요.
중간 자료는 `DEX_WORK`(기본 `/tmp/dexwork`)에 쌓여요. 저장소 뿌리에서 순서대로 실행합니다.

1. `fetch_lists.py` — 지역별·한국·세계 관찰 목록
2. `cand.py` — 도감에 없는 후보 고르기 (포인트 기록·지역·한국·세계)
3. `details.py` — 후보 분류·관찰 수·IUCN·위키백과
4. `presel.py` — 우선순위·최소 관찰 수로 1차 선별
5. `worms.py` — WoRMS 학명·서식지(바다·기수·민물) 확인
6. `sel.py` — 바다 생물만 남기기 (`mar or (bra and not fre)`)
7. `taxphotos.py`, `photos.py` — CC BY·CC BY-SA·CC0 사진 (photos.py는 SHARD/NSHARD로 두 갈래까지)
8. `obis.py` — 주로 기록된 수심·수온
9. `names.py`, `translit2.py` — 한글 이름(음역은 빼고 실제 쓰이는 이름만)
10. `build_dex.py` — `assets/dex/<id>.json` 쓰기, `merge_index.py` — `assets/dex/index.json`에 덧붙이기
11. `python3 src/build_pages.py` — 도감·그룹·첫 화면 페이지와 사이트맵 다시 만들기

API는 천천히(요청 사이 1초 이상) 부르도록 되어 있어요. 사진은 CC 라이선스만 쓰고 저작자를 표기해요.
