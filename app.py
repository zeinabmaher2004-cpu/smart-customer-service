
import streamlit as st
import requests
import json
import html

st.set_page_config(
    page_title="Smart Customer Service",
    page_icon="💜",
    layout="wide"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "count" not in st.session_state:
    st.session_state.count = 0

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif !important;
}

.stApp {
    background: #f8f5ff;
    color: #292044;
}

.block-container {
    max-width: 950px;
    padding: 1.2rem 1rem 7rem;
}

section[data-testid="stSidebar"] {
    background: #eee7ff;
    border-right: 1px solid #ded2ff;
}

section[data-testid="stSidebar"] * {
    color: #38266f !important;
}

.hero {
    background: linear-gradient(120deg,#e5d6ff,#f7edff,#e5eaff);
    border: 1px solid #d9c5ff;
    border-radius: 25px;
    padding: 25px 15px;
    text-align: center;
    margin-bottom: 18px;
    box-shadow: 0 5px 18px #6040a51a;
}

.hero .robot {
    font-size: 55px;
}

.hero h1 {
    color: #39216e;
    font-size: 28px;
    font-weight: 800;
}

.hero p {
    color: #68528f;
    font-size: 16px;
}

.status {
    background: white;
    border: 1px solid #e5dcfa;
    border-radius: 16px;
    padding: 13px;
    margin: 12px 0;
    color: #19834b;
    font-weight: 700;
}

.user-bubble {
    background: #e7dcff;
    border: 1px solid #d4c2ff;
    color: #302052;
    border-radius: 22px 22px 5px 22px;
    padding: 17px;
    margin: 12px 0 20px auto;
    max-width: 88%;
    line-height: 1.9;
    overflow-wrap: anywhere;
}

.assistant-card {
    background: white;
    border: 1px solid #e3d8ff;
    border-radius: 22px;
    padding: 18px;
    margin: 12px 0 20px;
    box-shadow: 0 5px 18px #5b3d9410;
    color: #292044;
}

.card-heading {
    background: #f0e9ff;
    color: #5733a7;
    border-radius: 15px;
    padding: 13px;
    font-size: 19px;
    font-weight: 800;
    margin-bottom: 15px;
}

.result-row {
    background: #faf8ff;
    border: 1px solid #eee8fa;
    border-radius: 13px;
    padding: 12px;
    margin: 9px 0;
    color: #30234e;
    line-height: 1.8;
}

.reply-box {
    background: #f0e9ff;
    border: 1px solid #dfd0ff;
    border-radius: 16px;
    padding: 15px;
    color: #302052;
    line-height: 2;
    margin-top: 10px;
}

.stButton button {
    background: linear-gradient(100deg,#8b54e9,#6338c5);
    color: white;
    border: 0;
    border-radius: 14px;
    font-weight: 700;
    min-height: 43px;
}

[data-testid="stChatInput"] {
    background: white;
    border: 1px solid #d9c8ff;
    border-radius: 18px;
}

[data-testid="stChatInput"] textarea {
    color: #302052 !important;
}

label, .stSelectbox label {
    color: #493574 !important;
    font-weight: 700;
}

.footer {
    text-align: center;
    color: #8979a9;
    font-size: 13px;
    padding: 18px;
}
</style>
""", unsafe_allow_html=True)


def safe(value):
    return html.escape(str(value or ""))


def show_user_message(content):
    st.markdown(
        f'<div class="user-bubble">👤 {safe(content)}</div>',
        unsafe_allow_html=True
    )


def show_analysis(data):
    category = safe(data.get("category", "غير محدد"))
    summary = safe(data.get("summary", "غير متوفر"))
    priority = safe(data.get("priority", "غير محددة"))
    reply = safe(data.get("reply", "غير متوفر"))

    st.markdown(f"""
    <div class="assistant-card">
        <div class="card-heading">🤖 💜 تم تحليل رسالتك بنجاح</div>
        <div class="result-row">🏷️ <b>تصنيف الرسالة:</b><br>{category}</div>
        <div class="result-row">📝 <b>ملخص المشكلة:</b><br>{summary}</div>
        <div class="result-row">⚠️ <b>درجة الأولوية:</b><br>{priority}</div>
        <div class="reply-box">
            💬 <b>الرد المقترح للعميل:</b><br><br>
            {reply}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.caption("📋 يمكنك نسخ الرد من المربع التالي:")
    st.code(data.get("reply", ""), language=None)


with st.sidebar:
    st.markdown("<div style='text-align:center;font-size:65px'>🤖</div>",
                unsafe_allow_html=True)
    st.markdown("## Smart Support")
    st.caption("مركز خدمة العملاء الذكي")
    st.divider()

    page = st.radio(
        "القائمة الرئيسية",
        ["💬 المحادثة", "📊 الإحصائيات", "ℹ️ حول التطبيق"]
    )

    st.divider()

    if st.button("✨ محادثة جديدة", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("### 💜")
    st.caption("خدمة أفضل تبدأ من فهم العميل")


if page == "💬 المحادثة":

    st.markdown("""
    <div class="hero">
        <div class="robot">🤖 💜</div>
        <h1>Smart Customer Service</h1>
        <h3 style="color:#59449b">مركز خدمة العملاء الذكي</h3>
        <p>معاً نقدم أفضل خدمة لعملائنا</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="status">🟢 المساعد الذكي متاح الآن</div>',
        unsafe_allow_html=True
    )

    field = st.selectbox(
        "🏬 مجال العمل",
        ["متجر إلكتروني", "شركة اتصالات",
         "مؤسسة تعليمية", "خدمات عامة", "أخرى"]
    )

    tone = st.selectbox(
        "✨ أسلوب الرد",
        ["احترافي ورسمي", "ودود ولطيف", "مختصر ومباشر"]
    )

    st.markdown("### 💬 المحادثة")

    for msg in st.session_state.messages:
        if msg["role"] == "user":
            show_user_message(msg["content"])
        else:
            show_analysis(msg["data"])

    user_message = st.chat_input("اكتب رسالة العميل هنا...")

    if user_message:
        st.session_state.messages.append({
            "role": "user",
            "content": user_message
        })

        with st.spinner("🤖 المساعد يحلل الرسالة ويجهز الرد..."):
            try:
                api_key = st.secrets["GEMINI_API_KEY"]

                prompt = f"""
أنت مساعد متخصص في خدمة العملاء.
حلل رسالة العميل التالية:
{user_message}

مجال العمل: {field}
أسلوب الرد: {tone}

أعد JSON صحيحاً باللغة العربية فقط بهذه المفاتيح:
category: تصنيف الرسالة (استفسار أو شكوى أو طلب مساعدة)
summary: ملخص المشكلة
priority: درجة الأولوية (عالية أو متوسطة أو منخفضة)
reply: رد احترافي ومناسب للعميل.

لا تضف أي كلام خارج JSON.
"""

                url = (
                    "https://generativelanguage.googleapis.com/"
                    "v1beta/models/gemini-3.5-flash-lite:generateContent"
                )

                response = requests.post(
                    url,
                    headers={"x-goog-api-key": api_key},
                    json={
                        "contents": [{
                            "parts": [{"text": prompt}]
                        }],
                        "generationConfig": {
                            "responseMimeType": "application/json"
                        }
                    },
                    timeout=60
                )

                if response.status_code != 200:
                    st.error("تعذر الاتصال بخدمة الذكاء الاصطناعي.")
                    st.caption(response.text[:1000])

                else:
                    result = response.json()
                    answer = result["candidates"][0]["content"]["parts"][0]["text"]
                    data = json.loads(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "data": data
                    })

                    st.session_state.count += 1
                    st.rerun()

            except KeyError:
                st.error("مفتاح Gemini غير موجود في Secrets.")

            except json.JSONDecodeError:
                st.error("تعذر قراءة نتيجة التحليل. حاولي مرة أخرى.")

            except Exception as e:
                st.error("حدث خطأ أثناء معالجة الرسالة.")
                st.caption(str(e))

elif page == "📊 الإحصائيات":

    st.markdown("## 📊 إحصائيات الاستخدام")

    st.metric(
        "عدد الرسائل التي تم تحليلها",
        st.session_state.count
    )

    st.info("تعرض هذه الصفحة إحصائيات جلسة الاستخدام الحالية.")

elif page == "ℹ️ حول التطبيق":

    st.markdown("""
    <div class="hero">
        <div class="robot">🤖 💜</div>
        <h1>Smart Customer Service</h1>
        <p>مساعد ذكي لتحسين تجربة خدمة العملاء.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ### 💜 أهداف التطبيق
    - تحليل رسائل العملاء.
    - تصنيف الاستفسارات والشكاوى.
    - تحديد أولوية الرسائل.
    - إعداد ردود احترافية مناسبة.
    - تسهيل التواصل مع العملاء.
    """)

st.markdown(
    '<div class="footer">Smart Customer Service • خدمة أذكى وتجربة أفضل 💜</div>',
    unsafe_allow_html=True
)
