import json
from flask import Flask, jsonify

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False  # 한글 출력을 위해 설정
# --- 0. 프로젝트 데이터 (실용적 근거 수정) ---
# 주제("게임")와 일치하도록 'rationale' 내용을 수정했습니다.
project_data = {
    "main": {
        "title": "클라우드 컴퓨팅 기반 캡스톤 프로젝트",
        "subject": "게임",
        "team": ["이어진", "신우철", "홍요아"]
    },
    "subject": {
        "title": "게임",
        "goal": "게임의 몰입감을 극대화하고 사용자 경험을 향상시키는 AI 기반 시스템 개발"
    },
    "rationale": {
        "problem": "기존 게임들은 플레이어에게 일방적인 경험을 제공하여 쉽게 지루함을 느낌.",
        "necessity": "개인화된 경험과 도전을 제공하여 플레이어의 몰입감을 높일 새로운 AI 기반 시스템이 필요함.",
        "value": "플레이어 만족도 향상 및 게임 리텐션(잔존율) 증가에 기여."
    },
    "features": [
        "AI 기반 플레이어 행동 분석 및 패턴 인식",
        "맞춤형 난이도 및 퀘스트 동적 조절",
        "실시간 AI NPC 상호작용",
        "플레이 데이터 시각화 및 피드백 리포트 제공"
    ],
    "environment": {
        "language": "Python, JavaScript",
        "framework": "Flask, React.js",
        "deployment": "AWS EC2, Docker, (선택) ECS",
        "tools": "Git, GitHub"
    },
    "team": [
        {"name": "이어진", "role": "팀장, 백엔드 개발 (API, AI 모델 연동)", "features": "AI 모델 서빙, API 설계"},
        {"name": "신우철", "role": "프론트엔드 개발 (UI/UX, API 연동)", "features": "플레이어 대시보드, 게임 UI"},
        {"name": "홍요아", "role": "AI 모델 개발, 데이터 분석", "features": "플레이어 행동 분석 모델, 퀘스트 추천 알고리즘"}
    ]
}


# --- 1. HTML 레이아웃 헬퍼 함수 ---
# 모든 웹 페이지에서 공통으로 사용할 HTML 레이아웃입니다.
def _get_html_layout(title, content_html):
    """공통 HTML 레이아웃을 생성합니다."""
    
    # 네비게이션 링크 (이미지 레이아웃 기반)
    nav_links = """
        <a href="/">메인</a> |
        <a href="/subject">작품주제</a> |
        <a href="/rationale">실용적 근거</a> |
        <a href="/features">핵심기능</a> |
        <a href="/environment">구현환경</a> |
        <a href="/team">팀 구성 및 역할</a>
    """
    
    # API 링크 (이미지 레이아웃 기반)
    api_links = """
        <p><b>API (JSON):</b> 
        <a href="/api/main">/api/main</a>, 
        <a href="/api/subject">/api/subject</a>, 
        <a href="/api/rationale">/api/rationale</a>, 
        <a href="/api/features">/api/features</a>, 
        <a href="/api/environment">/api/environment</a>, 
        <a href="/api/team">/api/team</a>
        </p>
    """
    
    # 간단한 CSS 스타일
    style = """
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; margin: 2em; line-height: 1.6; background-color: #f8f9fa; }
        .container { max-width: 800px; margin: 0 auto; padding: 2em; background-color: #ffffff; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }
        h1, h2 { color: #333; border-bottom: 2px solid #eee; padding-bottom: 5px; }
        h1 a { color: black; text-decoration: none; }
        nav { margin-bottom: 1.5em; background-color: #f1f1f1; padding: 1em; border-radius: 5px; }
        nav a { color: #0056b3; text-decoration: none; font-weight: 500; margin-right: 10px; }
        nav a:hover { text-decoration: underline; }
        .content { margin-top: 1.5em; }
        .api-footer { margin-top: 2em; padding-top: 1.5em; border-top: 1px solid #ccc; font-size: 0.9em; color: #555; }
        ul { list-style-type: disc; padding-left: 25px; }
        li { margin-bottom: 0.5em; }
    </style>
    """
    
    # HTML 전체 구조 반환
    return f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{title} - 캡스톤 프로젝트</title>
        {style}
    </head>
    <body>
        <div class="container">
            <h1><a href="/">캡스톤 프로젝트 소개</a></h1>
            <nav>
                {nav_links}
            </nav>
            <main class="content">
                <h2>{title}</h2>
                {content_html}
            </main>
            <footer class="api-footer">
                {api_links}
            </footer>
        </div>
    </body>
    </html>
    """

# --- 2. 웹 페이지 라우트 (총 6개) ---

@app.get("/")
def serve_main():
    """메인 페이지"""
    data = project_data["main"]
    team_members = ", ".join(data["team"])
    content = f"""
        <p><b>프로젝트 제목:</b> {data['title']}</p>
        <p><b>주제:</b> {data['subject']}</p>
        <p><b>팀원:</b> {team_members}</p>
    """
    return _get_html_layout("메인 페이지", content)

@app.get("/subject")
def serve_subject():
    """작품주제 페이지"""
    data = project_data["subject"]
    content = f"""
        <p><b>주제:</b> {data['title']}</p>
        <p><b>목표:</b> {data['goal']}</p>
    """
    return _get_html_layout("작품주제", content)

@app.get("/rationale")
def serve_rationale():
    """실용적 근거 페이지"""
    data = project_data["rationale"]
    content = f"""
        <p><b>문제 인식:</b> {data['problem']}</p>
        <p><b>필요성:</b> {data['necessity']}</p>
        <p><b>실용적 가치:</b> {data['value']}</p>
    """
    return _get_html_layout("실용적 근거", content)

@app.get("/features")
def serve_features():
    """핵심기능 페이지"""
    features_list = "".join([f"<li>{item}</li>" for item in project_data["features"]])
    content = f"<ul>{features_list}</ul>"
    return _get_html_layout("핵심기능", content)

@app.get("/environment")
def serve_environment():
    """구현환경 페이지"""
    data = project_data["environment"]
    content = f"""
        <ul>
            <li><b>개발 언어:</b> {data['language']}</li>
            <li><b>프레임워크:</b> {data['framework']}</li>
            <li><b>배포:</b> {data['deployment']}</li>
            <li><b>버전 관리:</b> {data['tools']}</li>
        </ul>
    """
    return _get_html_layout("구현환경", content)

@app.get("/team")
def serve_team():
    """팀 구성 및 역할 페이지"""
    team_list = ""
    for member in project_data["team"]:
        team_list += f"<li><b>{member['name']} ({member['role']}):</b> {member['features']}</li>"
    content = f"<ul>{team_list}</ul>"
    return _get_html_layout("팀 구성 및 역할", content)


# --- 3. API 엔드포인트 (기존 코드 유지) ---

@app.get("/api/main")
def get_main():
    return jsonify(project_data["main"])

@app.get("/api/subject")
def get_subject():
    return jsonify(project_data["subject"])

@app.get("/api/rationale")
def get_rationale():
    return jsonify(project_data["rationale"])

@app.get("/api/features")
def get_features():
    return jsonify(project_data["features"])

@app.get("/api/environment")
def get_environment():
    return jsonify(project_data["environment"])

@app.get("/api/team")
def get_team():
    return jsonify(project_data["team"])

# --- 4. 앱 실행 ---
if __name__ == "__main__":
    # Dockerfile에서 EXPOSE 80을 사용했으므로 포트를 80으로 변경합니다.
    app.run(host="0.0.0.0", port=80, debug=False)