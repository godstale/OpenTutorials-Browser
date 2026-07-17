# Changelog

All notable changes to this project will be documented in this file.

## [0.3.1] - 2026-07-17

### Added
- `courses.json` 내 각 강좌의 목차 정보(`toc`)를 기본적으로 임베딩하여 배포하도록 수정.
- `schemas/course-index.schema.json`에 `toc` 필드 및 재귀적인 `tocItem` 정의 추가.
- `tools/promote_courses.py` 및 `tools/rebuild_courses_json.py`에 강좌 프로모션/빌드 시 `config.json` 또는 `package-manifest.json` 내에서 `toc`를 추출 및 자동 임베딩하는 로직 구현.
- `AGENTS.md` 및 `README.md`에 TOC 임베딩 지침 및 동작 원리 명시.
