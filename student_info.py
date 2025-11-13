import streamlit as st

# UPDATED CLASSES
CLASSES = ["Wonder Souls", "Sunnysides"]

def show_student_info():
    st.markdown("### 👤 Student Information")
    st.markdown("Please enter your details before starting the test.")
    
    st.markdown("---")
    
    nombre = st.text_input(
        "Full Name *", 
        value=st.session_state.student_name,
        placeholder="Enter your full name"
    )
    
    email = st.text_input(
        "Email Address *", 
        value=st.session_state.student_email,
        placeholder="your.email@example.com"
    )
    
    # Default to first class if current class not in new list
    default_index = 0
    if st.session_state.student_class in CLASSES:
        default_index = CLASSES.index(st.session_state.student_class)
    
    clase = st.selectbox(
        "Class *", 
        options=CLASSES, 
        index=default_index
    )
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col3:
        if st.button("Next: Listening Section →", use_container_width=True, type="primary"):
            if nombre and email and clase:
                st.session_state.student_name = nombre
                st.session_state.student_email = email
                st.session_state.student_class = clase
                st.session_state.current_section = 1
                st.rerun()
            else:
                st.error("⚠️ Please fill in all required fields.")