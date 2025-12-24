---
marp: true
theme: gaia
class: lead
backgroundColor: #000000
color: #ffffff
backgroundImage: url('images/title.png')
paginate: true
style: |
  section {
    font-family: 'Arial', sans-serif;
    text-shadow: 2px 2px 4px #000000;
  }
  h1 {
    font-size: 3em;
    color: #00ffff;
    text-transform: uppercase;
  }
  h2 {
    color: #ffcc00;
  }
---

# Culture-Link AI 2.0
## 맞춤형 취업 네비게이터
### "당신의 전공과 경험으로, 최적의 문화 공공기관을 찾아드립니다"

---

![bg brightness:0.3](images/problem.png)

## The Problem
### "취업 준비, 3가지 고통"

1. **방향성 부재**: "내 전공으로 어디에 지원할 수 있지?"
2. **정보 분산**: 10개 사이트를 돌아다니며 공고 확인
3. **준비 막막함**: "합격하려면 지금부터 뭘 해야 하지?"

---

![bg brightness:0.3](images/solution.png)

## The Solution: **2-Track 통합 시스템**

### Track 1: AI 네비게이터 (NEW!)
- 전공·경험 입력 → **맞춤형 기관 TOP 5 추천**
- 역량 갭 분석 → **3개월 준비 로드맵 자동 생성**

### Track 2: Culture-Link (강화)
- 실시간 공고 통합 + HWP 파싱
- RAG 기반 챗봇

---

## How It Works: **사용자 여정**

### Step 1: 프로필 입력
```
전공: 문화콘텐츠학과
관심사: 게임 기획, 마케팅
경험: 게임 동아리 회장, 인턴 경험
```

### Step 2: AI 분석 (30초)
- LLM이 프로필을 자연어로 이해
- 50개 공공기관 DB와 매칭

---

## Step 3: 추천 결과

### 기관 TOP 5
1. 🥇 **한국콘텐츠진흥원** (95점) - 게임 산업 지원
2. 🥈 **넥슨재단** (88점) - 게임 문화 확산
3. 🥉 **한국게임학회** (82점) - 게임 연구

### 직무 매칭
- **최적 직무**: 게임 기획 / 콘텐츠 마케팅
- **적합도**: 전공 90% + 경험 85% = **종합 88점**

---

## Step 4: 역량 갭 분석

| 요구 역량 | 내 역량 | 갭 |
|:---|:---|:---|
| 기획력 | 80% | ✅ 충분 |
| 데이터 분석 | 40% | ⚠️ 보완 필요 |
| 영어 | 60% | 🔶 보통 |

**AI 조언**: "데이터 분석 역량을 보완하세요. Python 기초 강의 추천합니다."

---

## Step 5: 3개월 로드맵

**📅 1개월차**: 포트폴리오 제작
- 게임 기획서 작성 프로젝트
- Unity 프로토타입 개발

**📅 2개월차**: 자소서 작성
- AI 첨삭 기능 제공
- 합격 자소서 예시 분석

**📅 3개월차**: 면접 준비
- 예상 질문 30개 제공
- **AI 면접 시뮬레이터** ⭐

---

## 🎤 AI 면접 시뮬레이터
### "실전처럼 연습하세요"

**핵심 기능**
1. 🗣️ **음성 인식 면접**: 실제로 말하면서 연습
2. 🤖 **AI 면접관**: 기관별 실제 질문 30개
3. 📊 **실시간 피드백**: 답변 평가 + 말하기 속도 분석
4. 🥽 **VR/앱 모드**: 실제 면접장 분위기 재현

**사용 예시**
```
AI: "한국 관광의 가장 큰 강점은?"
사용자: [음성 답변]
피드백: ✅ 8/10점 | ⚠️ 속도 빠름 | 💡 통계 추가 권장
```

---

![bg brightness:0.3](images/tech.png)

## Core Technology

### Track 1: LLM 기반 매칭
- **Upstage Solar API**: 프로필 분석 & 로드맵 생성
- **매칭 알고리즘**: `Score = (전공 × 0.4) + (경험 × 0.4) + (관심사 × 0.2)`

### Track 2: RAG 기반 검색
- **HWP/PDF 파싱**: 숨겨진 우대사항 추출
- **ChromaDB**: 로컬 벡터 검색

---

![bg brightness:0.3](images/architecture.png)

## System Architecture

```
[사용자 입력] → [LLM 분석] → [매칭 엔진] → [추천 결과]
                    ↓
              [기관 DB 50개]
                    ↓
         [실시간 공고 크롤링] → [RAG 챗봇]
```

---

## Success Metrics

| 지표 | 목표 | 의미 |
|:---|:---|:---|
| **추천 정확도** | 80% | TOP 5에 실제 지원 기관 포함 |
| **로드맵 완료율** | 60% | 3개월 계획 끝까지 수행 |
| **합격률** | 1.5배 | 일반 대비 합격률 향상 |

---

## Why Culture-Link AI 2.0?

### Before
- ❌ "어디에 지원할지 모르겠어"
- ❌ 10시간 동안 사이트 순회
- ❌ "뭘 준비해야 할지 막막해"

### After
- ✅ **30초 만에 맞춤 추천**
- ✅ **1시간 만에 공고 확인**
- ✅ **3개월 로드맵 자동 생성**

---

## Roadmap

**Phase 1 (해커톤)**: MVP
- 5개 기관 + 기본 추천

**Phase 2 (1-3개월)**: 확장
- 50개 기관 + 실시간 크롤링

**Phase 3 (6개월)**: 플랫폼화
- 커뮤니티 + B2B (대학)
- **AI 면접 시뮬레이터** (음성 + VR)

---

# Thank You
## Culture-Link AI 2.0

**"당신의 꿈을 데이터로 연결합니다"**

*Personalized Career Navigator for Cultural Public Institutions*
