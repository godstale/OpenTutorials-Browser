# OpenTutorials-Browser Architecture

본 문서는 `OpenTutorials-Browser`와 `OpenTutorials` 클라이언트 앱 간의 연동 아키텍처 및 강좌 메타데이터 배포 설계를 다룹니다.

---

## 1. 아키텍처 개요

OpenTutorials 앱이 항상 최신 강좌 목록을 빠르고 안정적으로 유지할 수 있도록, 무거운 데이터베이스 서버 대신 **정적 JSON 아카이브 & CDN 인프라**를 활용하는 구조를 채택합니다.

```mermaid
graph TD
    Client[OpenTutorials Client App] -->|1. Fetch Index HTTP GET| CDN[GitHub Pages / Raw CDN]
    CDN -->|Reads| JSON[courses.json]
    
    Developer[Tutor / Agent] -->|2. Register / Update Course| Repo[OpenTutorials-Browser Repo]
    Repo -->|3. Trigger CI| Actions[GitHub Actions CI/CD]
    Actions -->|4. Validate & Build| JSON
    
    Client -->|5. Download ZIP| ZipSource[Target ZIP URL<br>Local / External Repo / Releases]
```

---

## 2. 연동 시나리오 및 최상의 방안

### 방안 A: 완전 정적 배포 (최상 및 권장 방안)
- **메타데이터 호스팅**: `OpenTutorials-Browser` GitHub 저장소의 `main` 브랜치에 `courses.json` 통합 인덱스를 둡니다.
- **CDN 캐싱**: GitHub Raw CDN (`https://raw.githubusercontent.com/godstale/OpenTutorials-Browser/main/courses.json`) 또는 GitHub Pages 도메인을 활용하여 클라이언트 앱이 인덱스를 패치(Fetch)합니다.
- **비용 0원 & 고가용성**: 서버 인프라를 운영할 비용이 들지 않고 GitHub 인프라의 전 세계 CDN 엣지를 그대로 활용합니다.

### 방안 B: 강좌 번들 저장 및 배포 이중화
1. **내부 저장소 보관 (Local Hosting)**:
   - 작은 크기의 강좌나 오피셜 강좌는 `courses/<course-slug>/<course-slug>.zip` 형태로 본 저장소 내부에 직접 푸시하여 보관합니다.
   - 클라이언트 앱은 `https://raw.githubusercontent.com/godstale/OpenTutorials-Browser/main/courses/<course-slug>/<course-slug>.zip` 경로로 직접 다운로드합니다.
2. **외부 링크 매핑 (External Referencing)**:
   - 용량이 크거나 개별 관리자가 따로 있는 경우(예: 별도 리포지토리), `courses.json` 내 `downloadUrl` 필드에 해당 외부 GitHub Release 주소나 외부 CDN 주소를 매핑합니다.

---

## 3. 강좌 통합 인덱스 (`courses.json`) 스키마 설계

통합 인덱스는 다음과 같은 필드 정보를 배열 형태로 가집니다:

```json
{
  "$schema": "./schemas/course-index.schema.json",
  "version": "1.0.0",
  "lastUpdated": "2026-07-11T12:00:00Z",
  "courses": [
    {
      "slug": "python-basic",
      "title": "Python 기초 마스터",
      "description": "파이썬 프로그래밍 언어의 기초 문법과 알고리즘을 학습하는 입문 과정입니다.",
      "version": "1.0.2",
      "author": "Vivo Academy",
      "category": "Programming",
      "tags": ["Python", "Coding", "Beginner"],
      "target_age": "전연령",
      "thumbnail": "https://raw.githubusercontent.com/godstale/OpenTutorials-Browser/main/courses/python-basic/thumbnail.png",
      "downloadUrl": "https://raw.githubusercontent.com/godstale/OpenTutorials-Browser/main/courses/python-basic/python-basic.zip",
      "packageManifestUrl": "https://raw.githubusercontent.com/godstale/OpenTutorials-Browser/main/courses/python-basic/package-manifest.json",
      "fileSize": 1245080,
      "published": true
    }
  ]
}
```

### 핵심 필드 규격
- `slug`: 강좌의 영문/숫자 고유 식별자 (소문자, 하이픈만 허용).
- `downloadUrl`: 실제 번들 ZIP 파일을 가리키는 완전한 HTTPS URL.
- `packageManifestUrl`: 해당 강좌의 `package-manifest.json` 정보만 빠르게 스크래핑하기 위한 URL (클라이언트 캐싱용).
- `fileSize`: 번들의 용량(Bytes). 모바일 다운로드 시 사용자 확인용.

---

## 4. Git 및 CI/CD 자동화 파이프라인 (AI Agent 확장용)

향후 AI Agent와 자동 기여(Contribute) 파이프라인을 위해 다음 룰을 세웁니다.

1. **강좌 등록 PR 발생**:
   - 신규 강좌 폴더가 `courses/<new-slug>/`에 생성되거나 `courses.json`에 직접 정보가 들어온 PR이 열립니다.
2. **GitHub Actions 검증**:
   - `package-manifest.json` 포맷 및 프로토콜 규격(`1.1.0`) 체크.
   - `downloadUrl`의 ZIP 파일이 실제로 유효하게 존재하는지(HTTP Status 200) 링크 체크.
   - JSON Schema 검증 도구 실행.
3. **자동 머지 및 릴리즈 빌드**:
   - 검증이 완료된 신규 강좌의 메타데이터를 취합하여 자동으로 `courses.json`을 업데이트하고 `main` 브랜치로 커밋/푸시합니다.
