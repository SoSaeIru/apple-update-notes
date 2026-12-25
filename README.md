# 애플 업데이트 노트

iPhone · iPad · Mac · Apple Watch · Apple TV · HomePod · Vision Pro · AirPods의 업데이트 버전과 한국어 사용법을 정리하는 **비공식 공개 자료실**입니다.

## 공개 주소
GitHub Pages가 활성화되고 첫 배포가 완료되면 다음 주소가 열립니다.
https://SoSaeIru.github.io/apple-update-notes/

## 현재 구조
- `site/index.html`: 모바일 대응 공개 웹사이트. 업데이트 검색과 기능 검색을 독립적으로 제공하며 기기·목적·숙련도·제공 상태·한국 지원 필터, 정렬, 페이지당 12개, 상세 바로가기를 지원합니다.
- `site/data/releases.json`: Apple 공식 배포 목록을 바탕으로 한 버전·빌드·배포일.
- `site/data/features.json`: 출처가 확인된 실용 기능·활용법. 공식 자료를 검증한 뒤 데일리 브리핑에서 신규 등록·갱신합니다.
- `scripts/update_apple.py`: Apple Developer 릴리스 목록을 확인하는 자동 업데이트 코드.
- `.github/workflows/publish.yml`: 한국시간 매일 오전 4시 5분(UTC 19:05), 수동 실행, main 푸시 때 사이트 배포.

## 첫 공개 설정 (관리자 한 번)
1. 저장소 **Settings → Pages**로 이동합니다.
2. **Build and deployment → Source → GitHub Actions**를 선택합니다.
3. 저장소 **Actions**에서 `Apple updates — daily sync & Pages`를 찾아 `Run workflow`를 실행합니다. 또는 main에 코드가 추가되면 자동 실행될 수 있습니다.
4. Actions 실행이 초록색으로 완료된 후 공개 주소를 확인합니다.

## 정확성·안전
- 정식/베타 버전과 빌드에 한해서 Apple 공식 자료로 자동 업데이트합니다.
- 한국 지원 여부·새 기능·설정 경로는 Apple 안내 및 실사용 근거를 검증한 뒤 등록합니다. 문서로만 확인했으면 실제 촬영이 완료되었다고 표시하지 않습니다.
- HomePod, AirPods 펌웨어 등 모델별 예외는 수동 확인합니다.
- 공식 자료 구조가 달라졌거나 확인이 실패하면 저장된 검증 데이터만 공개합니다.
- 웹페이지와 사용자 게시물의 이미지 카드는 **서로 다른 게시물**이며, 웹사이트 업데이트가 YouTube 게시물을 자동 수정하지는 않습니다.
- API 키·비밀번호·개인정보를 공개 저장소에 보관하지 마세요.

© 독립 자료실, Apple 공식 제휴/운영 사이트 아님.

## 실용 기능 데이터 운영 기준
- 원본은 `site/data/features.json` 배열 하나를 사용합니다. 한 기능당 고정된 영문 ID 하나만 사용하고 여러 기기·목적에 태그를 붙입니다.
- 필수 필드: id, group, title, status, benefit, steps, caution, link, devices, categories, tags, level, availability, os, compatibility, korea, addedAt, updatedAt, verifiedAt. 선택 필드: sources(공식 링크 객체 배열: label, url).
- devices: iPhone, iPad, Mac, Apple Watch, Apple TV, HomePod, AirPods, Vision Pro 등. categories: 기존 목적 분류 재사용 우선; tags: 검색 동의어·공식 이름·한국어 이름. level: 초급/중급/고급. availability: 정식 기능/베타/출시 예정/지원 종료. korea: 지원/조건부 지원/미지원/확인 필요.
- dates: 한국 기준 YYYY-MM-DD, 확인하지 못한 과거 날짜는 null. 최초 등록일은 보존하며 내용 변경 시 updatedAt, 근거 재확인 시 verifiedAt을 기록합니다.
- 매일 새 후보와 전체 기존 데이터의 ID·제목·동의어·기능 의미를 비교합니다. 중복이면 신규 등록하지 않습니다. 정확한 새 정보가 있는 경우 기존 항목만 수정합니다. 구형 설정 경로·지원 종료를 확인하면 조건과 상태를 갱신합니다. 검증되지 않은 후보는 브리핑에만 보류 표시하며 공개하지 않습니다. 조건 및 출처 없는 내용을 억지로 추가하지 않습니다.
- 공개 저장소에는 개인정보, 제작 우선순위, 비공개 영상, 미검증 자료, 계정 정보, 내부 작업 상태를 저장하지 않습니다. 제작 여부·검수 상태는 비공개 브리핑/프로젝트 관리 기록에서 관리합니다.
- 기능 데이터 쓰기 전 최신 파일과 SHA를 읽고 기존 항목 및 모르는 필드를 보존합니다. ID 중복, 필수 필드, 배열 및 유효한 Apple 공식 HTTPS URL을 검증하고 실제 변경이 있을 때 하루 1회 이하로 한 번에 커밋합니다. 충돌 시 최신 파일을 다시 읽고 병합하며 강제 덮어쓰지 않습니다.
- GitHub Pages Actions 배포 결과를 확인하고 가능하면 공개 URL에서 등록 내용을 확인합니다. 실패/미확인은 성공으로 표시하지 않습니다.
- 상세 링크: https://sosaeiru.github.io/apple-update-notes/#feature-유효한ID (예: #feature-universal-control).
- 기능 데이터의 다운로드 크기가 커지면 검색용 경량 인덱스 및 상세 파일 분할을 검토합니다. 방문량을 임의 추정하지 않으며, 확인 가능한 Pages 제한·접속 오류·배포 실패를 모니터링합니다. 운영 한계에 도달하면 사용자와 Mac mini 이전을 검토합니다. 현재는 GitHub Pages 유지, 별도 호스팅·비용·외부 계정 추가 없음. 텍스트 JSON과 정적 HTML을 활용해 이전 가능성을 유지합니다.
