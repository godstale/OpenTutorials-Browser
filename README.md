# OpenTutorials-Browser

OpenTutorials 앱에서 다양한 강좌 번들(.zip)을 검색하고 다운로드할 수 있도록 지원하는 공식 강좌 브라우저 및 아카이브 저장소입니다.

본 프로젝트는 분산된 강좌 리소스를 통합 관리하고, OpenTutorials 클라이언트 앱이 실시간으로 안정적인 강좌 데이터를 패치할 수 있는 카탈로그 역할을 수행합니다.

## 프로젝트 목적
1. **강좌 카탈로그 제공**: 전 세계 튜터들이 제작한 OpenTutorials 규격의 강좌 번들 목록을 한눈에 조회할 수 있는 통합 인덱스(`courses.json`) 관리
2. **강좌 번들 다운로드 허브**: 직접 강좌 번들(ZIP) 및 매니페스트 파일을 호스팅하거나, 외부 저장소에 호스팅된 리소스를 매핑하여 클라이언트가 즉시 다운로드할 수 있게 연동
3. **AI Agent 친화적 구조**: 향후 강좌가 추가/수정되거나, 인덱스 파일 빌드 및 검증 과정이 필요할 때 AI Agent가 자동으로 프로세스를 수행할 수 있도록 지침 제공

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
