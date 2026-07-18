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

## 강좌 등록 및 배포 프로세스 (Course Registration Process)

새로운 강좌를 플랫폼에 등록하고 브라우저를 통해 배포하고자 하는 튜터 및 기여자는 아래 프로세스에 따라 강좌 번들 파일을 등록할 수 있습니다.

### 1단계: 강좌 번들 파일 (.zip) 준비
먼저 OpenTutorials 규격에 맞는 강좌 번들 파일을 설계하고 제작해야 합니다.
1. **매니페스트 작성**: 번들 ZIP 파일의 루트 디렉토리에는 반드시 해당 강좌의 메타데이터를 담은 [package-manifest.json](file:///C:/Workspace/Projects/OpenTutorials-Browser/courses/arduino-basic/package-manifest.json) 파일이 존재해야 합니다.
2. **목차(TOC) 및 라이선스 구성**:
   - **일반 강좌**: 강좌 내 카드 순서 및 목차 정보가 담긴 `config.json`을 ZIP 내에 포함하거나, 로컬 강좌 폴더에 동봉합니다.
   - **패키지 강좌 (서브 강좌 묶음)**: `package-manifest.json` 내에 `courses` 배열을 정의하여 하위 강좌 정보들을 명시하면, 빌드 도구가 이를 바탕으로 TOC(목차) 항목들을 자동 생성해 임베딩합니다.
3. **압축**: 모든 강의 리소스와 매니페스트가 포함된 폴더를 ZIP 포맷으로 압축합니다.

### 2단계: 강좌 등록 (방법 선택)

#### 방법 A: Pull Request (PR) 및 Issue 제출 (기여자 권장)
기여자가 GitHub 환경에서 강좌 번들 파일을 직접 올리거나 외부 URL을 연동하여 제출하고, 저장소 관리자의 검토를 거쳐 병합하는 표준 오픈소스 기여 프로세스입니다.

1. **GitHub Issue 작성 (강좌 심사 및 검토 요청)**:
   - 본 저장소의 **Issues** 탭에서 **강좌 등록 신청 (Course Registration Request)** 템플릿([course_registration.md](file:///C:/Workspace/Projects/OpenTutorials-Browser/.github/ISSUE_TEMPLATE/course_registration.md))을 선택하여 새로운 이슈를 생성합니다.
   - 강좌의 기획 의도, 상세 커리큘럼 요약, 제작 목적 등을 상세히 작성해 주시면 관리자의 검토 시간을 크게 단축할 수 있습니다.
2. **Pull Request (PR) 생성**:
   - 본 저장소를 포크(Fork)한 뒤 아래 둘 중 한 가지 방식으로 변경 사항을 커밋하고 PR을 생성합니다.
     - **방식 1 (원격 연동)**: [courses.json](file:///C:/Workspace/Projects/OpenTutorials-Browser/courses.json)에 기여하고자 하는 강좌 메타데이터를 추가하고, `downloadUrl`에 원격에 업로드해 둔 ZIP 파일 주소를 기재합니다.
     - **방식 2 (저장소 직접 등록)**: 포크한 저장소에 직접 `courses/<slug>/` 디렉토리를 만들어 `<slug>.zip` 파일과 `package-manifest.json`을 추가한 후, [courses.json](file:///C:/Workspace/Projects/OpenTutorials-Browser/courses.json)의 `downloadUrl`을 `courses/<slug>/<slug>.zip`으로 추가합니다.
   - 생성한 PR의 URL 또는 번호를 이전에 열어둔 **Issue**에 추가로 기재하여 서로 연동해 둡니다.
3. **자동 검증 및 관리자 승인 (Review & Merge)**:
   - PR이 접수되면 GitHub Actions 워크플로우를 통해 [validate_pr_contrib.py](file:///C:/Workspace/Projects/OpenTutorials-Browser/tools/validate_pr_contrib.py) 검증 스크립트가 실행되어, 제공된 강좌 ZIP 파일의 구조 및 무결성을 자동으로 체크합니다.
   - 관리자는 제출된 **Issue**의 상세 정보와 PR의 자동 검증 결과를 종합적으로 검토하여 PR을 승인하고 **Merge**합니다.
   - PR이 머지(Merge)되면, 자동 프로모션 도구([promote_courses.py](file:///C:/Workspace/Projects/OpenTutorials-Browser/tools/promote_courses.py))에 의해 모든 자산이 공식 CDN 호스팅 경로로 자동 빌드 및 갱신되어 배포가 완료됩니다.

#### 방법 B: 로컬 직접 배포 (저장소 관리자 전용)
저장소의 쓰기 권한을 가진 관리자가 검토 없이 직접 배포 자산을 즉시 반영할 때 사용합니다.

1. **폴더 및 파일 배치**:
   - `courses/` 디렉토리 하위에 강좌 슬러그와 매칭되는 `courses/<slug>/` 디렉토리를 생성합니다.
   - 해당 디렉토리 내에 강좌 번들 ZIP 파일(`<slug>.zip`)과 [package-manifest.json](file:///C:/Workspace/Projects/OpenTutorials-Browser/courses/arduino-basic/package-manifest.json) 파일을 수동으로 배치합니다. (필요 시 `config.json`이나 `thumbnail.png`도 함께 배치)
2. **`courses.json` 기본 정보 추가**:
   - [courses.json](file:///C:/Workspace/Projects/OpenTutorials-Browser/courses.json) 내 `courses` 배열에 신규 강좌 메타데이터를 추가하고, `downloadUrl`을 `courses/<slug>/<slug>.zip` 형태로 지정합니다.
3. **인덱스 및 TOC 빌드 스크립트 실행**:
   - 터미널에서 아래 빌드 스크립트를 실행하여 강좌 번들 내부의 설정 정보(TOC, License 등)를 [courses.json](file:///C:/Workspace/Projects/OpenTutorials-Browser/courses.json)에 자동으로 주입하고 최신화합니다:
     ```powershell
     python tools/rebuild_courses_json.py
     ```
4. **유효성 검증**:
   - 아래 검증 스크립트를 실행하여 스키마 준수 여부 및 리소스 도달 가능성(Link Broken Check)을 테스트합니다:
     ```powershell
     python tools/validate_index.py
     ```
5. **커밋 및 푸시**:
   - 모든 검증을 통과하면 변경된 [courses.json](file:///C:/Workspace/Projects/OpenTutorials-Browser/courses.json)과 `courses/` 폴더 내 파일들을 커밋하고 `main` 브랜치에 푸시합니다.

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
