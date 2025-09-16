import streamlit as st
import pandas as pd
from pathlib import Path
import requests
from PIL import Image
from io import BytesIO

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(page_title="Rural Education App", layout="wide")

# ----------------------------
# CUSTOM CSS THEME
# ----------------------------
def local_css():
    st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(135deg, #FAFAF5, #E0F2F1);
            color: #1B1B1B;
        }
        section[data-testid="stSidebar"] {
            background-color: #2E7D32;
            color: white;
        }
        h1, h2, h3, h4, h5 {
            color: #1B5E20;
        }
        p, li, label {
            color: #1B1B1B;
        }
        div.stButton > button {
            background-color: #4CAF50;
            color: white;
            border-radius: 12px;
            height: 3em;
            width: 100%;
            font-weight: bold;
            transition: 0.3s;
        }
        div.stButton > button:hover {
            background-color: #388E3C;
            color: white;
            transform: scale(1.03);
        }
        div[role='radiogroup'] label {
            background-color: #C8E6C9;
            padding: 6px 12px;
            border-radius: 8px;
            margin: 4px 0;
            color: #1B1B1B;
        }
        .stDataFrame, .stTable {
            background-color: #F1F8E9;
            border: 1px solid #4CAF50;
            border-radius: 8px;
            color: #1B1B1B;
        }
        .footer {
            position: fixed;
            left: 0;
            bottom: 0;
            width: 100%;
            background-color: #2E7D32;
            color: white;
            text-align: center;
            padding: 8px;
            font-size: 14px;
            border-top-left-radius: 10px;
            border-top-right-radius: 10px;
        }
    </style>
    """, unsafe_allow_html=True)

local_css()

# ----------------------------
# SESSION STATE
# ----------------------------
if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0
if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------
# LANGUAGE SELECTOR
# ----------------------------
language = st.sidebar.selectbox("🌐 Language / भाषा", ["English", "Hindi", "Punjabi"])

def get_text(eng, hindi, punjabi):
    if language == "Hindi":
        return hindi
    elif language == "Punjabi":
        return punjabi
    else:
        return eng

# ----------------------------
# SIDEBAR MENU
# ----------------------------
menu = st.sidebar.radio(get_text("📌 Navigation", "📌 नेविगेशन", "📌 ਨੈਵੀਗੇਸ਼ਨ"), [
    get_text("🏠 Home", "🏠 होम", "🏠 ਹੋਮ"),
    get_text("📚 Courses", "📚 पाठ्यक्रम", "📚 ਕੋਰਸ"),
    get_text("🎥 Multimedia Learning", "🎥 मल्टीमीडिया शिक्षा", "🎥 ਮਲਟੀਮੀਡੀਆ ਸਿੱਖਿਆ"),
    get_text("📝 Quizzes", "📝 क्विज़", "📝 ਕੁਇਜ਼"),
    get_text("👩‍🏫 Teacher-Student Chat", "👩‍🏫 शिक्षक-छात्र चैट", "👩‍🏫 ਅਧਿਆਪਕ-ਵਿਦਿਆਰਥੀ ਚੈਟ"),
    get_text("📊 Dashboard", "📊 डैशबोर्ड", "📊 ਡੈਸ਼ਬੋਰਡ"),
    get_text("📶 Downloads", "📶 डाउनलोड्स", "📶 ਡਾਊਨਲੋਡ")
])

# ----------------------------
# OFFLINE IMAGE DOWNLOAD FUNCTION
# ----------------------------
def get_local_image(url, local_path):
    path = Path(local_path)
    # Download if file does not exist
    if not path.exists():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raise error if download fails
            img_data = response.content
            # Validate if it's a proper image
            Image.open(BytesIO(img_data)).verify()  # Will raise if not image
            with open(path, "wb") as f:
                f.write(img_data)
        except Exception as e:
            st.warning(f"⚠ Could not download or open image: {url}\n{e}")
            return None

    try:
        return str(path)
    except Exception as e:
        st.warning(f"⚠ Could not read local image: {local_path}\n{e}")
        return None

# ----------------------------
# HOME PAGE
# ----------------------------
if menu == get_text("🏠 Home", "🏠 होम", "🏠 ਹੋਮ"):
    st.markdown(f"""
    <div style="background-color:#4CAF50; padding:10px; border-radius:10px; text-align:center">
        <h1 style="color:white;">{get_text('🌱 Rural Education App 🌍','🌱 ग्रामीण शिक्षा ऐप 🌍','🌱 ਪੇਂਡੂ ਸਿੱਖਿਆ ਐਪ 🌍')}</h1>
        <p style="color:white; font-size:18px;">{get_text('Bridging the education gap with technology 📚✨','तकनीक के माध्यम से शिक्षा में अंतर को पाटना 📚✨','ਟੈਕਨੋਲੋਜੀ ਨਾਲ ਸਿੱਖਿਆ ਦਾ ਫ਼ਰਕ ਪੂਰਾ ਕਰਨਾ 📚✨')}</p>
    </div>
    """ , unsafe_allow_html=True)

    st.markdown(get_text("### Explore Subjects & Learning 📖✨","### विषय और सीखने का अन्वेषण 📖✨","### ਵਿਸ਼ੇ ਅਤੇ ਸਿੱਖਣ ਦੀ ਖੋਜ 📖✨"))
    
    # Illustrations Grid
    subjects = {
        "Math 📐": "https://i.imgur.com/1cX6bVX.png",
        "Science 🔬": "https://i.imgur.com/ld3y8vB.png",
        "English ✏️": "https://i.imgur.com/OvS3U7B.png",
        "Social Studies 🌎": "https://i.imgur.com/8QxZkL9.png",
        "Art 🎨": "https://i.imgur.com/AbfXvN5.png",
        "Music 🎵": "https://i.imgur.com/1N0yP3M.png"
    }

    cols = st.columns(3)
    for i, (sub, url) in enumerate(subjects.items()):
        img_path = get_local_image(url, f"images/{sub}.png")
        if img_path:
            with cols[i % 3]:
                st.image(img_path, caption=sub, width=150)
        else:
            with cols[i % 3]:
                st.warning(f"{sub} image not available")

# ----------------------------
# COURSES
# ----------------------------
elif menu == get_text("📚 Courses", "📚 पाठ्यक्रम", "📚 ਕੋਰਸ"):
    st.header(get_text("📚 Courses by Grade & Subject","📚 कक्षा और विषय के अनुसार पाठ्यक्रम","📚 ਕਲਾਸ ਅਤੇ ਵਿਸ਼ੇ ਅਨੁਸਾਰ ਕੋਰਸ"))
    grade = st.selectbox(get_text("Select Grade","कक्षा चुनें","ਕਲਾਸ ਚੁਣੋ"), ["Grade 6", "Grade 7", "Grade 8"])
    subject = st.selectbox(get_text("Select Subject","विषय चुनें","ਵਿਸ਼ਾ ਚੁਣੋ"), ["Math", "Science", "English", "Social Studies", "Art", "Music"])
    
    lessons = {
        "Math": ["Fractions", "Geometry Basics", "Algebra Intro"],
        "Science": ["Plant Life", "Force & Motion", "Water Cycle"],
        "English": ["Grammar Basics", "Reading Skills", "Essay Writing"],
        "Social Studies": ["Local Government", "History of India", "Geography Basics"],
        "Art": ["Painting Techniques", "Crafts", "Color Theory"],
        "Music": ["Rhythm", "Instruments", "Singing Basics"]
    }
    st.success(f"{get_text('Showing','दिखा रहे हैं','ਦਿਖਾ ਰਹੇ ਹਾਂ')} {subject} {get_text('lessons for','के पाठ','ਦੇ ਕੋਰਸ')} {grade}")
    for lesson in lessons.get(subject, []):
        st.markdown(f"- ✅ {lesson}")

# ----------------------------
# MULTIMEDIA LEARNING
# ----------------------------
elif menu == get_text("🎥 Multimedia Learning", "🎥 मल्टीमीडिया शिक्षा", "🎥 ਮਲਟੀਮੀਡੀਆ ਸਿੱਖਿਆ"):
    st.header(get_text("🎥 Multimedia Lessons","🎥 मल्टीमीडिया पाठ","🎥 ਮਲਟੀਮੀਡੀਆ ਕੋਰਸ"))
    st.video("https://www.youtube.com/watch?v=ysz5S6PUM-U")
    st.markdown(get_text("📄 [Download PDF Lesson](https://www.africau.edu/images/default/sample.pdf)","📄 [पीडीएफ़ डाउनलोड करें](https://www.africau.edu/images/default/sample.pdf)","📄 [ਪੀਡੀਐਫ਼ ਡਾਊਨਲੋਡ ਕਰੋ](https://www.africau.edu/images/default/sample.pdf)"))

# ----------------------------
# QUIZZES
# ----------------------------
elif menu == get_text("📝 Quizzes","📝 क्विज़","📝 ਕੁਇਜ਼"):
    st.header(get_text("📝 Quick Quiz","📝 त्वरित क्विज़","📝 ਤੁਰੰਤ ਕੁਇਜ਼"))
    question = get_text("What is 5 + 3 ?","5 + 3 क्या है ?","5 + 3 ਕੀ ਹੈ ?")
    answer = st.radio(question, ["6", "7", "8", "9"])
    if st.button(get_text("Submit Answer","उत्तर सबमिट करें","ਉੱਤਰ ਸਬਮਿਟ ਕਰੋ")):
        if answer == "8":
            st.session_state.quiz_score += 1
            st.success("✅ " + get_text("Correct","सही","ਸਹੀ"))
        else:
            st.error("❌ " + get_text("Incorrect","गलत","ਗਲਤ"))
    st.info(f"{get_text('Your Score','आपका स्कोर','ਤੁਹਾਡਾ ਸਕੋਰ')}: {st.session_state.quiz_score}")

# ----------------------------
# TEACHER-STUDENT CHAT
# ----------------------------
elif menu == get_text("👩‍🏫 Teacher-Student Chat","👩‍🏫 शिक्षक-छात्र चैट","👩‍🏫 ਅਧਿਆਪਕ-ਵਿਦਿਆਰਥੀ ਚੈਟ"):
    st.header(get_text("👩‍🏫 Teacher–Student Q&A","👩‍🏫 शिक्षक–छात्र प्रश्नोत्तरी","👩‍🏫 ਅਧਿਆਪਕ–ਵਿਦਿਆਰਥੀ ਪ੍ਰਸ਼ਨ ਉੱਤਰ"))
    user_input = st.text_input(get_text("Ask your question:","अपना प्रश्न पूछें:","ਆਪਣਾ ਪ੍ਰਸ਼ਨ ਪੁੱਛੋ:"))
    if st.button(get_text("Send","भेजें","ਭੇਜੋ")):
        if user_input:
            st.session_state.messages.append((get_text("Student","छात्र","ਵਿਦਿਆਰਥੀ"), user_input))
            st.session_state.messages.append((get_text("Teacher","शिक्षक","ਅਧਿਆਪਕ"), get_text("Good question! I’ll explain this further.","अच्छा प्रश्न! मैं इसे समझाऊंगा।","ਵਧੀਆ ਪ੍ਰਸ਼ਨ! ਮੈਂ ਇਸ ਨੂੰ ਵਿਆਖਿਆ ਕਰਾਂਗਾ।")))

    for role, msg in st.session_state.messages:
        st.write(f"**{role}:** {msg}")

# ----------------------------
# DASHBOARD
# ----------------------------
elif menu == get_text("📊 Dashboard","📊 डैशबोर्ड","📊 ਡੈਸ਼ਬੋਰਡ"):
    st.header(get_text("📊 Student Performance Dashboard","📊 छात्र प्रदर्शन डैशबोर्ड","📊 ਵਿਦਿਆਰਥੀ ਪ੍ਰਦਰਸ਼ਨ ਡੈਸ਼ਬੋਰਡ"))
    data = pd.DataFrame({
        "Student": ["Amit", "Ravi", "Sita", "Priya"],
        "Attendance (%)": [90, 75, 85, 95],
        "Quiz Score": [8, 6, 7, 9]
    })
    st.dataframe(data)
    st.bar_chart(data.set_index("Student"))

# ----------------------------
# DOWNLOADS
# ----------------------------
elif menu == get_text("📶 Downloads","📶 डाउनलोड्स","📶 ਡਾਊਨਲੋਡ"):
    st.header(get_text("📶 Offline Resources","📶 ऑफ़लाइन संसाधन","📶 ਅਫ਼ਲਾਈਨ ਸਰੋਤ"))
    st.markdown(get_text("Download lessons for offline study:","ऑफ़लाइन अध्ययन के लिए पाठ डाउनलोड करें:","ਅਫ਼ਲਾਈਨ ਅਧਿਐਨ ਲਈ ਪਾਠ ਡਾਊਨਲੋਡ ਕਰੋ:"))
    with open("sample_lesson.txt", "w") as f:
        f.write(get_text("This is a sample offline lesson for rural students.","यह ग्रामीण छात्रों के लिए एक नमूना पाठ है।","ਇਹ ਪੇਂਡੂ ਵਿਦਿਆਰਥੀਆਂ ਲਈ ਇੱਕ ਨਮੂਨਾ ਪਾਠ ਹੈ।"))
    with open("sample_lesson.txt", "rb") as f:
        st.download_button("📥 " + get_text("Download Lesson (Text)","पाठ डाउनलोड करें (टेक्स्ट)","ਪਾਠ ਡਾਊਨਲੋਡ ਕਰੋ (ਟੈਕਸਟ)"), f, file_name="lesson.txt")

# ----------------------------
# FOOTER
# ----------------------------
st.markdown(f"""
    <div class="footer">
        🌱 {get_text('Made with ❤️ for Rural Students | 📚 Bridging the Education Gap 🌍','ग्रामीण छात्रों के लिए ❤️ के साथ बनाया गया | 📚 शिक्षा अंतर को पाटना 🌍','ਪੇਂਡੂ ਵਿਦਿਆਰਥੀਆਂ ਲਈ ❤️ ਨਾਲ ਬਣਾਇਆ ਗਿਆ | 📚 ਸਿੱਖਿਆ ਦਾ ਫ਼ਰਕ ਪੂਰਾ ਕਰਨਾ 🌍')}
    </div>
""", unsafe_allow_html=True)
