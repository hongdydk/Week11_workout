# 캡스톤 프로젝트 소개 웹 (AWS ECS + Docker)

본 저장소는 2025학년도 2학기 클라우드 컴퓨팅 11주차 과제입니다.
Flask와 Docker를 기반으로 캡스톤 프로젝트 소개 페이지와 API를 제공하며, AWS ECS(Fargate)를 통해 배포되었습니다.

## 1. 작품주제 (Subject)

* **제목:** 클라우드 컴퓨팅 기반 캡스톤 프로젝트
* **요약:** 게임의 몰입감을 극대화하고 사용자 경험을 향상시키는 게임 개발

## 2. 실용적 근거 (Rationale)

* **문제:** 기존 게임들은 플레이어에게 일방적인 경험을 제공하여 쉽게 지루함을 느낌.
* **근거(필요성):** 개인화된 경험과 도전을 제공하여 플레이어의 몰입감을 높일 새로운 시스템이 필요함.
* **기대 가치:** 플레이어 만족도 향상 증가에 기여.

## 3. 핵심기능 (Features)

액션 턴제 알피지
## 4. 구현환경 (Environment)

* **Front-End:** React.js
* **Back-End:** Python, Flask, Gunicorn
* **Runtime:** Docker
* **Deploy(배포):** AWS ECS (Fargate)
* **Tools:** Git, GitHub

## 5. 팀원 구성 및 역할 (Team)

| 이름 | 역할 | 담당 기능 |
| :--- | :--- | :--- |
| 이어진 | 팀장, 백엔드 개발 | AI 모델 서빙, API 설계 |
| 신우철 | 프론트엔드 개발 | 플레이어 대시보드, 게임 UI |
| 홍요아 | AI 모델 개발, 데이터 분석 | 플레이어 행동 분석 모델, 퀘스트 추천 알고리즘 |

## 6. 실행 방법 (Run)

### 로컬에서 실행 시 (Docker Compose)

```bash
# Dockerfile, docker-compose.yml이 있는 디렉토리에서 실행
docker compose up --build -d
