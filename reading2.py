import streamlit as st

# READING II - Questions 64-68 (5 questions total)

READING_QUESTIONS_2 = [
    {
        "number": 64,
        "question": "This article is about _____.",
        "options": [
            "the symptoms of food allergies",
            "food allergies: what they are and why they are increasing in the U.S.",
            "food allergies: what they are and how to deal with them",
            "treatments for food allergies"
        ],
        "correct": "food allergies: what they are and how to deal with them",
        "points": 1
    },
    {
        "number": 65,
        "question": "The most common food allergies in the U.S. include allergies to _____.",
        "options": [
            "peanuts and raw fruit",
            "peanuts and eggs",
            "raw fruit and vegetables",
            "milk and raw meat"
        ],
        "correct": "peanuts and eggs",
        "points": 1
    },
    {
        "number": 66,
        "question": "When somebody feels dizzy and has difficulty breathing, you should _____.",
        "options": [
            "speak to an allergist",
            "first take medicine",
            "wait to see if the person gets better",
            "call 911 right away"
        ],
        "correct": "call 911 right away",
        "points": 1
    },
    {
        "number": 67,
        "question": "The chart shows that _____ are allergic to peanuts.",
        "options": [
            "0.5% of adults",
            "0.6% of children",
            "more adults than children",
            "more children than adults"
        ],
        "correct": "more children than adults",
        "points": 1
    },
    {
        "number": 68,
        "question": "The chart shows that more adults are allergic to _____ than to any other food.",
        "options": [
            "shellfish",
            "milk",
            "fish",
            "egg"
        ],
        "correct": "shellfish",
        "points": 1
    }
]

def show_reading2():
    st.markdown("### 📖 READING II (5 points)")
    st.caption("Read the text carefully and answer the comprehension questions.")
    
    if 'reading2_responses' not in st.session_state:
        st.session_state.reading2_responses = {}
    
    st.markdown("---")
    
    # Display the reading text as image
    st.markdown("#### 📄 Reading Text: Food Allergies in the U.S.")
    try:
        st.image("reading2.png", use_container_width=True)
    except:
        st.error("Image 'reading2.png' not found. Please make sure the file is in the same directory as the app.")
    
    st.markdown("---")
    st.markdown("#### 📝 Comprehension Questions")
    st.caption("What is the correct answer: A, B, C, or D?")
    
    # Display all questions
    for idx, q in enumerate(READING_QUESTIONS_2):
        st.markdown(f"**Question {q['number']}** ({q['points']} point)")
        st.markdown(f"{q['question']}")
        
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"reading2_q_{idx}",
            index=q['options'].index(st.session_state.reading2_responses.get(idx))
                  if idx in st.session_state.reading2_responses and st.session_state.reading2_responses.get(idx) in q['options']
                  else 0
        )
        st.session_state.reading2_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # Calculate score
    correct_points = 0
    total_points = sum(q['points'] for q in READING_QUESTIONS_2)
    
    for idx, q in enumerate(READING_QUESTIONS_2):
        if idx in st.session_state.reading2_responses:
            if st.session_state.reading2_responses[idx] == q['correct']:
                correct_points += q['points']
    
    st.session_state.reading2_score = correct_points
    st.session_state.reading2_total = total_points
    
    # Format for submission (keep text version for grading)
    READING_TEXT_2 = """**Food Allergies in the U.S.**

A food allergy can be very serious. It can even cause death. It is very important to know how to deal with this condition.

**What are food allergies?**

A food allergy is a negative reaction that the body has to certain food. The reaction can be mild or severe. Mild reactions include itching, a runny nose, sneezing, or mild nausea. Serious reactions include difficulty breathing, a swollen throat, feeling dizzy, or vomiting. A combination of severe reactions can cause death.

**How common are food allergies?**

About 2–5% of adults and 6–8% of children in the U.S. have food allergies. These numbers are increasing. According to the U.S. Centers for Disease Control and Prevention (CDC), food allergies in children increased by 50% between 1997 and 2011.

**What are the most common food allergies?**

In the U.S., 90% of people with food allergies are allergic to one of eight types of foods. These are milk, eggs, fish, shellfish, wheat, soy, peanuts, and tree nuts. Some people are allergic to meat or raw fruit and vegetables.

Allergies are often different in children and adults. Allergies can also change as people get older. In children, the most common food allergies are milk and eggs. Most of the time, milk and egg allergies go away when children grow older. Adults are more likely to be allergic to fish, shellfish, peanuts, or tree nuts.

**What should you do if you or your child has a food allergy?**

• Speak to a doctor who specializes in allergies (an allergist). Allergists can find out what you're allergic to. They can also tell you what medicine to take if you have an allergic reaction.

• Avoid foods that you are allergic to.

• When you buy food at a shop, always read the label very carefully. Make sure there's nothing in it that you are allergic to.

• If your child has an allergy, speak to the staff at his or her school. They should have a plan for preventing allergic reactions. They should also know how to deal with allergy emergencies.

• If severe symptoms appear, don't wait. Call 911 immediately!

**Food Allergies among Children and Adults in the U.S.**

| Food | Children | Adults |
|------|----------|--------|
| Milk | 2.5% | 0.3% |
| Egg | 1.3% | 0.2% |
| Peanut | 0.8% | 0.6% |
| Tree nuts | 0.2% | 0.5% |
| Fish | 0.1% | 0.4% |
| Shellfish | 0.1% | 2.0% |"""
    
    reading2_text = "READING II (5 POINTS)\n"
    reading2_text += "="*60 + "\n\n"
    reading2_text += "READING TEXT:\n"
    reading2_text += READING_TEXT_2.replace("**", "").replace("|", "") + "\n\n"
    reading2_text += "="*60 + "\n"
    reading2_text += "STUDENT ANSWERS:\n"
    reading2_text += "="*60 + "\n\n"
    
    for idx, q in enumerate(READING_QUESTIONS_2):
        user_answer = st.session_state.reading2_responses.get(idx, "No answer")
        is_correct = user_answer == q['correct']
        
        reading2_text += f"Q{q['number']}. {q['question']}\n"
        reading2_text += f"Student answer: {user_answer}\n"
        reading2_text += f"Correct answer: {q['correct']} {'✓' if is_correct else '✗'}\n"
        reading2_text += f"Points: {q['points'] if is_correct else 0}/{q['points']}\n\n"
    
    reading2_text += "="*60 + "\n"
    reading2_text += f"TOTAL SCORE: {correct_points}/{total_points} points\n"
    
    st.session_state.reading2_answers = reading2_text
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Back", use_container_width=True):
            st.session_state.current_section = 6
            st.rerun()
    with col3:
        if st.button("Review & Submit →", use_container_width=True, type="primary"):
            st.session_state.current_section = 8
            st.rerun()