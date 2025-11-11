# 1. 더 가벼운 slim 버전의 이미지를 기반으로 합니다.
FROM python:3.11-slim

# 2. 환경 변수 설정
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# 3. 작업 디렉토리 설정
WORKDIR /app

# 4. OS 패키지 설치
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# 5. Python 패키지 설치
COPY requirements.txt .
RUN pip install --upgrade pip \
    && pip install \
        --trusted-host pypi.org \
        --trusted-host files.pythonhosted.org \
        --no-cache-dir -r requirements.txt

# 6. (★★★ 변경점 ★★★)
# 80번 포트 사용을 위해 non-root 사용자 생성(RUN addgroup...) 및
# 파일 소유권 변경(RUN chown...), 사용자 전환(USER app) 3줄을 제거합니다.
# 컨테이너는 이제 기본 사용자인 'root'로 실행됩니다.

# 7. 나머지 애플리케이션 코드를 복사
COPY . .

# 8. (★★★ 변경점 ★★★)
# 앱이 80번 포트를 사용함을 명시
EXPOSE 80

# 9. (★★★ 변경점 ★★★)
# Gunicorn을 80번 포트(http)로 실행 (root 권한으로 실행)
CMD ["gunicorn", "--workers", "4", "--bind", "0.0.0.0:80", "app:app"]