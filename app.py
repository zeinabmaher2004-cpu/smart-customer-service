
import streamlit as st
import requests

st.set_page_config(
    page_title="Smart Customer Service",
    page_icon="💬",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif;
}
.stApp {
    background: #f4f7fb;
}
.main .block-container {
    max-width: 850px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg,#142b4a,#176b87);
    padding: 30px 22px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 29px;
    font-weight: 800;
}
.hero p {
    color: #e1edf5;
    font-size: 15px;
}
.section {
    background: white;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #e5eaf1;
    margin: 12px 0;
}
.stButton>button {
    background: #176b87;
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: bold;
    width: 100%;
}
.stButton>button:hover {
    background: #124f68;
    color: white;
}
.footer {
    text-align: center;
    color: #8290a3;
    font-size: 12px;
    padding: 25px 0;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>💬 Smart Customer Service</h1>
    <p>مساعدك الذكي لإدارة استفسارات العملاء والرد عليها باحترافية</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 📝 أدخل رسالة العميل")

customer_message = st.text_area(
    "رسالة العميل",
    placeholder="اكتب رسالة العميل هنا...",
    height=150
)

col1, col2 = st.columns(2)

with col1:
    business = st.selectbox(
        "مجال العمل",
        ["متجر إلكتروني", "شركة خدمات",
         "مؤسسة تعليمية", "مطعم", "أخرى"]
    )

with col2:
    language = st.selectbox(
        "لغة الرد",
        ["العربية", "English"]
    )

tone = st.selectbox(
    "أسلوب الرد",
    ["احترافي ورسمي", "ودود ولبق", "مختصر ومباشر"]
)

st.markdown("---")

if st.button("✨ تحليل الرسالة وإنشاء الرد"):
    if not customer_message.strip():
        st.warning("يرجى كتابة رسالة العميل أولاً.")

    else:
        api_key = st.secrets.get("GEMINI_API_KEY", "")

        if not api_key:
            st.error("خدمة الذكاء الاصطناعي غير مهيأة حالياً.")
        else:
            prompt = f"""
أنت مساعد متخصص في خدمة العملاء.

حلل رسالة العميل التالية:
{customer_message}

مجال العمل: {business}
لغة الرد: {language}
أسلوب الرد: {tone}

المطلوب:
1. تصنيف الرسالة إلى: شكوى أو استفسار أو طلب مساعدة أو طلب آخر.
2. توضيح المشكلة أو الهدف الرئيسي للعميل.
3. تحديد مستوى أولوية المتابعة: عادي أو متوسط أو مرتفع.
4. كتابة رد احترافي ومناسب للعميل باللغة المطلوبة.

تعليمات:
- لا تخترع معلومات عن الشركة.
- لا تعد العميل بشيء غير مؤكد.
- كن واضحاً ومهذباً.
- افصل بين التحليل والرد المقترح.
- إذا كانت المعلومات غير كافية، اطلب توضيحاً.

اكتب النتيجة بشكل منظم بعناوين واضحة.
"""

            with st.spinner("جاري تحليل الرسالة وإنشاء الرد..."):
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
                                "maxOutputTokens": 800
                            }
                        },
                        timeout=60
                    )

                    response.raise_for_status()
                    data = response.json()

                    result = data["candidates"][0]["content"]["parts"][0]["text"]

                    st.markdown("### 📊 نتيجة تحليل الرسالة")

                    st.markdown(
                        f'<div class="section" dir="auto">{result}</div>',
                        unsafe_allow_html=True
                    )

                    st.success("تم تحليل الرسالة بنجاح!")

                    st.download_button(
                        "📥 تحميل نتيجة التحليل",
                        data=result,
                        file_name="customer_response.txt",
                        mime="text/plain"
                    )

                except requests.exceptions.Timeout:
                    st.error("استغرق الطلب وقتاً طويلاً. حاول مرة أخرى.")

                except requests.exceptions.HTTPError:
                    st.error("تعذر الاتصال بخدمة الذكاء الاصطناعي. تحقق من إعدادات الخدمة.")

                except Exception:
                    st.error("حدث خطأ غير متوقع. حاول مرة أخرى.")

st.markdown("""
<div class="footer">
Smart Customer Service | Intelligent Customer Support
</div>
""", unsafe_allow_html=True)
