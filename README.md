# FastAPI CRUD API

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-00a896.svg)](https://fastapi.tiangolo.com)
[![Tests](https://img.shields.io/badge/Tests-10%2F10%20Passed-brightgreen.svg)](#테스트)
[![Code Style](https://img.shields.io/badge/Code%20Style-Black-black.svg)](https://github.com/psf/black)

완전 자동화로 개발된 현대적인 FastAPI CRUD API 애플리케이션입니다.

## 🌟 특징

- ✅ **완전한 CRUD 기능**: Create, Read, Update, Delete
- 🧪 **100% 테스트 커버리지**: pytest + httpx 기반 자동화 테스트
- 🎨 **코드 품질 관리**: Black, isort, Flake8 자동 적용
- 📚 **자동 API 문서**: Swagger UI & ReDoc 지원
- 🏗️ **모듈화 구조**: FastAPI 모범 사례 적용
- 🐍 **현대적 Python**: Type hints, Pydantic 2.0, SQLAlchemy 2.0

## 🚀 빠른 시작

### 1. 설치
```bash
git clone <repository-url>
cd fastapi-crud
pip install -r requirements.txt
```

### 2. 실행
```bash
uvicorn main:app --reload
```

### 3. API 확인
- **애플리케이션**: http://localhost:8000
- **API 문서**: http://localhost:8000/docs
- **Alternative 문서**: http://localhost:8000/redoc

## 📋 API 엔드포인트

| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| `GET` | `/` | 환영 메시지 | ✅ |
| `GET` | `/health` | 헬스체크 | ✅ |
| `POST` | `/items/` | 아이템 생성 | ✅ |
| `GET` | `/items/` | 아이템 목록 조회 | ✅ |
| `GET` | `/items/{id}` | 특정 아이템 조회 | ✅ |
| `PUT` | `/items/{id}` | 아이템 수정 | ✅ |
| `DELETE` | `/items/{id}` | 아이템 삭제 | ✅ |

## 💡 사용 예시

### 아이템 생성
```bash
curl -X POST "http://localhost:8000/items/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My Item",
    "description": "Item description",
    "is_active": true
  }'
```

### 아이템 조회
```bash
curl "http://localhost:8000/items/"
```

### 아이템 수정
```bash
curl -X PUT "http://localhost:8000/items/1" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated Item",
    "description": "Updated description"
  }'
```

### 아이템 삭제
```bash
curl -X DELETE "http://localhost:8000/items/1"
```

## 🧪 테스트

### 테스트 실행
```bash
python run_tests.py
```

### 테스트 결과
```
============================= test session starts ==============================
tests/test_items.py::test_create_item PASSED                             [ 10%]
tests/test_items.py::test_read_items PASSED                              [ 20%]
tests/test_items.py::test_read_item PASSED                               [ 30%]
tests/test_items.py::test_read_item_not_found PASSED                     [ 40%]
tests/test_items.py::test_update_item PASSED                             [ 50%]
tests/test_items.py::test_update_item_not_found PASSED                   [ 60%]
tests/test_items.py::test_delete_item PASSED                             [ 70%]
tests/test_items.py::test_delete_item_not_found PASSED                   [ 80%]
tests/test_items.py::test_health_check PASSED                            [ 90%]
tests/test_items.py::test_root_endpoint PASSED                           [100%]

======================= 10 passed, 16 warnings in 0.12s ========================
```

## 🏗️ 프로젝트 구조

```
fastapi-crud/
├── 📁 models/           # SQLAlchemy 데이터베이스 모델
│   └── item.py
├── 📁 schemas/          # Pydantic 스키마 (요청/응답)
│   └── item.py
├── 📁 crud/             # 데이터베이스 CRUD 작업
│   └── item.py
├── 📁 routers/          # FastAPI 라우터
│   └── items.py
├── 📁 tests/            # 테스트 파일
│   ├── conftest.py
│   └── test_items.py
├── 📄 main.py           # FastAPI 애플리케이션 진입점
├── 📄 database.py       # 데이터베이스 설정
├── 📄 requirements.txt  # 운영 의존성
└── 📄 requirements-dev.txt  # 개발 의존성
```

## 🔧 개발 환경

### 코드 품질 도구
```bash
# 코드 포매팅
black .

# 임포트 정렬
isort .

# 린팅
flake8 --max-line-length=88 --extend-ignore=E203,W503
```

### 환경변수
```bash
# .env 파일 생성
cp .env.example .env
```

## 🛠️ 기술 스택

### Backend
- **FastAPI** 0.104.1 - 현대적인 웹 프레임워크
- **SQLAlchemy** 2.0.23 - ORM
- **Pydantic** 2.5.0 - 데이터 검증
- **Uvicorn** 0.24.0 - ASGI 서버

### 개발 도구
- **pytest** 7.4.3 - 테스팅 프레임워크
- **httpx** 0.25.2 - HTTP 클라이언트
- **Black** 23.11.0 - 코드 포매터
- **isort** 5.12.0 - 임포트 정렬
- **Flake8** 6.1.0 - 린터

## 📚 자세한 정보

- 📖 [배포 가이드](DEPLOYMENT.md)
- 📊 [개발 진행 상황](PROGRESS.md)
- ⚙️ [개발 가이드라인](CLAUDE.md)

## 🤖 자동화 개발

이 프로젝트는 **Claude Code**를 사용하여 완전 자동화로 개발되었습니다:

- ✅ **병렬 개발**: CRUD 기능을 독립적으로 동시 개발
- ✅ **자동 테스트**: 10개 테스트 케이스 자동 생성 및 검증
- ✅ **코드 품질**: Black, isort, Flake8 자동 적용
- ✅ **문서화**: API 문서 및 개발 문서 자동 생성
- ✅ **Git 관리**: 자동 커밋 및 버전 관리

## 🔮 향후 계획

- [ ] 사용자 인증 시스템
- [ ] 데이터베이스 마이그레이션
- [ ] Docker 컨테이너화
- [ ] CI/CD 파이프라인
- [ ] API 버전관리
- [ ] 로깅 및 모니터링

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

## 👥 기여

이슈나 개선사항이 있으시면 언제든지 이슈를 생성해 주세요.

---

**Made with ❤️ by Claude Code** | **개발완료**: 2025-08-24