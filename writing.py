import streamlit as st

# WRITING SECTION - Questions 55-58 (4 questions analyzing a text)

WRITING_QUESTIONS = [
    {
        "number": 55,
        "question": "The writer presents two different opinions and then explains why she disagrees with both opinions.",
        "type": "true_false",
        "options": ["True", "False"],
        "correct": "False",
        "points": 1
    },
    {
        "number": 56,
        "question": "In paragraph 1, the writer _____.",
        "type": "multiple_choice",
        "options": [
            "presents the steps her sister uses to save money",
            "supports her sister's opinion with facts",
            "gives reasons to support her sister's opinion"
        ],
        "correct": "presents the steps her sister uses to save money",
        "points": 1
    },
    {
        "number": 57,
        "question": "The writer uses specific examples to support an opinion in _____.",
        "type": "multiple_choice",
        "options": ["paragraph 1", "paragraph 2", "paragraph 3"],
        "correct": "paragraph 3",
        "points": 1
    },
    {
        "number": 58,
        "question": "Choose the best sentence to add at line 58.",
        "type": "multiple_choice",
        "options": [
            "Finally, I think my sister needs to learn something from the way my brother and I buy appliances.",
            "To sum up, I think the best way to save on appliances is to pay a little more for good-quality products that last a long time.",
            "In conclusion, my brother and I think you can also save money on electricity if you spend more money on energy-efficient appliances."
        ],
        "correct": "To sum up, I think the best way to save on appliances is to pay a little more for good-quality products that last a long time.",
        "points": 1
    }
]

def show_writing():
    st.markdown("### ✍️ WRITING SECTION (4 points)")
    st.caption("Read the passage and answer the questions about writing structure and organization.")
    
    if 'writing_responses' not in st.session_state:
        st.session_state.writing_responses = {}
    
    st.markdown("---")
    
    # Display the reading passage as image
    st.markdown("#### 📖 Reading Passage")
    try:
        st.image("writing.png", use_container_width=True)
    except:
        st.error("Image 'writing.png' not found. Please make sure the file is in the same directory as the app.")
    
    st.markdown("---")
    st.markdown("#### 📝 Questions")
    st.caption("Choose the best answer.")
    
    # Display all questions
    for idx, q in enumerate(WRITING_QUESTIONS):
        st.markdown(f"**Question {q['number']}** ({q['points']} point)")
        st.markdown(f"{q['question']}")
        
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"writing_q_{idx}",
            index=q['options'].index(st.session_state.writing_responses.get(idx))
                  if idx in st.session_state.writing_responses and st.session_state.writing_responses.get(idx) in q['options']
                  else 0
        )
        st.session_state.writing_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # Calculate score
    correct_points = 0
    total_points = sum(q['points'] for q in WRITING_QUESTIONS)
    
    for idx, q in enumerate(WRITING_QUESTIONS):
        if idx in st.session_state.writing_responses:
            if st.session_state.writing_responses[idx] == q['correct']:
                correct_points += q['points']
    
    st.session_state.writing_score = correct_points
    st.session_state.writing_total = total_points
    
    # Format for submission (keep text version for grading)
    READING_PASSAGE = """**What's the best way to save money when you buy appliances?**

Most people agree that you can save money on appliances if you shop carefully. But what is the best way to do that? My sister thinks you should always buy the cheapest product. First, she looks at the prices of different brands online. Then, she checks stores in the area to see if they are having sales or offering rebates. Finally, she makes her decision by choosing the product with the lowest cost. She says she can sometimes save hundreds of dollars on just one item this way.

My brother disagrees. He believes that higher cost is often a sign of better quality (that is, how good something is). In his experience, cheaper products are made of cheaper materials so these products don't last as long as better-made, more expensive products. He says he has saved lots of money over the years by buying more expensive products that last a long time.

My personal experience tells me that my brother is right. Last year, for instance, my sister bought a cheap coffee maker for $25, and it broke after just six months. In contrast, I bought a good-quality coffee maker for $40 four years ago and it is still working perfectly. We've also had similar experiences with appliances like vacuum cleaners, washing machines, and TVs. My sister's things always break after a very short time, while the better-quality appliances my brother and I buy last much longer."""
    
    writing_text = "WRITING SECTION (4 POINTS)\n"
    writing_text += "="*60 + "\n\n"
    writing_text += "READING PASSAGE:\n"
    writing_text += READING_PASSAGE.replace("**", "") + "\n\n"
    writing_text += "="*60 + "\n"
    writing_text += "STUDENT ANSWERS:\n"
    writing_text += "="*60 + "\n\n"
    
    for idx, q in enumerate(WRITING_QUESTIONS):
        user_answer = st.session_state.writing_responses.get(idx, "No answer")
        is_correct = user_answer == q['correct']
        
        writing_text += f"Q{q['number']}. {q['question']}\n"
        writing_text += f"Student answer: {user_answer}\n"
        writing_text += f"Correct answer: {q['correct']} {'✓' if is_correct else '✗'}\n"
        writing_text += f"Points: {q['points'] if is_correct else 0}/{q['points']}\n\n"
    
    writing_text += "="*60 + "\n"
    writing_text += f"TOTAL SCORE: {correct_points}/{total_points} points\n"
    
    st.session_state.writing_answers = writing_text
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Back", use_container_width=True):
            st.session_state.current_section = 4
            st.rerun()
    with col3:
        if st.button("Next: Reading I →", use_container_width=True, type="primary"):
            st.session_state.current_section = 6
            st.rerun()