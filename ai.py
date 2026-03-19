import streamlit as st

# Page Configuration
st.set_page_config(page_title="AI Guru - Sab Kuch AI Ke Baare Mein", layout="wide")

# Title and Intro
st.title("🤖 AI Info Hub")
st.write("Is tool ke zariye aap Artificial Intelligence ke bare mein sab kuch jaan sakte hain.")

# Sidebar Navigation
option = st.sidebar.selectbox(
    'Aap kya jaanna chahte hain?',
    ('AI Kya Hai?', 'AI ke Features', 'AI ke Fayde (Pros)', 'AI ke Nuksan (Cons)', 'AI se Sawal Puche')
)

# 1. AI Kya Hai?
if option == 'AI Kya Hai?':
    st.header("What is Artificial Intelligence?")
    st.write("""
    Artificial Intelligence (AI) computer science ki wo branch hai jo aisi machines banati hai 
    jo insaano ki tarah sochne aur seekhne ki kshamta rakhti hain.
    """)

# 2. AI ke Features
elif option == 'AI ke Features':
    st.header("Main Features of AI")
    features = [
        "**Automation:** Baar-baar hone wale kaamo ko khud karna.",
        "**Machine Learning:** Data se seekhna aur behtar banna.",
        "**NLP:** Insaani bhasha ko samajhna (jaise ChatGPT).",
        "**Computer Vision:** Tasveeron aur videos ko pehchanna."
    ]
    for f in features:
        st.write(f"- {f}")

# 3. AI ke Fayde (Pros)
elif option == 'AI ke Fayde (Pros)':
    st.header("Benefits of AI")
    col1, col2 = st.columns(2)
    with col1:
        st.success("✅ Efficiency: Kaam ko tezi se khatam karna.")
        st.success("✅ 24/7 Availability: AI kabhi thakta nahi.")
    with col2:
        st.success("✅ Accuracy: Galtiyon ki gunjayish kam hoti hai.")
        st.success("✅ Data Analysis: Bade data se pattern nikalna.")

# 4. AI ke Nuksan (Cons)
elif option == 'AI ke Nuksan (Cons)':
    st.header("Disadvantages of AI")
    st.error("❌ Job Displacement: Kayi fields mein naukriyan khatam hona.")
    st.error("❌ High Cost: Banane aur maintain karne mein kharcha.")
    st.error("❌ Privacy Issues: Data leak hone ka khatra.")
    st.error("❌ Lack of Emotion: AI mein insaani ehsasat nahi hote.")

# 5. AI Chatbot (Advanced)
elif option == 'AI se Sawal Puche':
    st.header("Ask AI Anything")
    user_input = st.text_input("Apna sawal likhein:")
    if user_input:
        st.info(f"Aapne pucha: {user_input}")
        st.write("*(Yahan aap OpenAI ya Gemini ki API connect karke live answer dikha sakte hain)*")