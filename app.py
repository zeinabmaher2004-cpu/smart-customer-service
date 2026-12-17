
import streamlit as st
import requests
import json

st.set_page_config(
    page_title="Smart Customer Service",
    page_icon="🤖",
    layout="wide"
)

# إعداد المحادثة
if "messages" not in st.session_state:
    st.session_state.messages = []

if "count" not in st.session_state:
    st.session_state.count = 0

# التصميم
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif !important;
}

.stApp {
    background: linear-gradient(135deg,#f8f5ff,#eee9ff);
    color: #282052;
}

.block-container {
    max-width: 1100px;
    padding: 1.5rem 1rem 2rem;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#302568,#40317e);
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

.hero {
    background: linear-gradient(110deg,#e8ddff,#f8f4ff,#e5eaff);
    border: 1px solid #d7c8ff;
    border-radius: 26px;
    padding: 25px;
    margin-bottom: 22px;
    text-align: center;
    box-shadow: 0 5px 18px #6d50a51a;
}

.hero h1 {
    color: #302568;
    font-size: 30px;
    font-weight: 800;
}

.hero p {
    color: #5b4a91;
    font-size: 17px;
}

.status {
    background: white;
    border: 1px solid #e5dcff;
    border-radius: 15px;
    padding: 14px;
    color: #268b59;
    margin-bottom: 15px;
}

.stChatMessage {
    background: white;
    border: 1px solid #e4dcff;
    border-radius: 20px;
    padding: 12px;
    box-shadow: 0 4px 12px #48307812;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    background: white;
    border: 1px solid #d8caff;
    border-radius: 18px;
}

.stButton button {
    background: linear-gradient(100deg,#7951df,#5935c0);
    color: white;
    border: none;
    border-radius: 13px;
    font-weight: bold;
    min-height: 43px;
}

.result-card {
    background: #f8f5ff;
    border: 1px solid #e0d5ff;
    border-radius: 16px;
    padding: 15px;
    margin: 10px 0;
}

.result-title {
    color: #5b3db0;
    font-weight: bold;
    font-size: 17px;
}

.footer-note {
    color: #75689c;
    text-align: center;
    font-size: 13px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)

# القائمة الجانبية
with st.sidebar:
    st.markdown("<div style='text-align:center;font-size:65px'>🤖</div>",
                unsafe_allow_html=True)
    st.markdown("<h2 style='text-align:center'>Smart Support</h2>",
                unsafe_allow_html=True)
    st.markdown("<p style='text-align:center'>مركز خدمة العملاء الذكي</p>",
                unsafe_allow_html=True)
    st.divider()

    page = st.radio(
        "القائمة الرئيسية",
        ["💬 المحادثة", "📊 الإحصائيات", "ℹ️ حول التطبيق"]
    )

    st.divider()

    if st.button("✨ محادثة جديدة", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("""
    <div style="text-align:center;padding-top:30px">
    <div style="font-size:45px">🎧</div>
    <p>خدمة أفضل تبدأ من فهم العميل 💜</p>
    </div>
    """, unsafe_allow_html=True)

# صفحة المحادثة
if page == "💬 المحادثة":

    st.markdown("""
    <div class="hero">
        <div style="font-size:55px">🤖 💜</div>
        <h1>Smart Customer Service</h1>
        <h3 style="color:#59449b">مركز خدمة العملاء الذكي</h3>
        <p>معاً نقدم أفضل خدمة لعملائنا</p>
    </div>
    """, unsafe_allow_html=True)

    top1, top2 = st.columns([3, 1])

    with top1:
        st.markdown(
            '<div class="status">🟢 المساعد الذكي متاح الآن</div>',
            unsafe_allow_html=True
        )

    with top2:
        if st.button("🗑️ مسح المحادثة", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    field = st.selectbox(
        "🏬 مجال العمل",
        ["متجر إلكتروني", "شركة اتصالات",
         "مؤسسة تعليمية", "خدمات عامة", "أخرى"]
    )

    tone = st.selectbox(
        "✨ أسلوب الرد",
        ["احترافي ورسمي", "ودود ولطيف", "مختصر ومباشر"]
    )

    # عرض المحادثة السابقة
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            if msg.get("type") == "analysis":
                st.markdown("**🤖 نتيجة تحليل الرسالة**")
                st.markdown(msg["content"])
            else:
                st.write(msg["content"])

    # رسالة العميل
    user_message = st.chat_input("اكتب رسالة العميل هنا...")

    if user_message:
        st.session_state.messages.append({
            "role": "user",
            "content": user_message
        })

        with st.chat_message("user"):
            st.write(user_message)

        with st.chat_message("assistant"):
            with st.spinner("🤖 المساعد يحلل الرسالة ويجهز الرد..."):

                try:
                    api_key = st.secrets["GEMINI_API_KEY"]

                    prompt = f"""
أنت مساعد متخصص في خدمة العملاء.

حلل رسالة العميل التالية:
{user_message}

مجال العمل: {field}
أسلوب الرد: {tone}

أعد النتيجة باللغة العربية بصيغة JSON صحيحة فقط،
دون استخدام علامات Markdown.

استخدم المفاتيح التالية:
category: نوع الرسالة (استفسار أو شكوى أو طلب مساعدة)
summary: ملخص المشكلة
priority: درجة الأولوية (عالية أو متوسطة أو منخفضة)
reply: رد احترافي ومناسب للعميل

اجعل الرد ودوداً وواضحاً ومهنياً.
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
                            }]
                        },
                        timeout=60
                    )

                    if response.status_code != 200:
                        st.error("تعذر الاتصال بخدمة الذكاء الاصطناعي.")
                        st.caption(response.text[:1000])

                    else:
                        result = response.json()
                        answer = result["candidates"][0]["content"]["parts"][0]["text"]

                        answer = answer.replace("```json", "")
                        answer = answer.replace("```", "").strip()

                        data = json.loads(answer)

                        category = data.get("category", "غير محدد")
                        summary = data.get("summary", "غير متوفر")
                        priority = data.get("priority", "غير محددة")
                        reply = data.get("reply", "غير متوفر")

                        st.markdown("### 💜 تم تحليل رسالتك")

                        st.markdown("**🏷️ تصنيف الرسالة**")
                        st.info(category)

                        st.markdown("**📝 ملخص المشكلة**")
                        st.write(summary)

                        st.markdown("**⚠️ درجة الأولوية**")
                        st.warning(priority)

                        st.markdown("### 💬 الرد المقترح")
                        st.success(reply)

                        st.markdown("**📋 انسخي الرد من هنا:**")
                        st.code(reply, language=None)

                        analysis_text = (
                            f"**تصنيف الرسالة:** {category}\n\n"
                            f"**ملخص المشكلة:** {summary}\n\n"
                            f"**درجة الأولوية:** {priority}\n\n"
                            f"**الرد المقترح:** {reply}"
                        )

                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": analysis_text,
                            "type": "analysis"
                        })

                        st.session_state.count += 1

                except KeyError:
                    st.error("مفتاح Gemini غير موجود في إعدادات Secrets.")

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
        <div style="font-size:55px">🤖</div>
        <h1>Smart Customer Service</h1>
        <p>مساعد ذكي لتحسين تجربة خدمة العملاء.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ### 💜 أهداف التطبيق
    - تحليل رسائل العملاء.
    - تصنيف الاستفسارات والشكاوى.
    - تحديد أولوية الرسائل.
    - إعداد ردود احترافية.
    - تسهيل عملية التواصل مع العملاء.
    """)

st.markdown(
    '<div class="footer-note">Smart Customer Service • خدمة أذكى وتجربة أفضل 💜</div>',
    unsafe_allow_html=True
)
