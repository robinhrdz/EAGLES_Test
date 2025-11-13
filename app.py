import streamlit as st
from tab_tracker import inject_tab_tracker
from student_info import show_student_info
from listening import show_listening
from grammar import show_grammar
from vocabulary import show_vocabulary
from workplace_skills import show_workplace_skills
from writing import show_writing
from reading1 import show_reading1
from reading2 import show_reading2
from review import show_review

st.set_page_config(page_title="Future 3 2e Final Test", page_icon="📝", layout="wide")

# Initialize session state
if 'current_section' not in st.session_state:
    st.session_state.current_section = 0
if 'student_name' not in st.session_state:
    st.session_state.student_name = ""
if 'student_email' not in st.session_state:
    st.session_state.student_email = ""
if 'student_class' not in st.session_state:
    st.session_state.student_class = "Wonder Souls"

# Initialize answers for all sections
if 'listening_answers' not in st.session_state:
    st.session_state.listening_answers = ""
if 'grammar_answers' not in st.session_state:
    st.session_state.grammar_answers = ""
if 'vocabulary_answers' not in st.session_state:
    st.session_state.vocabulary_answers = ""
if 'workplace_answers' not in st.session_state:
    st.session_state.workplace_answers = ""
if 'writing_answers' not in st.session_state:
    st.session_state.writing_answers = ""
if 'reading1_answers' not in st.session_state:
    st.session_state.reading1_answers = ""
if 'reading2_answers' not in st.session_state:
    st.session_state.reading2_answers = ""

# Inject tab tracker
inject_tab_tracker()

# Header
st.title("📝 Final Assesment - EAGLES II")
st.markdown("**Complete all sections carefully. Your responses will be reviewed.**")
st.divider()

# Sections
sections = [
    "Student Info",      # 0
    "Listening",         # 1 - 12 points
    "Grammar",           # 2 - 26 points
    "Vocabulary",        # 3 - 8 points
    "Workplace Skills",  # 4 - 8 points
    "Writing",           # 5 - 4 points
    "Reading I",         # 6 - 5 points
    "Reading II",        # 7 - 5 points
    "Review & Submit"    # 8
]

# Progress bar
progress = st.session_state.current_section / (len(sections) - 1)
st.progress(progress)
st.caption(f"Section {st.session_state.current_section + 1} of {len(sections)}: **{sections[st.session_state.current_section]}**")
st.divider()

# Show the corresponding section
if st.session_state.current_section == 0:
    show_student_info()
elif st.session_state.current_section == 1:
    show_listening()
elif st.session_state.current_section == 2:
    show_grammar()
elif st.session_state.current_section == 3:
    show_vocabulary()
elif st.session_state.current_section == 4:
    show_workplace_skills()
elif st.session_state.current_section == 5:
    show_writing()
elif st.session_state.current_section == 6:
    show_reading1()
elif st.session_state.current_section == 7:
    show_reading2()
elif st.session_state.current_section == 8:
    show_review()

# Footer
st.divider()
st.caption("Future 3 2e Final Test | Pearson Education, Inc. © 2020")
st.caption("This assessment is monitored for academic integrity.")
st.caption("Please ensure you have enough time to complete all sections before starting.")