
import streamlit as st
import requests
import json

st.set_page_config(
    page_title="Smart Customer Service",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif;
}
.stApp {
    background: #101827;
    color: #f1f5f9;
}
.block-container {
    max-width: 950px;
    padding-top: 2rem;
}
section[data-testid="stSidebar"] {
    background: #172438;
    border-right: 1px solid #263b55;
}
.header {
    background: linear-gradient(120deg,#183c59,#176b70);
    padding: 24px;
    border-radius: 20px;
    margin-bottom: 22px;
}
.header h1 {
    color: white;
    font-size: 27px;
}
.header p {
    color: #d5f8f4;
}
.info {
    background: #1b2b40;
    border: 1px solid #304760;
    padding: 17px;
    border-radius: 16px;
    margin: 12px 0;
}
.stButton button {
    background: #12a89b;
    color: white;
    border: none;
    border-radius: 12px;
    width: 100%;
    font-weight: bold;
    min-height: 45px;
}
.stChatInput textarea {
    background: #1b2b40;
    color: white;
}
h2, h3 {
    color: #70e0d5;
}
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "count" not in st.session_state:
    st.session_state.count = 0

with st.sidebar:
    st.markdown("# 🤖")
    st.markdown("## Smart Support")
    st.caption("مركز خدمة العملاء الذكي")
    st.divider()

    page = st.radio(
        "القائمة",
        ["💬 المحادثة", "📊 الإحصائيات", "ℹ️ حول التطبيق"]
    )

    st.divider()

    if st.button("🗑️ محادثة جديدة"):
        st.session_state.messages = []
        st.rerun()

    st.caption("خدمة أفضل تبدأ من فهم العميل 💚")

if page == "💬 المحادثة":

    st.markdown("""
    <div class="header">
        <h1>🤖 Smart Customer Service</h1>
        <p>أهلاً بك في مركز خدمة العملاء الذكي</p>
        <p>نحلل رسائل العملاء ونساعدك في إعداد ردود احترافية.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 💬 محادثة الدعم")

    st.markdown("""
    <div class="info">
    🟢 <b>المساعد الذكي متاح</b><br>
    اكتب رسالة العميل وسأساعدك في فهمها والرد عليها.
    </div>
    """, unsafe_allow_html=True)

    field = st.selectbox(
        "مجال العمل",
        ["متجر إلكتروني", "شركة اتصالات", "مؤسسة تعليمية",
         "خدمات عامة", "أخرى"]
    )

    tone = st.selectbox(
        "أسلوب الرد",
        ["احترافي ورسمي", "ودود ولطيف", "مختصر ومباشر"]
    )

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_message = st.chat_input("اكتب رسالة العميل هنا...")

    if user_message:
        st.session_state.messages.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):
            st.write(user_message)

        with st.chat_message("assistant"):
            with st.spinner("جاري تحليل الرسالة وإعداد الرد..."):
                try:
                    api_key = st.secrets["GEMINI_API_KEY"]

                    prompt = f"""
                    أنت مساعد محترف لخدمة العملاء.
                    حلل رسالة العميل التالية:
                    {user_message}

                    مجال العمل: {field}
                    أسلوب الرد: {tone}

                    أعد إجابة باللغة العربية تشمل:
                    تصنيف الرسالة (استفسار أو شكوى أو طلب مساعدة)،
                    ملخص المشكلة، درجة الأولوية، ورداً احترافياً
                    مناسباً للعميل.

                    اجعل الرد واضحاً ومهذباً.
                    """

                    response = requests.post(
                        "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
                        headers={"x-goog-api-key": api_key},
                        json={
                            "contents": [{
                                "parts": [{"text": prompt}]
                            }]
                        },
                        timeout=60
                    )

                    if response.status_code == 200:
                        result = response.json()
                        answer = result["candidates"][0]["content"]["parts"][0]["text"]

                        st.write(answer)

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer
                        })
                        st.session_state.count += 1

                    else:
                        st.error("تعذر الاتصال بخدمة الذكاء الاصطناعي.")
                        st.caption(response.text[:500])

                except KeyError:
                    st.error("مفتاح Gemini غير موجود في Secrets.")
                except Exception as e:
                    st.error("حدث خطأ أثناء معالجة الرسالة.")
                    st.caption(str(e))

elif page == "📊 الإحصائيات":

    st.markdown("## 📊 إحصائيات المحادثات")

    st.metric(
        "عدد الرسائل التي تم تحليلها",
        st.session_state.count
    )

    st.info("تعرض هذه الصفحة إحصائيات جلسة الاستخدام الحالية.")

elif page == "ℹ️ حول التطبيق":

    st.markdown("## ℹ️ حول التطبيق")

    st.markdown("""
    <div class="info">
    <h3>Smart Customer Service</h3>
    <p>
    تطبيق يستخدم الذكاء الاصطناعي للمساعدة في خدمة العملاء
    من خلال تحليل الرسائل وتصنيفها وإعداد ردود مناسبة.
    </p>
    </div>
    """, unsafe_allow_html=True)
