import streamlit as st

# READING I - Questions 59-63 (5 questions total)

READING_QUESTIONS_1 = [
    {
        "number": 59,
        "question": "This text is about _____.",
        "options": [
            "what you can and can't pack in your luggage when you fly",
            "how many travelers fly each year",
            "how to get through security checkpoints at airports quickly",
            "how many bags the TSA checks every day"
        ],
        "correct": "what you can and can't pack in your luggage when you fly",
        "points": 1
    },
    {
        "number": 60,
        "question": "The TSA screened an average of _____ daily in 2018.",
        "options": [
            "2 million carry-on bags",
            "1.4 million passengers",
            "4.9 million carry-on bags",
            "4.9 million checked bags"
        ],
        "correct": "4.9 million carry-on bags",
        "points": 1
    },
    {
        "number": 61,
        "question": "Passengers cannot take _____ in their checked bags.",
        "options": [
            "knives and razor blades",
            "liquids and electronics",
            "fireworks and electronic cigarettes",
            "golf clubs and ski poles"
        ],
        "correct": "fireworks and electronic cigarettes",
        "points": 1
    },
    {
        "number": 62,
        "question": "Passengers must put all their liquids in _____.",
        "options": [
            "their checked luggage",
            "one bottle or one plastic bag",
            "their carry-on luggage",
            "little bottles in one plastic bag"
        ],
        "correct": "little bottles in one plastic bag",
        "points": 1
    },
    {
        "number": 63,
        "question": "If you're not sure if an item is allowed, you should _____.",
        "options": [
            "contact the TSA through email or social media",
            "pack it in your checked luggage",
            "leave the item at home",
            "take it to the airport"
        ],
        "correct": "contact the TSA through email or social media",
        "points": 1
    }
]

def show_reading1():
    st.markdown("### 📖 READING I (5 points)")
    st.caption("Read the text carefully and answer the comprehension questions.")
    
    if 'reading1_responses' not in st.session_state:
        st.session_state.reading1_responses = {}
    
    st.markdown("---")
    
    # Display the reading text as image
    st.markdown("#### 📄 Reading Text: What to Pack When Flying")
    try:
        st.image("reading1.png", use_container_width=True)
    except:
        st.error("Image 'reading1.png' not found. Please make sure the file is in the same directory as the app.")
    
    st.markdown("---")
    st.markdown("#### 📝 Comprehension Questions")
    st.caption("What is the correct answer: A, B, C, or D?")
    
    # Display all questions
    for idx, q in enumerate(READING_QUESTIONS_1):
        st.markdown(f"**Question {q['number']}** ({q['points']} point)")
        st.markdown(f"{q['question']}")
        
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"reading1_q_{idx}",
            index=q['options'].index(st.session_state.reading1_responses.get(idx))
                  if idx in st.session_state.reading1_responses and st.session_state.reading1_responses.get(idx) in q['options']
                  else 0
        )
        st.session_state.reading1_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # Calculate score
    correct_points = 0
    total_points = sum(q['points'] for q in READING_QUESTIONS_1)
    
    for idx, q in enumerate(READING_QUESTIONS_1):
        if idx in st.session_state.reading1_responses:
            if st.session_state.reading1_responses[idx] == q['correct']:
                correct_points += q['points']
    
    st.session_state.reading1_score = correct_points
    st.session_state.reading1_total = total_points
    
    # Format for submission (keep text version for grading)
    READING_TEXT_1 = """**What to Pack When Flying**

Every day, about two million people travel by plane in the U.S. All of these passengers go through a security checkpoint before they board the plane—and so do their bags. In 2018, the Transportation Security Administration (TSA) screened, on average, 1.4 million checked bags and 4.9 million carry-on bags a day!

The job of security agents is to check for dangerous or illegal objects. Security screenings are very important, but they can take a long time. Passengers can help things go much faster if they only pack things that are allowed. Here are some important things to remember when you pack your bags:

• There are some items that you cannot take on a plane at all. Things like spray paint, matches, fireworks, and certain types of batteries are not allowed in checked luggage or in carry-on bags.

• Some items are allowed in your carry-on luggage, but not in your checked luggage. Examples are electronic cigarettes and certain electronic chargers.

• You can put liquids in your carry-on bag, but there are certain rules. All liquids, creams, and gels must be in small bottles. These bottles must be in a single, quart-sized plastic bag. Each person can only have one of these plastic bags. You can pack bigger bottles in your checked luggage.

• You can take electronics in your carry-on luggage, but you will have to take cell phones, tablets, and laptops out of your bag when you go through the security checkpoint. Security agents will screen these items separately.

• Some items need to be checked in; they cannot go with you on the plane. These include razor blades, knives, and sports sticks such as hockey sticks, hiking poles, ski poles, or golf clubs.

• If you travel with young children, there are special rules. For example, you can take extra water or milk to feed your baby.

If you're still not sure if an item is OK to bring, you can contact the TSA directly: Take a picture of the item and send it to them through social media or email. They will tell you if you can pack it or if it should stay at home."""
    
    reading1_text = "READING I (5 POINTS)\n"
    reading1_text += "="*60 + "\n\n"
    reading1_text += "READING TEXT:\n"
    reading1_text += READING_TEXT_1.replace("**", "") + "\n\n"
    reading1_text += "="*60 + "\n"
    reading1_text += "STUDENT ANSWERS:\n"
    reading1_text += "="*60 + "\n\n"
    
    for idx, q in enumerate(READING_QUESTIONS_1):
        user_answer = st.session_state.reading1_responses.get(idx, "No answer")
        is_correct = user_answer == q['correct']
        
        reading1_text += f"Q{q['number']}. {q['question']}\n"
        reading1_text += f"Student answer: {user_answer}\n"
        reading1_text += f"Correct answer: {q['correct']} {'✓' if is_correct else '✗'}\n"
        reading1_text += f"Points: {q['points'] if is_correct else 0}/{q['points']}\n\n"
    
    reading1_text += "="*60 + "\n"
    reading1_text += f"TOTAL SCORE: {correct_points}/{total_points} points\n"
    
    st.session_state.reading1_answers = reading1_text
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Back", use_container_width=True):
            st.session_state.current_section = 5
            st.rerun()
    with col3:
        if st.button("Next: Reading II →", use_container_width=True, type="primary"):
            st.session_state.current_section = 7
            st.rerun()