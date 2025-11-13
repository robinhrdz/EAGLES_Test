import streamlit as st

# LISTENING SECTION - 12 QUESTIONS TOTAL
# Note: Audio files need to be provided separately

LISTENING_QUESTIONS = [
    # LISTENING I (Questions 1-4)
    {
        "section": "LISTENING I",
        "audio_file": "FINAL.01",
        "instruction": "You will hear a question. Then you will hear a conversation. After that, you will hear the question again and three choices. What is the correct answer: A, B, or C?",
        "question_number": 1,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "C",  # PLACEHOLDER - needs actual answer
        "points": 1
    },
    {
        "section": "LISTENING I",
        "audio_file": "FINAL.01",
        "question_number": 2,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "A",  # PLACEHOLDER
        "points": 1
    },
    {
        "section": "LISTENING I",
        "audio_file": "FINAL.01",
        "question_number": 3,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "B",  # PLACEHOLDER
        "points": 1
    },
    {
        "section": "LISTENING I",
        "audio_file": "FINAL.01",
        "question_number": 4,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "A",  # PLACEHOLDER
        "points": 1
    },
    
    # LISTENING II (Questions 5-8)
    {
        "section": "LISTENING II",
        "audio_file": "FINAL.02",
        "instruction": "You will hear the first part of a conversation. To finish the conversation, listen and choose the correct answer: A, B, or C.",
        "question_number": 5,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "C",  # PLACEHOLDER
        "points": 1
    },
    {
        "section": "LISTENING II",
        "audio_file": "FINAL.02",
        "question_number": 6,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "B",  # PLACEHOLDER
        "points": 1
    },
    {
        "section": "LISTENING II",
        "audio_file": "FINAL.02",
        "question_number": 7,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "A",  # PLACEHOLDER
        "points": 1
    },
    {
        "section": "LISTENING II",
        "audio_file": "FINAL.02",
        "question_number": 8,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "B",  # PLACEHOLDER
        "points": 1
    },
    
    # LISTENING III (Questions 9-12)
    {
        "section": "LISTENING III",
        "audio_file": "FINAL.03",
        "instruction": "You will hear a conversation. Then you will hear three sentences. Which sentence is true: A, B, or C?",
        "question_number": 9,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "C",  # PLACEHOLDER
        "points": 1
    },
    {
        "section": "LISTENING III",
        "audio_file": "FINAL.03",
        "question_number": 10,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "B",  # PLACEHOLDER
        "points": 1
    },
    {
        "section": "LISTENING III",
        "audio_file": "FINAL.03",
        "question_number": 11,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "A",  # PLACEHOLDER
        "points": 1
    },
    {
        "section": "LISTENING III",
        "audio_file": "FINAL.03",
        "question_number": 12,
        "type": "multiple_choice",
        "options": ["A", "B", "C"],
        "correct": "C",  # PLACEHOLDER
        "points": 1
    }
]

