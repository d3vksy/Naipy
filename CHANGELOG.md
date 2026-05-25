# Changelog

## [3.0.0] - 2024

### Changed

- Python 버전 요구사항: 3.6+ → 3.10+
- 타입 힌팅: `Union[str, int]` → `str | int` (Python 3.10 네이티브 스타일)
- 모델 개선: `sys._getframe()` 제거, 직접 딕셔너리 접근으로 변경
- 에러 처리: HTTPException 확장, 세부 예외 클래스 추가
- 코드 구조: 중복 코드 제거, DRY 원칙 적용

### Added

- 설정 관리 모듈 (`config.py`)
- 포괄적인 예외 처리 시스템
    - `NaipyException` - 기본 예외
    - `AuthenticationError` - 인증 실패 (401)
    - `PermissionError` - 권한 거부 (403)
    - `NotFoundError` - 리소스 없음 (404)
    - `RateLimitError` - 요청 한도 초과 (429)
    - `ServerError` - 서버 오류 (500+)
    - `ValidationError` - 입력값 검증 실패
- `py.typed` 마커 (PEP 561)
- `pyproject.toml` 표준 설정 파일
- 클래스 기반 테스트 구조 및 타입 힌팅 추가

### Fixed

- Model property 구현 버그 수정
- ShopNaipy category 필드 로직 개선
- ShopNaipy hprice None 처리 개선
- `dual_translation` dead code 제거

### Deprecated

- Papago 번역 API (2024-02-29 서비스 종료) — `Translation` 클래스 deprecated 처리
- Python 3.6–3.9 지원 중단

### Migration Guide

v2.6.0에서 업그레이드하는 경우 API 사용법은 동일합니다. Python 3.10+ 환경만 갖추면 됩니다.

---

## [2.6.0] - 2022

- 기본 검색 API 지원 (9가지 검색 타입)
- 번역 API 지원 (언어감지, 다중 번역)
- 동기/비동기 모두 지원
- 샘플 키로 테스트 가능

---

## 버전 관례

- **MAJOR**: 호환되지 않는 변경
- **MINOR**: 호환되는 새 기능
- **PATCH**: 호환되는 버그 수정
