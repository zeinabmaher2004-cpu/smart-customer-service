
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
    background: linear-gradient(135deg,#06142f,#071d3d,#08132b);
    color: white;
}
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}
section[data-testid="stSidebar"] {
    background: #071a36;
    border-right: 1px solid #174c7d;
}
.hero {
    background: linear-gradient(110deg,#075985,#123b78,#14245c);
    border: 1px solid #168cb7;
    border-radius: 28px;
    padding: 35px;
    text-align: center;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 36px;
    font-weight: 800;
}
.hero p {
    color: #b9f5ff;
    font-size: 19px;
}
.service {
    padding: 24px 12px;
    border-radius: 22px;
    text-align: center;
    color: white;
    font-size: 21px;
    font-weight: bold;
    min-height: 125px;
}
.purple {background: linear-gradient(135deg,#7044d8,#4824a5);}
.teal {background: linear-gradient(135deg,#079eaa,#086b82);}
.blue {background: linear-gradient(135deg,#1678db,#0744a0);}
.panel {
    background: #0c2346;
    border: 1px solid #28538a;
    border-radius: 22px;
    padding: 22px;
    margin-top: 18px;
}
h2, h3 {color: #65e8f5;}
.stButton>button {
    background: linear-gradient(90deg,#08bfc9,#6844e8);
    color: white;
    border: 0;
    border-radius: 14px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
}
.stTextArea textarea, .stSelectbox div[data-baseweb="select"] {
    background-color: #102b50;
    color: white;
    border-radius: 12px;
}
label, p, span {color: white;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🤖")
    st.markdown("### Smart Customer Service")
    st.markdown("---")
    page = st.radio(
        "القائمة الرئيسية",
        ["🏠 الرئيسية", "📊 الإحصائيات", "ℹ️ حول التطبيق"]
    )
    st.markdown("---")
    st.caption("خدمة أذكى وتجربة أفضل 💙")

if page == "🏠 الرئيسية":

    st.markdown("""
    <div class="hero">
        <div style="font-size:65px">🤖 💬</div>
        <h1>Smart Customer Service</h1>
        <p>مساعد ذكي لتحليل رسائل العملاء وتقديم أفضل الحلول</p>
        <p>معاً لخدمة أسرع وتجربة أفضل</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## ⚡ خدمات المساعد الذكي")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="service purple">💬<br>استفسار<br><small>معلومات وخدمات</small></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="service teal">⚠️<br>شكوى<br><small>مشكلة أو استياء</small></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="service blue">🤝<br>طلب مساعدة<br><small>دعم ومساعدة</small></div>', unsafe_allow_html=True)

    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown("## ✍️ أدخل رسالة العميل")

    message = st.text_area(
        "رسالة العميل",
        placeholder="مثال: طلبت منتجاً منذ أسبوع ولم يصلني حتى الآن...",
        height=130,
        label_visibility="collapsed"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        field = st.selectbox(
            "🏬 مجال العمل",
            ["متجر إلكتروني", "شركة اتصالات", "مؤسسة تعليمية", "خدمات عامة", "أخرى"]
        )

    with col2:
        language = st.selectbox(
            "🌐 لغة الرد",
            ["العربية", "English"]
        )

    with col3:
        tone = st.selectbox(
            "✨ أسلوب الرد",
            ["احترافي ورسمي", "ودود ولطيف", "مختصر ومباشر"]
        )

    analyze = st.button("🚀 تحليل الرسالة وإنشاء الرد")

    st.markdown('</div>', unsafe_allow_html=True)

    if analyze:
        if not message.strip():
            st.warning("يرجى كتابة رسالة العميل أولاً.")
        else:
            try:
                api_key = st.secrets["GEMINI_API_KEY"]

                prompt = f"""
                أنت مساعد محترف لخدمة العملاء.
                حلل رسالة العميل التالية:
                {message}

                مجال العمل: {field}
                لغة الرد: {language}
                أسلوب الرد: {tone}

                أعد النتيجة باللغة المطلوبة، مع:
                1. تصنيف الرسالة: استفسار أو شكوى أو طلب مساعدة.
                2. ملخص المشكلة.
                3. درجة الأولوية: عالية أو متوسطة أو منخفضة.
                4. الكلمات المفتاحية.
                5. رد احترافي مناسب للعميل.

                أعد الإجابة بتنسيق JSON فقط، بالمفاتيح:
                category, summary, priority, keywords, reply
                """

                url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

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
                    st.error("حدث خطأ أثناء الاتصال بخدمة الذكاء الاصطناعي.")
                    st.caption(response.text[:1000])
                else:
                    result = response.json()
                    answer = result["candidates"][0]["content"]["parts"][0]["text"]
                    answer = answer.replace("```json", "").replace("```", "").strip()
                    data = json.loads(answer)

                    st.success("تم تحليل رسالة العميل بنجاح!")

                    st.markdown("## 📋 نتيجة التحليل")

                    a, b, c = st.columns(3)
                    a.metric("نوع الرسالة", data.get("category", "غير محدد"))
                    b.metric("الأولوية", data.get("priority", "غير محددة"))
                    c.metric("الكلمات المفتاحية", len(data.get("keywords", [])))

                    st.markdown("### 🔎 ملخص المشكلة")
                    st.info(data.get("summary", ""))

                    st.markdown("### 🏷️ الكلمات المفتاحية")
                    st.write("، ".join(data.get("keywords", [])))

                    st.markdown("### 💬 الرد المقترح للعميل")
                    reply = data.get("reply", "")
                    st.text_area("الرد", value=reply, height=160)
                    st.download_button(
                        "📥 تحميل الرد",
                        data=reply,
                        file_name="customer_reply.txt",
                        mime="text/plain"
                    )

                    st.session_state["last_result"] = data

            except KeyError:
                st.error("مفتاح Gemini غير موجود في إعدادات Secrets.")
            except json.JSONDecodeError:
                st.error("لم نتمكن من قراءة نتيجة التحليل. جربي مرة أخرى.")
            except Exception as e:
                st.error("حدث خطأ أثناء التحليل.")
                st.caption(str(e))

elif page == "📊 الإحصائيات":
    st.markdown("## 📊 لوحة الإحصائيات")
    if "last_result" in st.session_state:
        st.metric("الرسائل التي تم تحليلها في هذه الجلسة", "1")
        st.info("تم تحليل رسالة واحدة في الجلسة الحالية.")
    else:
        st.info("ستظهر الإحصائيات بعد تحليل أول رسالة.")

elif page == "ℹ️ حول التطبيق":
    st.markdown("## ℹ️ حول التطبيق")
    st.markdown("""
    **Smart Customer Service**

    تطبيق ذكي يساعد في:
    - تحليل رسائل العملاء.
    - تصنيف الاستفسارات والشكاوى.
    - تحديد أولوية الرسائل.
    - إنشاء ردود احترافية مناسبة.

    يهدف التطبيق إلى تحسين تجربة خدمة العملاء
    وتسهيل التعامل مع الرسائل المختلفة.
    """)