def show_listening():
    st.markdown("### 🔊 LISTENING SECTION (12 points)")
    st.caption("Listen to the audio carefully and answer the questions.")
    
    if 'listening_responses' not in st.session_state:
        st.session_state.listening_responses = {}
    
    st.markdown("---")
    
    # LISTENING I - Questions 1-4
    st.markdown("## 📻 LISTENING I")
    st.info("**Instructions:** You will hear a question. Then you will hear a conversation. After that, you will hear the question again and three choices. What is the correct answer: A, B, or C?")
    st.markdown("**Audio File:** FINAL.01.mp3")
    
    try:
        audio_file = open("audio1.mp3", 'rb')
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format='audio/mp3')
        audio_file.close()
    except FileNotFoundError:
        st.warning("⚠️ Audio file 'FINAL.01.mp3' not found. Please add the audio file.")
    
    st.markdown("---")
    
    # Questions 1-4
    for idx in range(0, 4):
        q = LISTENING_QUESTIONS[idx]
        st.markdown(f"**Question {q['question_number']}** ({q['points']} point)")
        
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"listening_q_{idx}",
            index=q['options'].index(st.session_state.listening_responses.get(idx))
                  if idx in st.session_state.listening_responses and st.session_state.listening_responses.get(idx) in q['options']
                  else 0,
            horizontal=True
        )
        st.session_state.listening_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # LISTENING II - Questions 5-8
    st.markdown("## 📻 LISTENING II")
    st.info("**Instructions:** You will hear the first part of a conversation. To finish the conversation, listen and choose the correct answer: A, B, or C.")
    st.markdown("**Audio File:** FINAL.02.mp3")
    
    try:
        audio_file = open("audio2.mp3", 'rb')
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format='audio/mp3')
        audio_file.close()
    except FileNotFoundError:
        st.warning("⚠️ Audio file 'FINAL.02.mp3' not found. Please add the audio file.")
    
    st.markdown("---")
    
    # Questions 5-8
    for idx in range(4, 8):
        q = LISTENING_QUESTIONS[idx]
        st.markdown(f"**Question {q['question_number']}** ({q['points']} point)")
        
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"listening_q_{idx}",
            index=q['options'].index(st.session_state.listening_responses.get(idx))
                  if idx in st.session_state.listening_responses and st.session_state.listening_responses.get(idx) in q['options']
                  else 0,
            horizontal=True
        )
        st.session_state.listening_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # LISTENING III - Questions 9-12
    st.markdown("## 📻 LISTENING III")
    st.info("**Instructions:** You will hear a conversation. Then you will hear three sentences. Which sentence is true: A, B, or C?")
    st.markdown("**Audio File:** FINAL.03.mp3")
    
    try:
        audio_file = open("audio3.mp3", 'rb')
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format='audio/mp3')
        audio_file.close()
    except FileNotFoundError:
        st.warning("⚠️ Audio file 'FINAL.03.mp3' not found. Please add the audio file.")
    
    st.markdown("---")
    
    # Questions 9-12
    for idx in range(8, 12):
        q = LISTENING_QUESTIONS[idx]
        st.markdown(f"**Question {q['question_number']}** ({q['points']} point)")
        
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"listening_q_{idx}",
            index=q['options'].index(st.session_state.listening_responses.get(idx))
                  if idx in st.session_state.listening_responses and st.session_state.listening_responses.get(idx) in q['options']
                  else 0,
            horizontal=True
        )
        st.session_state.listening_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # Calculate score
    correct_points = 0
    total_points = sum(q['points'] for q in LISTENING_QUESTIONS)
    
    for idx, q in enumerate(LISTENING_QUESTIONS):
        if idx in st.session_state.listening_responses:
            if st.session_state.listening_responses[idx] == q['correct']:
                correct_points += q['points']
    
    st.session_state.listening_score = correct_points
    st.session_state.listening_total = total_points
    
    # Format for submission
    listening_text = "LISTENING SECTION (12 POINTS)\n"
    listening_text += "="*60 + "\n\n"
    
    current_section_text = None
    for idx, q in enumerate(LISTENING_QUESTIONS):
        if q["section"] != current_section_text:
            current_section_text = q["section"]
            listening_text += f"\n{current_section_text}\n"
            listening_text += f"Audio: {q['audio_file']}.mp3\n"
            listening_text += "-"*60 + "\n"
        
        user_answer = st.session_state.listening_responses.get(idx, "No answer")
        is_correct = user_answer == q['correct']
        
        listening_text += f"Q{q['question_number']}. Student answer: {user_answer} "
        listening_text += f"{'✓' if is_correct else '✗'}\n"
    
    listening_text += "\n" + "="*60 + "\n"
    listening_text += f"TOTAL SCORE: {correct_points}/{total_points} points\n"
    
    st.session_state.listening_answers = listening_text
    
    # Navigation
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Back", use_container_width=True):
            st.session_state.current_section = 0
            st.rerun()
    with col3:
        if st.button("Next: Grammar →", use_container_width=True, type="primary"):
            st.session_state.current_section = 2
            st.rerun()