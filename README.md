# OpenTutorials-Browser (v0.3.2)

OpenTutorials 앱에서 다양한 강좌 번들(.zip)을 검색하고 다운로드할 수 있도록 지원하는 공식 강좌 브라우저 및 아카이브 저장소입니다.

본 프로젝트는 분산된 강좌 리소스를 통합 관리하고, OpenTutorials 클라이언트 앱이 실시간으로 안정적인 강좌 데이터를 패치할 수 있는 카탈로그 역할을 수행합니다.

## 프로젝트 목적
1. **강좌 카탈로그 제공**: 전 세계 튜터들이 제작한 OpenTutorials 규격의 강좌 번들 목록을 한눈에 조회할 수 있는 통합 인덱스(`courses.json`) 관리
2. **강좌 번들 다운로드 허브**: 직접 강좌 번들(ZIP) 및 매니페스트 파일을 호스팅하거나, 외부 저장소에 호스팅된 리소스를 매핑하여 클라이언트가 즉시 다운로드할 수 있게 연동
3. **AI Agent 친화적 구조**: 향후 강좌가 추가/수정되거나, 인덱스 파일 빌드 및 검증 과정이 필요할 때 AI Agent가 자동으로 프로세스를 수행할 수 있도록 지침 제공

## 강좌 검색 및 다운로드 메커니즘

OpenTutorials 클라이언트 앱은 본 저장소의 리소스를 허브로 삼아 다음과 같이 강좌를 검색하고 다운로드합니다.

### 1. 강좌 검색 (Search)
클라이언트 앱은 GitHub Raw CDN 등을 통해 배포된 `courses.json`(통합 인덱스 파일)을 HTTP GET 요청으로 Fetch하여 로컬에서 강좌 목록을 동적으로 구성하고 검색합니다.

* **통합 인덱스 URL**:  
  `https://raw.githubusercontent.com/godstale/OpenTutorials-Browser/main/courses.json`
* **검색 활용 데이터**:  
  클라이언트는 `courses.json`의 `courses[]` 배열 내에 있는 `slug`, `title`, `description`, `category`, `tags`, `license` 등의 필드를 바탕으로 사용자에게 검색 및 필터링 기능을 제공합니다.

### 2. 강좌 다운로드 (Download)
사용자가 특정 강좌를 선택하여 다운로드를 요청하면, 클라이언트 앱은 해당 강좌 정보의 `downloadUrl`을 참조하여 압축된 번들 파일(`.zip`)을 다운로드합니다.

* **로컬 호스팅 번들 URL**:  
  본 저장소에서 직접 호스팅하는 경우의 다운로드 URL 예시입니다.  
  `https://raw.githubusercontent.com/godstale/OpenTutorials-Browser/main/courses/<slug>/<slug>.zip`
* **외부 링크 방식**:  
  외부 CDN이나 개별 리포지토리의 Release 주소 등을 `downloadUrl`에 할당하여 직접 다운로드할 수 있게 연동합니다.

다운로드된 ZIP 파일은 클라이언트의 로컬 스토리지에 압축이 풀리며, 번들 내부의 `package-manifest.json` 규칙에 의거해 로컬 뷰어를 통해 구동됩니다.

### 3. 커리큘럼(TOC) 정보의 로컬 렌더링
`courses.json` 내에는 각 강좌의 목차(TOC, Table of Contents) 정보가 함께 임베딩되어 배포됩니다. 이를 통해 클라이언트 앱은 강좌 자체를 다운로드하지 않은 상태에서도, 네트워크 패치를 통해 강좌의 상세 커리큘럼 정보(단원 구성, 세부 섹션 제목 등)를 즉시 렌더링하여 사용자에게 상세 정보를 제공할 수 있습니다.

---

## 디렉토리 구조
```text
OpenTutorials-Browser/
├── README.md               # 프로젝트 소개 및 기본 가이드
├── ARCHITECTURES.md        # OpenTutorials 앱과의 연동 아키텍처 및 상세 설계
├── AGENTS.md               # AI Agent용 협업 및 작업 규칙
├── courses.json            # 강좌 목록 통합 인덱스 (빌드 결과물 또는 소스 데이터)
├── schemas/
│   └── course-index.schema.json  # courses.json 유효성 검증용 JSON 스키마
└── courses/                # (선택) 직접 호스팅하는 강좌 번들(.zip) 및 매티페스트
    └── sample-course/
        ├── package-manifest.json
        └── sample-course.zip
```
