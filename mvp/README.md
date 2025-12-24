# Culture-Link AI 2.0 MVP 실행 가이드

## 1. 환경 설정

### 1-1. 가상환경 생성 및 활성화
```bash
cd c:\Users\lg\OneDrive\바탕 화면\해커톤\kocca\mvp
python -m venv venv
venv\Scripts\activate
```

### 1-2. 패키지 설치
```bash
pip install -r requirements.txt
```

### 1-3. API 키 설정
`.env` 파일을 열고 Upstage API 키를 입력하세요:
```
UPSTAGE_API_KEY=실제_API_키_입력
```

## 2. 실행

```bash
streamlit run app.py
```

브라우저가 자동으로 열리면서 `http://localhost:8501`에 앱이 실행됩니다.

## 3. 사용 방법

1. **왼쪽 사이드바**에서 프로필 입력:
   - 전공 입력
   - 관심 분야 선택
   - 경험 입력

2. **"분석 시작" 버튼** 클릭

3. **결과 확인**:
   - 추천 기관 TOP 3
   - 각 기관별 점수 및 추천 이유
   - 3개월 준비 로드맵

4. **결과 다운로드**: 하단의 "결과 다운로드" 버튼으로 TXT 파일 저장

## 4. 시연 시나리오

### 시나리오 1: 게임 기획 전공자
- 전공: 문화콘텐츠학과
- 관심사: 게임
- 경험: 게임 동아리 회장, 게임 기획 인턴 경험

**예상 결과**: 한국콘텐츠진흥원 1위 추천

### 시나리오 2: 관광 마케팅 전공자
- 전공: 관광학과
- 관심사: 관광, 마케팅
- 경험: 여행사 인턴, 관광 마케팅 프로젝트

**예상 결과**: 한국관광공사 1위 추천

## 5. 문제 해결

### API 키 오류
- `.env` 파일에 올바른 API 키가 입력되었는지 확인
- Upstage Console에서 API 키 재발급

### 패키지 설치 오류
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 포트 충돌
```bash
streamlit run app.py --server.port 8502
```
