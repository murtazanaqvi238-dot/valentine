import streamlit as st

# Page configuration
st.set_page_config(page_title="A Special Message", page_icon="❤️", layout="centered")

# Bold, Clean CSS (No more ghost boxes!)
st.markdown("""
    <style>
    /* Hides the top toolbar and white space */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    .stApp {
        background: linear-gradient(135deg, #ff0055 0%, #ff758c 100%);
        color: white;
        display: flex;
        justify-content: center;
        align-items: center;
    }
    
    /* Center all text */
    .center-text {
        text-align: center;
        width: 100%;
    }

    h1 {
        font-weight: 800 !important;
        color: white !important;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.3);
        font-size: 3.5rem !important;
        margin-bottom: 20px !important;
    }

    p {
        font-size: 1.5rem;
        text-shadow: 1px 1px 4px rgba(0,0,0,0.2);
    }
    
    /* Button Styles */
    div.stButton > button {
        border-radius: 50px;
        height: 70px;
        font-weight: bold;
        font-size: 1.5rem !important;
        border: none;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }
    
    /* YES button - White with Pink Text */
    div.stButton > button:first-child {
        background-color: #ffffff !important;
        color: #ff0055 !important;
    }
    
    /* Glowing "I Love You" */
    .love-text {
        font-size: 5rem !important;
        font-weight: 900;
        text-shadow: 0 0 20px #fff, 0 0 40px #ff4d6d;
        margin-top: 30px;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Session States
if 'no_count' not in st.session_state:
    st.session_state.no_count = 0
if 'accepted' not in st.session_state:
    st.session_state.accepted = False

# CONTENT AREA
st.markdown('<div class="center-text">', unsafe_allow_html=True)

if not st.session_state.accepted:
    st.markdown('<h1>Will you be my Valentine?</h1>', unsafe_allow_html=True)
    
    # Space between title and buttons
    st.write("##")
    
    col_yes, col_no_area = st.columns([1, 2])
    
    with col_yes:
        if st.button("YES! 💖"):
            st.session_state.accepted = True
            st.rerun()
            
    with col_no_area:
        move_patterns = [[1, 1, 4], [4, 1, 1], [1, 4, 1], [2, 1, 2], [0.5, 4, 0.5]]
        pattern = move_patterns[st.session_state.no_count % len(move_patterns)]
        c1, c2, c3 = st.columns(pattern)
        active_col = [c3, c1, c2, c2, c1][st.session_state.no_count % 5]
        with active_col:
            if st.button("No 😡"):
                st.session_state.no_count += 1
                st.rerun()

else:
    # Success State
    st.balloons()
    st.markdown("<h1>I KNEW IT! 🥰</h1>", unsafe_allow_html=True)
    
    if st.session_state.no_count > 0:
        st.markdown(f"<p>I saw you try to click 'No' {st.session_state.no_count} times... nice try! 😂</p>", unsafe_allow_html=True)
    else:
        st.markdown("<p>First try! You really love me! ❤️</p>", unsafe_allow_html=True)
    
    st.write("##")
    st.markdown('<p class="love-text">I LOVE YOU!</p>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)