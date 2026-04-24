import streamlit as st
from agents.graph import create_healthcare_graph
from langchain_core.messages import HumanMessage

st.set_page_config(page_title="RK Health Agent", page_icon="🏥", layout="wide")

@st.cache_resource
def load_graph():
    return create_healthcare_graph()

graph = load_graph()

# Custom CSS
st.markdown("""
<style>
    body {
        background: radial-gradient(circle at top left, rgba(126, 81, 255, 0.18), transparent 22%),
                    radial-gradient(circle at bottom right, rgba(144, 96, 255, 0.12), transparent 22%),
                    linear-gradient(180deg, #fbf8ff 0%, #f5f2ff 100%);
        color: #241f4a;
    }
    .welcome-card {
        max-width: 680px;
        margin: 16px auto 28px;
        background: rgb(255 255 255);
        border: 1px solid rgba(126, 183, 255, 0.45);
        border-radius: 28px;
        padding: 28px 32px;
        box-shadow: 0 14px 36px rgba(120, 122, 255, 0.08);
        backdrop-filter: blur(20px);
    }
    .welcome-card h1 {
        margin: 0;
        font-size: 32px;
        color: #1e1d2b;
    }
    .welcome-card h3 {
        margin: 10px 0 8px;
        font-size: 18px;
        color: #1e1d2b;
    }
    .welcome-card p {
        margin: 0;
        color: #33334a;
        font-size: 15px;
        line-height: 1.7;
    }
    .welcome-card .label {
        font-weight: 700;
        color: #1e1d2b;
        margin-bottom: 6px;
    }
    .stTextInput>div>div>input {
        background: rgba(255, 255, 255, 0.92);
        border-radius: 16px;
        border: 1px solid #b0d6ff;
        color: #1e1d2b;
    }
    .stTextInput>div>label {
        color: #1e1d2b;
    }
    .stButton>button {
        border-radius: 18px;
        padding: 12px 24px;
        font-weight: 700;
        background: #5e7cff;
        color: white;
        border: none;
    }
    .stTextInput>div>div>input:focus {
        border-color: #7eb7ff;
        box-shadow: 0 0 0 4px rgba(126, 183, 255, 0.18);
    }
    .stInfo, .stSuccess, .stWarning {
        border-radius: 18px;
    }
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "insurance_id" not in st.session_state:
    st.session_state.insurance_id = ""
if "mobile_number" not in st.session_state:
    st.session_state.mobile_number = ""
if "verified" not in st.session_state:
    st.session_state.verified = False

st.title("🤖 RK Health Insurance Agent - Hyderabad")

st.markdown("""
<div class="welcome-card">
  <h1>Welcome to RK Health</h1>
  <h3>Your RK Insurance Assistant</h3>
  <p>Enter your Insurance ID and Mobile Number below, then click Verify. After verification, you can start the chat.</p>
</div>
""", unsafe_allow_html=True)

st.text_input("Insurance ID", key="insurance_id", placeholder="123456789")
st.text_input("Mobile Number", key="mobile_number", placeholder="Enter mobile number")

if st.button("Verify"):
    if st.session_state.insurance_id.strip() and st.session_state.mobile_number.strip():
        st.session_state.verified = True
        st.success("Verified successfully. You can now start the chat below.")
    else:
        st.error("Please enter both Insurance ID and Mobile Number to verify.")

if st.session_state.verified:
    st.info("Your Insurance ID is verified. Ask about RK Health coverage and hospitals below.")
    st.markdown("---")
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"], unsafe_allow_html=True)

    if prompt := st.chat_input("How can I help you today?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        prompt_lower = prompt.lower()
        disease_terms = ["brain stroke", "brain", "stroke", "kidney failure", "kidney", "brain tumor", "tumor", "cancer"]
        policy_terms = ["insurance", "policy", "pol", "coverage", "claim", "help", "admit", "hospital"]

        if any(kw in prompt_lower for kw in policy_terms) and not any(kw in prompt_lower for kw in disease_terms):
            response = "🤖 I can help with RK Health Insurance hospital coverage. Please specify a condition like brain stroke, kidney failure, or brain tumor in Hyderabad so I can assist you better."
            with st.chat_message("assistant"):
                st.markdown(response)
        else:
            with st.chat_message("assistant"):
                with st.spinner("🔄 Processing through 6 agents..."):
                    try:
                        result = graph.invoke({"messages": [HumanMessage(content=prompt)], "intent_valid": True, "disease": "", "location": "", "hospitals": [], "current_hospital_idx": 0, "coverage_results": [], "best_hospital": {}, "final_response": ""})
                        response = result.get("final_response", "Error processing request")
                    except Exception as e:
                        response = f"Error: {str(e)}"
                    
                    st.markdown(response, unsafe_allow_html=True)

        st.session_state.messages.append({"role": "assistant", "content": response})
else:
    st.info("Enter your details and press Verify to open the RK Health chat.")

st.markdown("---")
st.markdown("*Powered by RK Health Insurance AI | Multi-Agent RAG System | Hyderabad Optimized*")
