import streamlit as st
import  re 
st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #141e30, #243b55);
    color: white;
}
div.block-container {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="AI Password Checker", layout="centered")

st.markdown("""
<style>
body {
    background-color: #0f172a;
}
.main {
    background-color: #0f172a;
    color: white;
}
h1 {
    text-align: center;
    color: #38bdf8;
}
.stButton>button {
    background-color: #38bdf8;
    color: black;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>🤖 AI Password Strength Checker</h1>", unsafe_allow_html=True)


password = st.text_input("Enter Password", type="password")

def check_strength(password):
    score = 0
    suggestions = []

    # Length check
    if len(password) >= 8:
        score += 20
    else:
        suggestions.append("Use at least 8 characters")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 20
    else:
        suggestions.append("Add uppercase letters")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 20
    else:
        suggestions.append("Add lowercase letters")

    # Numbers
    if re.search(r"\d", password):
        score += 20
    else:
        suggestions.append("Include numbers")

    # Special chars
    if re.search(r"[!@#$%^&*]", password):
        score += 20
    else:
        suggestions.append("Add special characters")

    # Common weak passwords
    common = ["123456", "password", "admin", "qwerty"]
    if password.lower() in common:
        score = 10
        suggestions.append("Avoid common passwords")

    return score, suggestions
def crack_time(score):
    if score < 30:
        return "Instantly crackable 😬"
    elif score < 60:
        return "Few minutes ⏳"
    elif score < 80:
        return "Few hours 🔐"
    else:
        return "Years 💪"
    
def entropy(password):
    pool = 0

    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(c in "!@#$%^&*" for c in password):
        pool += 10

    if pool == 0:
        return 0

    return round(len(password) * math.log2(pool))

if st.button("Check Strength"):
    
    #FIRST calculate
    score, suggestions =  check_strength (password)
    
    #Crack time
    st.write("Estimated Crack Time:"),crack_time (score)
    score, suggestions = check_strength(password)

    if score >= 80:
        st.success("Strong Password 💪")
    elif score >= 50:
        st.warning("Medium Password ⚠️")
    else:
        st.error("Weak Password ❌")

    st.write(f"Score: {score}/100")
    
    #Progress bar
    st.progress(score)

    if suggestions:
        st.subheader("Suggestions:")
        for s in suggestions:
            st.write("- ", s)