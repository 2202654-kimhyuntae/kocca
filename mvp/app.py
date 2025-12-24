import streamlit as st
import json
from openai import OpenAI
import os
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()

# 페이지 설정
st.set_page_config(
    page_title="Culture-Link AI 2.0",
    page_icon="🎯",
    layout="wide"
)

# 타이틀
st.title("🎯 Culture-Link AI 2.0")
st.subheader("맞춤형 취업 네비게이터")
st.markdown("---")

# 기관 데이터 로드
@st.cache_data
def load_institutions():
    with open('institutions.json', 'r', encoding='utf-8') as f:
        return json.load(f)

institutions = load_institutions()

# LLM 클라이언트 초기화
def get_llm_client():
    api_key = os.getenv("UPSTAGE_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        st.error("⚠️ .env 파일에 UPSTAGE_API_KEY를 설정해주세요!")
        st.stop()
    
    return OpenAI(
        api_key=api_key,
        base_url="https://api.upstage.ai/v1/solar"
    )

# 기관 추천 함수
def get_recommendations(major, interests, experience):
    client = get_llm_client()
    
    institutions_info = "\n".join([
        f"{i+1}. {inst['name']} - 키워드: {', '.join(inst['keywords'])}, 직무: {', '.join(inst['jobs'])}"
        for i, inst in enumerate(institutions)
    ])
    
    prompt = f"""당신은 문화 공공기관 취업 전문 컨설턴트입니다.

사용자 프로필:
- 전공: {major}
- 관심 분야: {', '.join(interests)}
- 경험: {experience}

다음 기관 목록에서 이 사용자에게 가장 적합한 TOP 3를 추천하고, 각 기관별로 0-100점 점수를 매겨주세요.

기관 목록:
{institutions_info}

다음 JSON 형식으로만 답변해주세요 (다른 설명 없이):
{{
  "recommendations": [
    {{
      "name": "기관명",
      "score": 95,
      "reason": "추천 이유 (2-3문장)",
      "best_job": "가장 적합한 직무"
    }}
  ]
}}"""
    
    response = client.chat.completions.create(
        model="solar-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    
    return response.choices[0].message.content

# 로드맵 생성 함수
def generate_roadmap(institution, job, major, experience):
    client = get_llm_client()
    
    prompt = f"""당신은 취업 준비 전문 멘토입니다.

사용자 정보:
- 목표 기관: {institution}
- 목표 직무: {job}
- 전공: {major}
- 경험: {experience}

이 사용자가 {institution}의 {job} 직무에 합격하기 위한 구체적인 3개월 준비 로드맵을 만들어주세요.

다음 형식으로 작성:
## 1개월차: [주제]
- Week 1: [구체적인 활동]
- Week 2: [구체적인 활동]
- Week 3: [구체적인 활동]
- Week 4: [구체적인 활동]

## 2개월차: [주제]
- Week 5: [구체적인 활동]
- Week 6: [구체적인 활동]
- Week 7: [구체적인 활동]
- Week 8: [구체적인 활동]

## 3개월차: [주제]
- Week 9: [구체적인 활동]
- Week 10: [구체적인 활동]
- Week 11: [구체적인 활동]
- Week 12: [구체적인 활동]

💡 추가 팁: [1-2문장]"""
    
    response = client.chat.completions.create(
        model="solar-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    
    return response.choices[0].message.content

# 사이드바: 프로필 입력
with st.sidebar:
    st.header("📝 프로필 입력")
    
    major = st.text_input(
        "전공",
        value="문화콘텐츠학과",
        help="예: 문화콘텐츠학과, 경영학과, 관광학과"
    )
    
    interests = st.multiselect(
        "관심 분야 (복수 선택 가능)",
        ["게임", "관광", "영화", "출판", "공연", "방송", "음악", "웹툰"],
        default=["게임"],
        help="관심 있는 분야를 선택하세요"
    )
    
    experience = st.text_area(
        "경험 및 활동",
        value="게임 동아리 회장, 게임 기획 인턴 경험",
        height=100,
        help="동아리, 인턴, 프로젝트, 자격증 등"
    )
    
    st.markdown("---")
    analyze_btn = st.button("🔍 분석 시작", type="primary", use_container_width=True)

# 메인 영역
if not analyze_btn:
    st.info("👈 왼쪽 사이드바에서 프로필을 입력하고 '분석 시작' 버튼을 눌러주세요!")
    
    # 샘플 결과 미리보기
    with st.expander("📊 결과 미리보기 (샘플)"):
        st.markdown("""
        ### 🏆 추천 기관 TOP 3
        1. **한국콘텐츠진흥원** (95점)
        2. **한국게임학회** (88점)
        3. **영화진흥위원회** (82점)
        
        ### 📅 3개월 준비 로드맵
        - 1개월차: 포트폴리오 제작
        - 2개월차: 자소서 작성
        - 3개월차: 면접 준비
        """)

else:
    # 입력 검증
    if not major or not interests or not experience:
        st.error("⚠️ 모든 필드를 입력해주세요!")
        st.stop()
    
    # 분석 시작
    with st.spinner("🤖 AI가 프로필을 분석하고 있습니다... (약 10-15초 소요)"):
        try:
            # 1. 기관 추천
            rec_result = get_recommendations(major, interests, experience)
            
            # JSON 파싱
            import re
            json_match = re.search(r'\{.*\}', rec_result, re.DOTALL)
            if json_match:
                rec_data = json.loads(json_match.group())
            else:
                rec_data = json.loads(rec_result)
            
            st.success("✅ 분석 완료!")
            
            # 2. 추천 결과 표시
            st.markdown("## 🏆 추천 기관 TOP 3")
            
            for i, rec in enumerate(rec_data['recommendations'][:3]):
                with st.container():
                    col1, col2 = st.columns([3, 1])
                    
                    with col1:
                        st.markdown(f"### {i+1}. {rec['name']}")
                        st.markdown(f"**추천 직무**: {rec['best_job']}")
                        st.markdown(f"**추천 이유**: {rec['reason']}")
                    
                    with col2:
                        st.metric("적합도", f"{rec['score']}점")
                    
                    st.markdown("---")
            
            # 3. 로드맵 생성
            st.markdown("## 📅 3개월 준비 로드맵")
            
            top_institution = rec_data['recommendations'][0]['name']
            top_job = rec_data['recommendations'][0]['best_job']
            
            with st.spinner(f"🗓️ {top_institution} {top_job} 직무 로드맵 생성 중..."):
                roadmap = generate_roadmap(top_institution, top_job, major, experience)
                st.markdown(roadmap)
            
            # 4. 다운로드 버튼
            st.markdown("---")
            result_text = f"""# Culture-Link AI 2.0 분석 결과

## 프로필
- 전공: {major}
- 관심사: {', '.join(interests)}
- 경험: {experience}

## 추천 기관
{chr(10).join([f"{i+1}. {rec['name']} ({rec['score']}점) - {rec['best_job']}" for i, rec in enumerate(rec_data['recommendations'][:3])])}

## 3개월 준비 로드맵
{roadmap}
"""
            st.download_button(
                label="📥 결과 다운로드 (TXT)",
                data=result_text,
                file_name="culture_link_result.txt",
                mime="text/plain"
            )
            
        except Exception as e:
            st.error(f"❌ 오류 발생: {str(e)}")
            st.info("API 키를 확인하거나 잠시 후 다시 시도해주세요.")

# 푸터
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>Culture-Link AI 2.0 | Powered by Upstage Solar API</p>
</div>
""", unsafe_allow_html=True)
