# 애플 업데이트 노트

iPhone · iPad · Mac · Apple Watch · Apple TV · HomePod · Vision Pro · AirPods의 업데이트 버전과 한국어 사용법을 정리하는 **비공식 공개 자료실**입니다.

## 공개 주소
GitHub Pages가 활성화되고 첫 배포가 완료되면 다음 주소가 열립니다.
https://SoSaeIru.github.io/apple-update-notes/

## 현재 구조
- `site/index.html`: 모바일 대응 공개 웹사이트. 기기별 검색·필터·클릭해서 상세 펼치기.
- `site/data/releases.json`: Apple 공식 배포 목록을 바탕으로 한 버전·빌드·배포일.
- `site/data/features.json`: 출처가 확인된 실용 기능·활용법. **수동 검수 후 편집.**
- `scripts/update_apple.py`: Apple Developer 릴리스 목록을 확인하는 자동 업데이트 코드.
- `.github/workflows/publish.yml`: 한국시간 매일 오전 4시 5분(UTC 19:05), 수동 실행, main 푸시 때 사이트 배포.

## 첫 공개 설정 (관리자 한 번)
1. 저장소 **Settings → Pages**로 이동합니다.
2. **Build and deployment → Source → GitHub Actions**를 선택합니다.
3. 저장소 **Actions**에서 `Apple updates — daily sync & Pages`를 찾아 `Run workflow`를 실행합니다. 또는 main에 코드가 추가되면 자동 실행될 수 있습니다.
4. Actions 실행이 초록색으로 완료된 후 공개 주소를 확인합니다.

## 정확성·안전
- 정식/베타 버전과 빌드에 한해서 Apple 공식 자료로 자동 업데이트합니다.
- 한국 지원 여부·새 기능·설정 경로는 실기기/Apple 안내 검증이 필요하므로 자동 생성하지 않습니다.
- HomePod, AirPods 펌웨어 등 모델별 예외는 수동 확인합니다.
- 공식 자료 구조가 달라졌거나 확인이 실패하면 저장된 검증 데이터만 공개합니다.
- 웹페이지와 사용자 게시물의 이미지 카드는 **서로 다른 게시물**이며, 웹사이트 업데이트가 YouTube 게시물을 자동 수정하지는 않습니다.
- API 키·비밀번호·개인정보를 공개 저장소에 보관하지 마세요.

© 독립 자료실, Apple 공식 제휴/운영 사이트 아님.
