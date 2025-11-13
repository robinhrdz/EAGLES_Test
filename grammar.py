import streamlit as st

# GRAMMAR SECTION - Questions 13-38 (26 questions total)

GRAMMAR_QUESTIONS = [
    {
        "number": 13,
        "conversation_a": "I can't turn my phone on.",
        "conversation_b": "_____ battery must be dead.",
        "options": ["An", "A", "The"],
        "correct": "The",
        "points": 1
    },
    {
        "number": 14,
        "conversation_a": "Tell me about the accident.",
        "conversation_b": "Well, I _____ on the highway when the car behind me crashed into my car.",
        "options": ["was driving", "drove", "drive"],
        "correct": "was driving",
        "points": 1
    },
    {
        "number": 15,
        "conversation_a": "_____ you buy that refrigerator, you should compare prices at other stores.",
        "conversation_b": "Yes, good idea. I'll compare prices first.",
        "options": ["After", "Before", "When"],
        "correct": "Before",
        "points": 1
    },
    {
        "number": 16,
        "conversation_a": "Where were you when I called last night?",
        "conversation_b": "I _____ a movie. Sorry I missed your call.",
        "options": ["was watching", "'m watching", "'ve watched"],
        "correct": "was watching",
        "points": 1
    },
    {
        "number": 17,
        "conversation_a": "Do you like it here?",
        "conversation_b": "I think it's one of _____ places in the world.",
        "options": ["most beautiful", "more beautiful than", "the most beautiful"],
        "correct": "the most beautiful",
        "points": 1
    },
    {
        "number": 18,
        "conversation_a": "Do you like to cook?",
        "conversation_b": "I don't mind _____, but I'm not very good at it.",
        "options": ["to cook", "cooking", "cooked"],
        "correct": "cooking",
        "points": 1
    },
    {
        "number": 19,
        "conversation_a": "You should brush your teeth twice a day.",
        "conversation_b": "Yes, _____ your teeth is very important.",
        "options": ["brushing", "brushed", "brush"],
        "correct": "brushing",
        "points": 1
    },
    {
        "number": 20,
        "conversation_a": "Dancing and running _____ very good for you.",
        "conversation_b": "I agree!",
        "options": ["is", "are", "isn't"],
        "correct": "are",
        "points": 1
    },
    {
        "number": 21,
        "conversation_a": "Can I help you?",
        "conversation_b": "I'm looking for a book about trees. Which _____ do you recommend?",
        "options": ["the ones", "it", "one"],
        "correct": "one",
        "points": 1
    },
    {
        "number": 22,
        "conversation_a": "Can you help me, please?",
        "conversation_b": "Sure. What would you like _____?",
        "options": ["do", "me to do", "I do"],
        "correct": "me to do",
        "points": 1
    },
    {
        "number": 23,
        "conversation_a": "He warned us _____ late.",
        "conversation_b": "I know. I'll be there on time.",
        "options": ["not to come", "coming", "not be"],
        "correct": "not to come",
        "points": 1
    },
    {
        "number": 24,
        "conversation_a": "What did Mr. Brown say to you?",
        "conversation_b": "He asked me _____ these boxes.",
        "options": ["checking", "to check", "check"],
        "correct": "to check",
        "points": 1
    },
    {
        "number": 25,
        "conversation_a": "Please pass me those pens.",
        "conversation_b": "_____",
        "options": ["Which one?", "This one?", "Which ones?"],
        "correct": "Which ones?",
        "points": 1
    },
    {
        "number": 26,
        "conversation_a": "What's wrong?",
        "conversation_b": "This book is really _____. I don't understand it at all.",
        "options": ["confusing", "confuses", "confused"],
        "correct": "confusing",
        "points": 1
    },
    {
        "number": 27,
        "conversation_a": "How's Jen?",
        "conversation_b": "Not good. She _____ sleeping well for the past few weeks.",
        "options": ["hasn't", "didn't", "hasn't been"],
        "correct": "hasn't been",
        "points": 1
    },
    {
        "number": 28,
        "conversation_a": "How is Alexa feeling?",
        "conversation_b": "She's very _____.",
        "options": ["frightening", "stressed", "exhausting"],
        "correct": "stressed",
        "points": 1
    },
    {
        "number": 29,
        "conversation_a": "I worry _____ getting heart disease.",
        "conversation_b": "Why is that?",
        "options": ["to", "of", "about"],
        "correct": "about",
        "points": 1
    },
    {
        "number": 30,
        "conversation_a": "If she _____ a new account, she gets a $100 reward.",
        "conversation_b": "That's great!",
        "options": ["will open", "opens", "open"],
        "correct": "opens",
        "points": 1
    },
    {
        "number": 31,
        "conversation_a": "Why are you turning the lights off?",
        "conversation_b": "If we turn the lights off when we don't need them, we _____ electricity.",
        "options": ["'ll save", "saving", "saved"],
        "correct": "'ll save",
        "points": 1
    },
    {
        "number": 32,
        "conversation_a": "Have you finished _____ your homework yet?",
        "conversation_b": "No, not yet.",
        "options": ["to do", "done", "doing"],
        "correct": "doing",
        "points": 1
    },
    {
        "number": 33,
        "conversation_a": "When do you plan _____ to India?",
        "conversation_b": "Next year.",
        "options": ["moving", "to move", "moves"],
        "correct": "to move",
        "points": 1
    },
    {
        "number": 34,
        "conversation_a": "Did you see the soccer match?",
        "conversation_b": "No, I didn't see it, and Tim _____, either.",
        "options": ["didn't", "did", "doesn't"],
        "correct": "didn't",
        "points": 1
    },
    {
        "number": 35,
        "conversation_a": "The Taj Mahal _____ by more than 7 million visitors every year.",
        "conversation_b": "Wow. That's a lot!",
        "options": ["visited", "is visited", "is visiting"],
        "correct": "is visited",
        "points": 1
    },
    {
        "number": 36,
        "conversation_a": "Do you like living here?",
        "conversation_b": "Yes, I love this city, and my wife _____, too.",
        "options": ["didn't", "does", "don't"],
        "correct": "does",
        "points": 1
    },
    {
        "number": 37,
        "conversation_a": "Where did the cherry trees come from?",
        "conversation_b": "They _____ to the city of Washington, D.C. by the mayor of Tokyo in 1912.",
        "options": ["are given", "gave", "were given"],
        "correct": "were given",
        "points": 1
    },
    {
        "number": 38,
        "conversation_a": "What's this room for?",
        "conversation_b": "It _____ for meetings.",
        "options": ["'s used", "uses", "'s using"],
        "correct": "'s used",
        "points": 1
    }
]

