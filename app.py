import streamlit as st
from pathlib import Path
import re

st.set_page_config(page_title="بوابة الراوي التعليمية", page_icon="📚", layout="wide")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] {background: #f5f8fc; color: #17314b;}
[data-testid="stMain"] .block-container {
    max-width: 1050px; padding: 3.65rem 1.5rem 2rem; direction: rtl; text-align: right;
}
[data-testid="stMain"] h1, [data-testid="stMain"] h2, [data-testid="stMain"] h3 {
    color: #123457; font-family: Tahoma, Arial, sans-serif; text-align: right;
}
[data-testid="stMain"] p, [data-testid="stMain"] label, [data-testid="stMain"] summary {
    color: #24425e; font-family: Tahoma, Arial, sans-serif; line-height: 1.75;
}
.alrawi-hero {
    display: flex; align-items: center; gap: 1.2rem; background: #fff;
    border: 1px solid #dce8f4; border-radius: 20px; padding: 1.25rem 1.5rem;
    box-shadow: 0 7px 26px rgba(15, 58, 105, .07); margin-bottom: .6rem;
}
.alrawi-hero img {width: 86px; height: auto; flex: 0 0 auto;}
.alrawi-hero h1 {font-size: clamp(1.48rem, 3vw, 2.15rem); margin: 0 0 .25rem;}
.alrawi-hero p {margin: 0; font-size: .99rem;}
.alrawi-badge {
    display: inline-block; color: #125895; background: #e8f2ff; border: 1px solid #cfe2fa;
    padding: .18rem .65rem; border-radius: 999px; font-size: .82rem; font-weight: 700;
}
.alrawi-start {
    padding: 1.15rem 1.35rem; background: #e4f0ff; border: 1px solid #b9d5f7;
    border-right: 5px solid #1663aa; border-radius: 14px; margin: .1rem 0 .45rem;
}
.alrawi-start h2 {margin: .25rem 0 .15rem; font-size: clamp(1.35rem, 3vw, 1.9rem);}
.alrawi-start p {margin: 0;}
.alrawi-module {font-size: 1.06rem; font-weight: 700; color: #123457; margin-bottom: .2rem;}
.alrawi-code {direction: ltr; display: inline-block; color: #1b5794; font-weight: 700; font-size: .88rem;}
.alrawi-detail {color: #49627c; font-size: .88rem; line-height: 1.6; margin-bottom: .4rem;}
[data-testid="stMain"] [data-testid="stMarkdownContainer"], [data-testid="stMain"] [data-testid="stCaptionContainer"] {text-align: right;}
[data-testid="stMain"] [data-testid="stDownloadButton"] [data-testid="stMarkdownContainer"], [data-testid="stMain"] [data-testid="stLinkButton"] [data-testid="stMarkdownContainer"] {text-align: center;}
[data-testid="stMain"] [data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stMain"] [data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .alrawi-module),
[data-testid="stMain"] [data-testid="stVerticalBlock"]:has(> [data-testid="stElementContainer"] .alrawi-price) {
    background: #fff; border: 1px solid #dce8f4; border-radius: 14px;
}
[data-testid="stMain"] [data-testid="stDownloadButton"] button {
    background: #1663aa; border: 1px solid #1663aa; border-radius: 10px;
    color: white; font-weight: 700; min-height: 44px;
}
[data-testid="stMain"] [data-testid="stDownloadButton"] button p {color: white;}
[data-testid="stMain"] [data-testid="stDownloadButton"] button:hover {
    background: #104c89; border-color: #104c89;
}
[data-testid="stMain"] [data-testid="stLinkButton"] a {
    color: #125895; background: #fff; border-color: #cfe2fa; min-height: 44px;
    font-weight: 700; border-radius: 10px;
}
[data-testid="stMain"] [data-testid="stVideo"] {max-width: 680px; margin: 0 auto;}
@media (max-width: 700px) {
    [data-testid="stMain"] .block-container {padding: 3.25rem .85rem 1.5rem;}
    .alrawi-hero {padding: 1rem; gap: .75rem;}
    .alrawi-hero img {width: 60px;}
    [data-testid="stMain"] h2 {font-size: 1.45rem;}
    [data-testid="stMain"] [data-testid="stHorizontalBlock"] {flex-direction: column;}
    [data-testid="stMain"] [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
        width: 100% !important; min-width: 0 !important; flex: 1 1 100% !important;
    }
}
</style>
<div class="alrawi-hero">
    <img src="https://alrawitrucks.nl/images/alrawi-logo.png" alt="شعار مدرسة الراوي للتعليم النظري">
    <div><h1>منصة الراوي التعليمية</h1>
    <p>ملخصات مجانية للتحضير لنظري الشاحنات <b dir="ltr">C &amp; Code 95</b>، ومعلومات عن الأسعار والتدريب.</p></div>
</div>
""", unsafe_allow_html=True)

folder = Path(__file__).resolve().parent / "files"
pdfs = sorted(
    (path for path in folder.iterdir() if path.is_file() and path.suffix.casefold() == ".pdf"),
    key=lambda path: path.name.casefold(),
) if folder.is_dir() else []
modules = {1: [], 2: [], 3: []}
offers = []
other = []

for path in pdfs:
    match = re.match(r"^module\s*([123])(?:\b|[-_])", path.stem, re.IGNORECASE)
    if match:
        modules[int(match.group(1))].append(path)
    elif "offerte" in path.stem.casefold():
        offers.append(path)
    else:
        other.append(path)

def download(path, label):
    st.download_button(
        label=label, data=path.read_bytes(), file_name=path.name,
        mime="application/pdf", key=f"download-{path.name}", use_container_width=True
    )

def size_text(path):
    return f"PDF · {path.stat().st_size / (1024 * 1024):.1f} MB"

labels = {
    1: ("المادة الأولى", "RVM1-C", "قانون السير، التقنية والقيادة الآمنة."),
    2: ("المادة الثانية", "VM2-C", "تقنية الشاحنات والحمولة."),
    3: ("المادة الثالثة", "VM3-C", "التشريعات، أوقات القيادة والراحة والصحة والسلامة."),
}

st.markdown('<div class="alrawi-start"><span class="alrawi-badge">ابدأ من هنا</span><h2>كيف تصبح سائق شاحنة في هولندا؟</h2><p>شاهد الفيديو أولًا لتتعرّف على الطريق إلى رخصة الشاحنة والعمل كسائق محترف.</p></div>', unsafe_allow_html=True)
video_col, steps_col = st.columns([1.1, 1])
with video_col:
    st.video("https://www.youtube.com/watch?v=abdlUuObWhA")
with steps_col:
    st.markdown("""
**خطوات الحصول على C مع Code 95**

1. تحتاج إلى رخصة سيارة B وأن تبلغ 18 عامًا على الأقل عند الحصول على C مع Code 95.
2. قدّم التصريح الصحي (Gezondheidsverklaring) لدى CBR وأجرِ الفحص الطبي.
3. حضّر لامتحانات النظري الثلاثة: RVM1-C وVM2-C وVM3-C.
4. اجتز امتحان القيادة العملي واختباري المهارات العملية، ثم اطلب الرخصة من البلدية.

للمقطورة الثقيلة يمكنك متابعة الحصول على CE بعد C.
""")
    st.link_button("الخطوات الرسمية لدى CBR", "https://www.cbr.nl/nl/rijbewijs-halen/vrachtauto/vrachtautorijbewijs-halen/stappen-vrachtautorijbewijs-met-code-95-halen-1", use_container_width=True)
st.divider()

st.header("المواد الدراسية المجانية")
st.caption("اختر المادة المناسبة لك وحمّل ملخصها بصيغة PDF دون تسجيل دخول.")
for number, col in enumerate(st.columns(3), start=1):
    title, course, detail = labels[number]
    with col:
        with st.container(border=True):
            st.markdown(
                f'<span class="alrawi-badge">ملخص مجاني</span>'
                f'<div class="alrawi-module">{title}</div>'
                f'<span class="alrawi-code">{course}</span>'
                f'<div class="alrawi-detail">{detail}</div>',
                unsafe_allow_html=True,
            )
            if modules[number]:
                for index, path in enumerate(modules[number], start=1):
                    st.caption(size_text(path))
                    label = f"تحميل ملخص {title}" if len(modules[number]) == 1 else f"تحميل ملف {index} – {title}"
                    download(path, label)
            else:
                st.caption("الملخص غير متاح حاليًا.")

if other:
    st.header("ملفات إضافية")
    for path in other:
        with st.container(border=True):
            st.write(path.stem)
            st.caption(size_text(path))
            download(path, "تحميل الملف")

st.header("الأسعار والتسجيل")
with st.container(border=True):
    st.markdown('<h3 class="alrawi-price">عرض سعر النظري للشاحنات – C وCode 95</h3>', unsafe_allow_html=True)
    st.caption("اطّلع على عرض السعر الحالي لمعرفة تفاصيل التدريب النظري.")
    if offers:
        for path in offers:
            if len(offers) > 1:
                st.write(path.stem)
            st.caption(size_text(path))
            download(path, "تحميل عرض السعر")
    else:
        st.caption("عرض السعر غير متاح حاليًا.")
    st.link_button("الاستفسار والتسجيل عبر الموقع الرسمي", "https://alrawitrucks.nl/#contact", use_container_width=True)

st.header("الأسئلة المتكررة")
faq = [
    ("ما الفرق بين C وCE وCode 95؟",
     "C هي رخصة الشاحنة الثقيلة. CE مطلوبة عندما تقود شاحنة C مع مقطورة يزيد وزنها الأقصى المسموح به على 750 كغ. Code 95 هو تأهيل مهني تحتاج إليه عادة للعمل سائقًا محترفًا."),
    ("كم عمري يجب أن يكون؟ وهل أحتاج إلى رخصة B؟",
     "تحتاج إلى رخصة B. الحد الأدنى للحصول على C مع Code 95 هو 18 عامًا، أما C للاستخدام الخاص دون Code 95 فهو 21 عامًا."),
    ("كم امتحانًا أحتاج لنظري الشاحنات؟",
     "لرخصة C مع Code 95 تحتاج إلى ثلاثة امتحانات نظرية: RVM1-C وVM2-C وVM3-C. إذا أردت C للاستخدام الخاص فقط، يكفي نظري المادة الأولى بالإضافة إلى امتحان القيادة."),
    ("كم عدد الأسئلة ومدة الامتحان ودرجة النجاح؟",
     "كل امتحان نظري للشاحنات يتكون من 65 سؤالًا ومدته الأساسية 80 دقيقة. تحتاج إلى 52 إجابة صحيحة على الأقل. نتيجة النجاح صالحة لمدة سنتين."),
    ("متى يمكنني إجراء الامتحان العملي؟",
     "بعد النجاح في المادة الأولى RVM1-C واستيفاء الشروط الأخرى يمكنك إجراء امتحان القيادة. يمكن تقديم المادتين الثانية والثالثة قبل العملي أو بعده. وتحتاج للحصول على Code 95 إلى اختبارين عمليين إضافيين."),
    ("هل أستطيع الدراسة بالعربية والامتحان مع مترجم؟",
     "نعم، نوفر ملخصات وتدريبًا بالعربية. يمكن حجز النظري المناسب مع مترجم عربي حسب نوع الامتحان والتوفر. تواصل معنا لتنسيق الحجز."),
    ("هل الفحص الطبي ضروري؟",
     "نعم. عند الحصول على رخصة C يلزم تقديم التصريح الصحي وإجراء فحص طبي حتى يقرر CBR أهليتك الصحية. من الأفضل بدء هذا الإجراء مبكرًا لتجنب تأخير التخطيط."),
    ("كم تكلف الدراسة وكم تستغرق؟",
     "يمكنك تنزيل عرض سعر النظري الحالي من قسم الأسعار أعلاه. مدة التدريب تختلف بحسب استعدادك، وعدد الدروس والمواعيد المتاحة. تواصل معنا للحصول على خطة مناسبة."),
    ("كيف أجدد Code 95؟",
     "صلاحية Code 95 خمس سنوات، ويُجدّد عادة بإتمام 35 ساعة تدريب مستمر (Nascholing) خلال المدة المطلوبة."),
    ("لدي رخصة شاحنة من بلد آخر، هل يجب أن أبدأ من جديد؟",
     "ليس بالضرورة. يعتمد ذلك على بلد إصدار الرخصة ووضع الاعتراف بها وشهاداتك السابقة. أرسل للمدرسة معلومات فئة الرخصة وبلد إصدارها لنراجع حالتك؛ لا ترسل وثائق شخصية في نموذج عام."),
]
for question, answer in faq:
    with st.expander(question, expanded=False):
        st.write(answer)
        if question == "هل أستطيع الدراسة بالعربية والامتحان مع مترجم؟":
            st.link_button("حجز امتحان الشاحنات مع مترجم", "https://alrawitrucks.nl/reserve-exam/truck", use_container_width=True)

st.caption("المصادر الرسمية: [خطوات الحصول على C مع Code 95 (CBR)](https://www.cbr.nl/nl/rijbewijs-halen/vrachtauto/vrachtautorijbewijs-halen/stappen-vrachtautorijbewijs-met-code-95-halen-1) · [الامتحانات النظرية (CBR)](https://www.cbr.nl/nl/rijbewijs-halen/vrachtauto/vrachtautorijbewijs-halen/theorie-examens-vrachtauto/hoe-gaan-de-theorie-examens-vrachtauto) · [فئات رخص الشاحنات](https://www.rijksoverheid.nl/themas/verkeer-en-vervoer/rijbewijs/vraag-en-antwoord/rijbewijs/rijbewijs-vrachtwagen) · [تجديد Code 95](https://ondernemersplein.overheid.nl/wetten-en-regels/code-95-beroepschauffeurs/).")

st.header("نحن هنا لمساعدتك")
st.write("هل لديك سؤال لم تجد إجابته؟ جرّب الامتحان المجاني أو تواصل مع فريق مدرسة الراوي.")
left, right = st.columns(2)
with left:
    st.link_button("جرّب امتحانًا مجانيًا", "https://alrawitrucks.nl/free-exam/2?lang=ar", use_container_width=True)
with right:
    st.link_button("زيارة الموقع الرسمي Alrawi Trucks", "https://alrawitrucks.nl/", use_container_width=True)
st.link_button("تواصل معنا عبر واتساب", "https://api.whatsapp.com/send?phone=+31687460636&text=ar-Hello", use_container_width=True)

st.divider()
st.caption("© Alrawi Trucks – جميع الحقوق محفوظة")
