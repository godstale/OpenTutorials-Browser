# AGENTS.md

> OpenAI, GitHub Copilot, Gemini 등 AI Agent가 이 저장소(OpenTutorials-Browser)에서 작업할 때 참고하는 지침 파일.

## 프로젝트 목적
이 저장소는 OpenTutorials 클라이언트 앱이 강좌를 발견(Discover), 검색(Search), 다운로드(Download)할 수 있도록 단일 인덱스 파일(`courses.json`)과 강좌 리소스 매핑을 유지관리합니다.

AI Agent는 인덱스 파일(`courses.json`)의 무결성을 검증하고, 신규 강좌 등록 요청 시 인덱스를 자동으로 재빌드하거나 오류를 수정하는 핵심적인 유지보수 작업을 담당합니다.

---

## 저장소 반영 및 업로드 정책 (GitHub Repo 배포 규칙)

AI Agent는 GitHub 저장소에 코드를 커밋하고 반영할 때 다음 규칙을 엄격히 준수해야 합니다. 오직 Open Tutorials 앱이 강좌를 검색하고 다운로드하는 데 직접적으로 필요한 리소스만 배포 대상에 포함시킵니다.

1. **백엔드 관련 코드 제외**:
   - `supabase/` 등 백엔드 관련 코드는 저장소에 반영(업로드)하지 않습니다.
2. **숨김 폴더 및 설정 제외**:
   - `.agents/`, `.claude/`, `.vscode/`, `.github/` 등 마침표(`.`)로 시작하는 폴더는 저장소에 반영하지 않습니다.
3. **도구 폴더 제외**:
   - `tools/` 폴더는 저장소에 반영하지 않고 숨깁니다.
4. **허용되는 파일 및 폴더 (배포 대상)**:
   - 강좌 메타데이터 인덱스 파일: `courses.json`
   - 강좌 번들 리소스 폴더: `courses/` (강좌별 번들 ZIP 및 `package-manifest.json` 포함)
   - 규격 및 데이터 정의 파일: `schemas/`, `protocol/`
   - 기본 문서 파일: `README.md`, `AGENTS.md`, `ARCHITECTURES.md`

---

## AI Agent의 주요 작업 절차

### 1. 신규 강좌 등록 / 업데이트 요청 처리
사용자가 신규 강좌를 등록하거나 메타데이터를 수정해 달라고 요청하면 아래 단계를 따릅니다.

1. **폴더 구조 준비**:
   - `courses/<course-slug>/` 폴더를 생성하거나 확인합니다.
   - 해당 폴더 내에 강좌 번들 ZIP 파일 및 `package-manifest.json`을 직접 배치하거나, 외부 링크로 지정할 경우 메타데이터 정보만 취합합니다.
2. **`courses.json` 업데이트**:
   - `courses.json` 내 `courses` 배열에 해당 강좌 정보를 규격에 맞춰 삽입합니다.
   - 각 강좌의 `config.json` 내 `toc`(목차) 데이터를 추출하여 `courses.json` 내 해당 강좌 객체의 `toc` 필드에 임베딩합니다. (만약 개 개별 config.json이 없고 package-manifest.json 하위에 여러 서브 강좌가 정의된 패키지 강좌인 경우, sub-courses 정보를 기반으로 `toc` 항목들을 자동 생성해 임베딩합니다.)
   - 각 강좌의 `package-manifest.json` 이나 `config.json` 내에 `license` 정보가 기재되어 있다면, `courses.json`의 해당 강좌 객체에도 `license` 필드로 포함시켜야 합니다.
   - `lastUpdated` 필드를 현재 시간(ISO 8601 UTC 포맷)으로 갱신합니다.
3. **통합 유효성 검증**:
   - 신규 추가된 항목을 포함하여 전체 `courses.json` 파일이 JSON 스키마 규격을 충족하는지 검증합니다.
   - 제공된 `downloadUrl`이 작동하는 링크인지 HTTP 헤더 요청(HEAD / GET)으로 검사합니다.

### 2. 빌드 및 검증 스크립트 실행
자동화 검증 스크립트를 작성하여 로컬 검증 및 CI 파이프라인에서 실행합니다.
- `tools/validate_index.py` (또는 Node.js 스크립트): `courses.json` 유효성 검증 및 링크 브로큰 체크 수행.

---

## 아카이브 검증 체크리스트 (번들 브라우저 전용)

AI Agent는 변경사항을 커밋하거나 PR을 완료하기 전에 다음 항목을 100% 만족해야 합니다.

### [B1] JSON 문법 및 Schema 준수
- `courses.json`은 반드시 JSON 문법상 완벽하게 파싱되어야 합니다.
- `schemas/course-index.schema.json` 파일의 규격을 완벽하게 충족해야 합니다.

### [B2] 필수 필드 유효성
- `courses[]` 내 모든 강좌 객체는 `slug`, `title`, `description`, `version`, `downloadUrl`, `category`, `target_age` 필드를 필수로 가져야 합니다.
- `slug`는 소문자 영문, 숫자, 하이픈(`-`)만 허용하며 저장소 내에서 유일해야 합니다.

### [B3] 리소스 도달 가능성 (Link Alive)
- `downloadUrl`에 표기된 리소스(예: GitHub Raw 주소, Release 주소)가 실제로 접근 가능해야 합니다. (HTTP Status `200 OK` 확인)

### [B4] 다운로드 ZIP 파일 무결성
- 로컬 호스팅(`courses/<slug>/<slug>.zip`) 방식인 경우, 해당 ZIP 파일이 물리적으로 디스크에 존재하며, 손상되지 않은 유효한 ZIP 아카이브 포맷인지 확인합니다.

### [B5] TOC 임베딩 준수
- 각 강좌의 목차 정보(`toc`)가 `courses.json` 내부에 올바르게 주입되어 있어야 하며, `schemas/course-index.schema.json` 규격에 완벽히 부합해야 합니다.

### [B6] 라이선스(license) 정보 포함 준수
- 강좌 패키지 매니페스트(`package-manifest.json`) 또는 설정 파일(`config.json`)에 `license` 정보가 존재하는 경우, `courses.json` 내 강좌 정보에 `license` 필드가 반드시 포함되어야 합니다.

---

## 템플릿 파일

기초적인 courses.json 구성 예시는 프로젝트 루트의 `courses.json`을 참고하며, 스키마는 `schemas/course-index.schema.json`에 정의합니다.