def calculate_grammar_score_internal():
    """Calculate grammar score"""
    correct_points = 0
    total_points = sum(q['points'] for q in GRAMMAR_QUESTIONS)
    
    for idx, q in enumerate(GRAMMAR_QUESTIONS):
        if idx in st.session_state.grammar_responses:
            if st.session_state.grammar_responses[idx] == q['correct']:
                correct_points += q['points']
    
    return correct_points, total_points

def show_grammar():
    st.markdown("### 📝 GRAMMAR SECTION (26 points)")
    st.caption("Complete each conversation. What is the correct answer: A, B, or C?")
    
    if 'grammar_responses' not in st.session_state:
        st.session_state.grammar_responses = {}
    
    st.markdown("---")
    
    # Display all questions
    for idx, q in enumerate(GRAMMAR_QUESTIONS):
        st.markdown(f"**Question {q['number']}** ({q['points']} point)")
        
        # Show conversation
        st.markdown(f"**A:** {q['conversation_a']}")
        st.markdown(f"**B:** {q['conversation_b']}")
        
        # Show options
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"grammar_q_{idx}",
            index=q['options'].index(st.session_state.grammar_responses.get(idx))
                  if idx in st.session_state.grammar_responses and st.session_state.grammar_responses.get(idx) in q['options']
                  else 0,
            horizontal=True
        )
        st.session_state.grammar_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # Calculate score
    correct_points, total_points = calculate_grammar_score_internal()
    
    st.session_state.grammar_score = correct_points
    st.session_state.grammar_total = total_points
    
    # Format for submission
    grammar_text = "GRAMMAR SECTION (26 POINTS)\n"
    grammar_text += "="*60 + "\n\n"
    
    for idx, q in enumerate(GRAMMAR_QUESTIONS):
        user_answer = st.session_state.grammar_responses.get(idx, "No answer")
        is_correct = user_answer == q['correct']
        
        grammar_text += f"Q{q['number']}. A: {q['conversation_a']}\n"
        grammar_text += f"     B: {q['conversation_b']}\n"
        grammar_text += f"Student answer: {user_answer}\n"
        grammar_text += f"Correct answer: {q['correct']} {'✓' if is_correct else '✗'}\n"
        grammar_text += f"Points: {q['points'] if is_correct else 0}/{q['points']}\n\n"
    
    grammar_text += "="*60 + "\n"
    grammar_text += f"TOTAL SCORE: {correct_points}/{total_points} points\n"
    
    st.session_state.grammar_answers = grammar_text
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Back", use_container_width=True):
            st.session_state.current_section = 1
            st.rerun()
    with col3:
        if st.button("Next: Vocabulary →", use_container_width=True, type="primary"):
            st.session_state.current_section = 3
            st.rerun()