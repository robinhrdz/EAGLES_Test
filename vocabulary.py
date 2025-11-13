import streamlit as st

# VOCABULARY SECTION - Questions 39-46 (8 questions total)

VOCABULARY_QUESTIONS = [
    {
        "number": 39,
        "question": "We're almost at the _____. Do you have any change? I think we need $2.00.",
        "options": ["lane", "toll booth", "overpass", "shoulder"],
        "correct": "toll booth",
        "points": 1
    },
    {
        "number": 40,
        "question": "I couldn't start my car, so I had to call _____ to take my car to the garage.",
        "options": ["a tow truck", "a freeway", "an exit", "a traffic jam"],
        "correct": "a tow truck",
        "points": 1
    },
    {
        "number": 41,
        "question": "I often _____, like potato chips and chocolates, but I shouldn't.",
        "options": [
            "buy fresh fruit and vegetables",
            "drink sugary drinks",
            "buy frozen dinners",
            "eat junk food"
        ],
        "correct": "eat junk food",
        "points": 1
    },
    {
        "number": 42,
        "question": "You need to _____ on Tuesday. You'll learn about our new safety procedures.",
        "options": [
            "give feedback",
            "give instructions",
            "attend a training session",
            "deal with complaints"
        ],
        "correct": "attend a training session",
        "points": 1
    },
    {
        "number": 43,
        "question": "Where is _____? I'd like to visit my sister. She had a baby yesterday.",
        "options": ["the maternity ward", "radiology", "the ER", "the laboratory"],
        "correct": "the maternity ward",
        "points": 1
    },
    {
        "number": 44,
        "question": "Is this _____? I have an appointment for a chest X-ray.",
        "options": ["pediatrics", "imaging", "the ICU", "surgery"],
        "correct": "imaging",
        "points": 1
    },
    {
        "number": 45,
        "question": "I'm going to the bank to deposit a _____.",
        "options": ["bank statement", "balance", "check", "bank teller"],
        "correct": "check",
        "points": 1
    },
    {
        "number": 46,
        "question": "The _____ is where Congress meets and makes laws.",
        "options": [
            "U.S. Treasury",
            "Smithsonian Institute",
            "Pentagon",
            "Capitol Building"
        ],
        "correct": "Capitol Building",
        "points": 1
    }
]

def show_vocabulary():
    st.markdown("### 📚 VOCABULARY SECTION (8 points)")
    st.caption("Read. What is the correct answer: A, B, C, or D?")
    
    if 'vocabulary_responses' not in st.session_state:
        st.session_state.vocabulary_responses = {}
    
    st.markdown("---")
    
    # Display all questions
    for idx, q in enumerate(VOCABULARY_QUESTIONS):
        st.markdown(f"**Question {q['number']}** ({q['points']} point)")
        st.markdown(f"{q['question']}")
        
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"vocab_q_{idx}",
            index=q['options'].index(st.session_state.vocabulary_responses.get(idx))
                  if idx in st.session_state.vocabulary_responses and st.session_state.vocabulary_responses.get(idx) in q['options']
                  else 0
        )
        st.session_state.vocabulary_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # Calculate score
    correct_points = 0
    total_points = sum(q['points'] for q in VOCABULARY_QUESTIONS)
    
    for idx, q in enumerate(VOCABULARY_QUESTIONS):
        if idx in st.session_state.vocabulary_responses:
            if st.session_state.vocabulary_responses[idx] == q['correct']:
                correct_points += q['points']
    
    st.session_state.vocabulary_score = correct_points
    st.session_state.vocabulary_total = total_points
    
    # Format for submission
    vocab_text = "VOCABULARY SECTION (8 POINTS)\n"
    vocab_text += "="*60 + "\n\n"
    
    for idx, q in enumerate(VOCABULARY_QUESTIONS):
        user_answer = st.session_state.vocabulary_responses.get(idx, "No answer")
        is_correct = user_answer == q['correct']
        
        vocab_text += f"Q{q['number']}. {q['question']}\n"
        vocab_text += f"Student answer: {user_answer}\n"
        vocab_text += f"Correct answer: {q['correct']} {'✓' if is_correct else '✗'}\n"
        vocab_text += f"Points: {q['points'] if is_correct else 0}/{q['points']}\n\n"
    
    vocab_text += "="*60 + "\n"
    vocab_text += f"TOTAL SCORE: {correct_points}/{total_points} points\n"
    
    st.session_state.vocabulary_answers = vocab_text
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Back", use_container_width=True):
            st.session_state.current_section = 2
            st.rerun()
    with col3:
        if st.button("Next: Workplace Skills →", use_container_width=True, type="primary"):
            st.session_state.current_section = 4
            st.rerun()