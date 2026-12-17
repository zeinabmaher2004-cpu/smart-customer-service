
import streamlit as st
import requests
import json

st.set_page_config(
    page_title="Smart Customer Service",
    page_icon="💬",
    layout="wide"
)

# ===== التصميم =====
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif;
}

.stApp {
    background: #06152d;
    color: #f4f7ff;
}

.block-container {
    max-width: 1250px;
    padding: 2rem 2rem;
}

[data-testid="stSidebar"] {
    background: #091b38;
    border-right: 1px solid #24446b;
}

.hero {
    background: linear-gradient(115deg,#102d53,#075b7a,#07304e);
    border: 1px solid #176b91;
    border-radius: 22px;
    padding: 30px 20px;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 32px;
    font-weight: 800;
}

.hero p {
    color: #d5edff;
    font-size: 16px;
}

.quick-card {
    padding: 20px 10px;
    border-radius: 17px;
    text-align: center;
    color: white;
    font-size: 19px;
    font-weight: bold;
    margin-bottom: 15px;
    border: 1px solid #ffffff25;
}

.purple {
    background: linear-gradient(120deg,#7770c9,#4942a0);
}

.teal {
    background: linear-gradient(120deg,#079da9,#08717e);
}

.blue {
    background: linear-gradient(120deg,#167bd0,#0750a5);
}

.panel {
    background: #13294d;
    border: 1px solid #385b88;
    border-radius: 18px;
    padding: 20px;
    margin: 15px 0;
}

.result-panel {
    background: linear-gradient(110deg,#104a65,#087f86);
    border: 1px solid #19c8d0;
    border-radius: 18px;
    padding: 20px;
    margin-top: 20px;
}

.reply-panel {
    background: #e4edff;
    color: #10264a;
    border-radius: 18px;
    padding: 22px;
    margin-top: 18px;
}

.reply-panel h3 {
    color: #10264a;
}

.stTextArea textarea {
    background: #091b38 !important;
    color: white !important;
    border: 1px solid #45658d !important;
    border-radius: 12px !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #10294b;
    color: white;
    border-color: #45658d;
}

.stButton button {
    background: linear-gradient(100deg,#16b7ce,#27cbd3);
    color: #062039;
    border: none;
    border-radius: 11px;
    font-weight: 800;
    min-height: 45px;
    width: 100%;
}

.stButton button:hover {
    background: #65e4ec;
    color: #06152d;
}

h1, h2, h3, h4 {
    color: white;
}

.footer {
    text-align: center;
    color: #91a8c5;
    margin-top: 35px;
    font-size: 13px;
}

@media(max-width: 650px) {
    .block-container {
        padding: 1rem 0.8rem;
    }
    .hero h1 {
        font-size: 24px;
    }
    .quick-card {
        font-size: 14px;
        padding: 13px 5px;
    }
}
</style>
""", unsafe_allow_html=True)


# ===== القائمة الجانبية =====
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:20px 5px;">
        <div style="font-size:65px;">🎧</div>
        <h2 style="color:white;">
        Smart Customer<br>
        <span style="color:#27cbd3;">Service</span>
        </h2>
        <hr>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "القائمة الرئيسية",
        [
            "🏠 الرئيسية",
            "📊 الإحصائيات",
            "⚙️ الإعدادات",
            "ℹ️ حول التطبيق"
        ]
    )

    st.markdown("""
    <div style="text-align:center;margin-top:60px;color:#a9bfd9;">
        خدمة أذكى وتجربة أفضل<br>
        <span style="font-size:30px;">♡</span>
    </div>
    """, unsafe_allow_html=True)


# ===== رأس التطبيق =====
st.markdown("""
<div class="hero">
    <div style="font-size:42px;">💬 🤖</div>
    <p>مرحباً بك في</p>
    <h1>Smart Customer Service</h1>
    <p>مساعد ذكي لتحليل رسائل العملاء وتقديم أفضل الحلول</p>
    <div style="color:#70e5ec;font-weight:bold;">
        خدمة أسرع • حلول أذكى
    </div>
</div>
""", unsafe_allow_html=True)


# ===== الصفحة الرئيسية =====
if page == "🏠 الرئيسية":

    st.markdown("### ⚡ خدمات المساعد الذكي")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="quick-card purple">
        💬 استفسار<br>
        <small>معلومات وخدمات</small>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="quick-card teal">
        ⚠️ شكوى<br>
        <small>مشكلة أو استياء</small>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="quick-card blue">
        🤝 طلب مساعدة<br>
        <small>دعم ومساعدة</small>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="panel">
    <h3>📝 أدخل رسالة العميل</h3>
    <p style="color:#b8cce5;">
    اكتب رسالة العميل ليقوم المساعد بتحليلها واقتراح الرد المناسب.
    </p>
    </div>
    """, unsafe_allow_html=True)

    message = st.text_area(
        "رسالة العميل",
        placeholder="مثال: طلبت منتجاً منذ أسبوع ولم يصلني حتى الآن...",
        height=130,
        label_visibility="collapsed"
    )

    col1, col2 = st.columns(2)

    with col1:
        business = st.selectbox(
            "مجال العمل",
            [
                "متجر إلكتروني",
                "شركة خدمات",
                "مؤسسة تعليمية",
                "مطعم",
                "أخرى"
            ]
        )

    with col2:
        language = st.selectbox(
            "لغة الرد",
            ["العربية", "English"]
        )

    tone = st.selectbox(
        "أسلوب الرد",
        [
            "احترافي ورسمي",
            "ودود ولبق",
            "مختصر ومباشر"
        ]
    )

    if st.button("✨ تحليل الرسالة وإنشاء الرد"):

        if not message.strip():
            st.warning("يرجى كتابة رسالة العميل أولاً.")

        else:
            api_key = st.secrets.get("GEMINI_API_KEY", "")

            if not api_key:
                st.error("خدمة الذكاء الاصطناعي غير مهيأة.")
            else:
                prompt = f"""
أنت مساعد متخصص في خدمة العملاء.

حلل رسالة العميل التالية:
{message}

مجال العمل: {business}
لغة الرد: {language}
أسلوب الرد: {tone}

المطلوب:
1. تصنيف الرسالة: شكوى أو استفسار أو طلب مساعدة أو طلب آخر.
2. تحديد المشكلة الرئيسية.
3. تحديد مستوى الأولوية: عادي أو متوسط أو مرتفع.
4. استخراج الكلمات المفتاحية.
5. كتابة رد احترافي مناسب للعميل.

التزم بلغة الرد المحددة.
لا تخترع معلومات عن الشركة.
لا تقدم وعوداً غير مؤكدة.
كن واضحاً ومهذباً.

أخرج النتيجة بتنسيق JSON يحتوي على:
category, problem, priority, keywords, reply
"""

                with st.spinner("🤖 جاري تحليل الرسالة..."):

                    try:
                        url = (
                            "https://generativelanguage.googleapis.com/"
                            "v1beta/models/gemini-2.5-flash:generateContent"
                        )

                        response = requests.post(
                            url,
                            headers={
                                "Content-Type": "application/json",
                                "x-goog-api-key": api_key
                            },
                            json={
                                "contents": [{
                                    "parts": [{"text": prompt}]
                                }],
                                "generationConfig": {
                                    "temperature": 0.4,
                                    "maxOutputTokens": 1000,
                                    "responseMimeType": "application/json"
                                }
                            },
                            timeout=60
                        )

                        response.raise_for_status()

                        data = response.json()

                        result_text = (
                            data["candidates"][0]
                            ["content"]["parts"][0]["text"]
                        )

                        result = json.loads(result_text)

                        st.session_state["analysis_result"] = result

                    except requests.exceptions.Timeout:
                        st.error("انتهت مهلة الاتصال. حاول مرة أخرى.")

                    except requests.exceptions.HTTPError:
                        st.error(
                            "تعذر تنفيذ الطلب. تحقق من إعدادات خدمة الذكاء الاصطناعي."
                        )

                    except (KeyError, ValueError, IndexError):
                        st.error("تعذر قراءة نتيجة التحليل. حاول مرة أخرى.")

                    except Exception:
                        st.error("حدث خطأ غير متوقع. حاول مرة أخرى.")

    # عرض النتيجة
    if "analysis_result" in st.session_state:

        result = st.session_state["analysis_result"]

        st.markdown("""
        <div class="result-panel">
        <h3>📊 نتيجة التحليل</h3>
        </div>
        """, unsafe_allow_html=True)

        c1, c2 = st.columns(2)

        with c1:
            st.markdown("**نوع الرسالة**")
            st.info(result.get("category", "غير محدد"))

        with c2:
            st.markdown("**مستوى الأولوية**")
            st.warning(result.get("priority", "غير محدد"))

        st.markdown("**المشكلة الرئيسية**")
        st.write(result.get("problem", ""))

        st.markdown("**الكلمات المفتاحية**")
        st.write(result.get("keywords", ""))

        st.markdown("""
        <div class="reply-panel">
        <h3>✨ الرد المقترح</h3>
        </div>
        """, unsafe_allow_html=True)

        reply = str(result.get("reply", ""))

        st.text_area(
            "الرد",
            value=reply,
            height=150,
            key="reply_display"
        )

        st.download_button(
            "📥 تحميل الرد",
            data=reply,
            file_name="customer_reply.txt",
            mime="text/plain"
        )


# ===== الإحصائيات =====
elif page == "📊 الإحصائيات":

    st.markdown("### 📊 لوحة الإحصائيات")

    st.info(
        "تعرض هذه المساحة ملخصاً للتحليلات خلال جلسة الاستخدام الحالية."
    )

    if "analysis_result" in st.session_state:
        st.metric("عدد الرسائل التي تم تحليلها", "1")
        st.success("تم تنفيذ تحليل واحد على الأقل.")
    else:
        st.metric("عدد الرسائل التي تم تحليلها", "0")
        st.write("لم يتم تحليل أي رسائل بعد.")


# ===== الإعدادات =====
elif page == "⚙️ الإعدادات":

    st.markdown("### ⚙️ إعدادات التطبيق")

    st.selectbox(
        "اللغة الافتراضية",
        ["العربية", "English"]
    )

    st.selectbox(
        "أسلوب الرد الافتراضي",
        ["احترافي ورسمي", "ودود ولبق", "مختصر ومباشر"]
    )

    st.info(
        "يمكن تغيير الخيارات عند تحليل كل رسالة."
    )


# ===== حول التطبيق =====
elif page == "ℹ️ حول التطبيق":

    st.markdown("### ℹ️ حول التطبيق")

    st.markdown("""
    <div class="panel">
    <h3>Smart Customer Service</h3>
    <p>
    مساعد ذكي يهدف إلى تحسين تجربة خدمة العملاء
    من خلال تحليل الرسائل وتصنيفها وإنشاء ردود
    مناسبة بطريقة احترافية.
    </p>
    <p>الوظائف الرئيسية:</p>
    <ul>
    <li>تحليل رسائل العملاء.</li>
    <li>تصنيف الاستفسارات والشكاوى.</li>
    <li>تحديد أولوية المتابعة.</li>
    <li>إنشاء ردود احترافية.</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)


# ===== التذييل =====
st.markdown("""
<div class="footer">
Smart Customer Service | Intelligent Customer Support
</div>
""", unsafe_allow_html=True)
