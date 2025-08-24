# FastAPI CRUD API 배포 가이드

## 🚀 빠른 시작

### 1. 환경 설정
```bash
# 저장소 클론 (원격 저장소 설정 시)
git clone <repository-url>
cd fastapi-crud

# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 또는
venv\Scripts\activate     # Windows

# 의존성 설치
pip install -r requirements.txt
pip install -r requirements-dev.txt  # 개발환경용
```

### 2. 환경변수 설정
```bash
# .env 파일 생성
cp .env.example .env

# 필요에 따라 환경변수 수정
# DATABASE_URL=sqlite:///./app.db
# SECRET_KEY=your-secret-key-here
# DEBUG=True
```

### 3. 개발 서버 실행
```bash
# 개발 서버 (hot reload)
uvicorn main:app --reload

# 또는 특정 포트/호스트
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 4. API 문서 확인
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 🧪 테스트

### 단위 테스트 실행
```bash
# 커스텀 테스트 스크립트 (권장)
python run_tests.py

# 또는 직접 pytest 실행
pytest tests/ -v

# 커버리지 포함
pytest --cov=. --cov-report=html
```

### API 테스트
```bash
# 헬스체크
curl http://localhost:8000/health

# 아이템 생성
curl -X POST http://localhost:8000/items/ \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Item","description":"Test Description"}'

# 아이템 조회
curl http://localhost:8000/items/
curl http://localhost:8000/items/1

# 아이템 수정
curl -X PUT http://localhost:8000/items/1 \
  -H "Content-Type: application/json" \
  -d '{"title":"Updated Item"}'

# 아이템 삭제
curl -X DELETE http://localhost:8000/items/1
```

## 🔧 코드 품질

### 코드 포매팅 및 린팅
```bash
# 코드 포매팅
black .

# 임포트 정렬
isort .

# 린팅 검사
flake8 --max-line-length=88 --extend-ignore=E203,W503

# 타입 체킹 (선택사항)
mypy .
```

## 🐳 Docker 배포 (선택사항)

### Dockerfile 생성
```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Docker 실행
```bash
# 이미지 빌드
docker build -t fastapi-crud .

# 컨테이너 실행
docker run -p 8000:8000 fastapi-crud
```

## ☁️ 클라우드 배포

### Heroku
```bash
# Procfile 생성
echo "web: uvicorn main:app --host=0.0.0.0 --port=$PORT" > Procfile

# Heroku 배포
heroku create your-app-name
git push heroku master
```

### Railway
```bash
# railway.json 생성
{
  "build": {
    "builder": "nixpacks"
  },
  "deploy": {
    "startCommand": "uvicorn main:app --host 0.0.0.0 --port $PORT"
  }
}
```

### Render
```yaml
# render.yaml
services:
  - type: web
    name: fastapi-crud
    env: python
    buildCommand: "pip install -r requirements.txt"
    startCommand: "uvicorn main:app --host 0.0.0.0 --port $PORT"
```

## 📊 성능 모니터링

### 기본 메트릭스
```python
# main.py에 추가 가능한 미들웨어
import time
from fastapi import Request

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response
```

## 🔐 보안 설정

### 프로덕션 환경 권장사항
```python
# CORS 설정
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 보안 헤더
from fastapi.middleware.trustedhost import TrustedHostMiddleware

app.add_middleware(
    TrustedHostMiddleware, 
    allowed_hosts=["yourdomain.com", "*.yourdomain.com"]
)
```

## 🗃️ 데이터베이스 설정

### PostgreSQL 사용
```bash
# 환경변수
DATABASE_URL=postgresql://user:password@localhost/dbname

# 의존성 추가
pip install psycopg2-binary
```

### MySQL 사용
```bash
# 환경변수
DATABASE_URL=mysql+pymysql://user:password@localhost/dbname

# 의존성 추가
pip install pymysql
```

## 📈 확장성

### 로드 밸런싱
```bash
# Gunicorn 사용
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### 캐싱
```python
# Redis 캐싱 추가
pip install redis
```

## 🔧 문제 해결

### 자주 발생하는 문제
1. **포트 충돌**: 다른 포트 사용 (`--port 8001`)
2. **의존성 오류**: 가상환경 재생성
3. **데이터베이스 오류**: 권한 및 연결 문자열 확인
4. **CORS 오류**: 미들웨어 설정 확인

### 로그 확인
```bash
# 자세한 로그 출력
uvicorn main:app --log-level debug
```

## 📞 지원

- 이슈 리포트: [GitHub Issues](프로젝트-URL/issues)
- 문서: 현재 README.md 및 PROGRESS.md 참조
- API 문서: `/docs` 엔드포인트

---

**개발 완료일**: 2025-08-24  
**개발 방식**: Claude Code 완전 자동화  
**테스트 상태**: 10/10 통과 ✅