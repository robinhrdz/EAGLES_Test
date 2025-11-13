import streamlit as st

# WORKPLACE, LIFE, AND COMMUNITY SKILLS - Questions 47-54 (8 questions total)

WORKPLACE_QUESTIONS = [
    {
        "number": 47,
        "type": "dashboard_icons",
        "question": "This dashboard icon lights up when there is a problem with the engine.",
        "options": ["1", "2", "3", "4"],
        "correct": "4",  # Check engine light
        "points": 1
    },
    {
        "number": 48,
        "type": "dashboard_icons",
        "question": "This dashboard icon lights up when your seatbelt isn't on.",
        "options": ["1", "2", "3", "4"],
        "correct": "1",  # Seatbelt warning
        "points": 1
    },
    {
        "number": 49,
        "type": "nutrition_label",
        "question": "Fiesta Chips contain _____ of fiber.",
        "context": "Nutrition Facts - Serving size: 1 oz. (28g/about 32 chips)\nDietary Fiber 1g",
        "options": ["10g", "1.5g", "0g", "1g"],
        "correct": "1g",
        "points": 1
    },
    {
        "number": 50,
        "type": "safety_sign",
        "question": "Workers usually have to wear hard hats _____.",
        "options": [
            "in a restaurant kitchen",
            "on a construction site",
            "in an office",
            "in a hospital"
        ],
        "correct": "on a construction site",
        "points": 1
    },
    {
        "number": 51,
        "type": "medical_form",
        "question": "Natasha is taking medication because she has _____.",
        "context": "Medical History Form shows: high blood pressure, taking high blood pressure medication",
        "options": ["asthma", "difficulty breathing", "high blood pressure", "nausea"],
        "correct": "high blood pressure",
        "points": 1
    },
    {
        "number": 52,
        "type": "energy_graph",
        "question": "The graph shows _____.",
        "context": "Energy Use Pattern graph showing monthly kWh usage",
        "options": [
            "that the customer used the most electricity in April",
            "how much electricity the customer uses each week",
            "how much one kWh costs",
            "that the customer used a lot of electricity in August"
        ],
        "correct": "that the customer used a lot of electricity in August",
        "points": 1
    },
    {
        "number": 53,
        "type": "subway_directions",
        "question": "To get from Ronald Reagan Washington National Airport to Union Station, you need to get on the _____ line first.",
        "context": "Directions: Get on yellow line going north, transfer at Gallery Place to red line going east, second stop is Union Station",
        "options": ["yellow", "red", "blue", "green"],
        "correct": "yellow",
        "points": 1
    },
    {
        "number": 54,
        "type": "subway_directions",
        "question": "Transfer to the red line _____.",
        "context": "Directions: Get on yellow line, after six stops get to Gallery Place, transfer to red line",
        "options": [
            "at Ronald Reagan Washington National Airport",
            "at Union Station",
            "after two stops",
            "at Gallery Place"
        ],
        "correct": "at Gallery Place",
        "points": 1
    }
]

def show_workplace_skills():
    st.markdown("### 🛠️ WORKPLACE, LIFE, AND COMMUNITY SKILLS (8 points)")
    st.caption("Look at the information and read. What is the correct answer: A, B, C, or D?")
    
    if 'workplace_responses' not in st.session_state:
        st.session_state.workplace_responses = {}
    
    st.markdown("---")
    
    # Group questions by type
    st.markdown("#### Dashboard Icons (Questions 47-48)")
    
    # Display dashboard icons image
    try:
        st.image("image1.png", caption="Dashboard Icons (1, 2, 3, 4)", width=600)
    except:
        st.warning("⚠️ Image 'image1.png' not found. Please add the image file.")
    
    st.markdown("---")
    
    for idx in [0, 1]:  # Questions 47-48
        q = WORKPLACE_QUESTIONS[idx]
        st.markdown(f"**Question {q['number']}** ({q['points']} point)")
        st.markdown(f"{q['question']}")
        
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"workplace_q_{idx}",
            index=q['options'].index(st.session_state.workplace_responses.get(idx))
                  if idx in st.session_state.workplace_responses and st.session_state.workplace_responses.get(idx) in q['options']
                  else 0,
            horizontal=True
        )
        st.session_state.workplace_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # Nutrition Label (Question 49)
    st.markdown("#### Nutrition Label (Question 49)")
    
    # Display nutrition label image
    try:
        st.image("image2.png", caption="Fiesta Chips Nutrition Facts", width=600)
    except:
        st.info("""
**Fiesta Chips Nutrition Facts**
- Serving size: 1 oz. (28g/about 32 chips)
- Total Fat 10g
- Saturated Fat 1.5g
- Trans Fat 0g
- Dietary Fiber 1g
""")
    
    st.markdown("---")
    
    q = WORKPLACE_QUESTIONS[2]
    st.markdown(f"**Question {q['number']}** ({q['points']} point)")
    st.markdown(f"{q['question']}")
    
    answer = st.radio(
        "Select your answer:",
        options=q['options'],
        key=f"workplace_q_2",
        index=q['options'].index(st.session_state.workplace_responses.get(2))
              if 2 in st.session_state.workplace_responses and st.session_state.workplace_responses.get(2) in q['options']
              else 0,
        horizontal=True
    )
    st.session_state.workplace_responses[2] = answer
    
    st.divider()
    
    # Safety Sign (Question 50)
    st.markdown("#### Safety Sign (Question 50)")
    
    # Display safety sign image
    try:
        st.image("image3.png", caption="Hard Hat Safety Sign", width=400)
    except:
        st.warning("⚠️ Image 'image3.png' not found. This question refers to a hard hat safety sign.")
    
    q = WORKPLACE_QUESTIONS[3]
    st.markdown(f"**Question {q['number']}** ({q['points']} point)")
    st.markdown(f"{q['question']}")
    
    answer = st.radio(
        "Select your answer:",
        options=q['options'],
        key=f"workplace_q_3",
        index=q['options'].index(st.session_state.workplace_responses.get(3))
              if 3 in st.session_state.workplace_responses and st.session_state.workplace_responses.get(3) in q['options']
              else 0
    )
    st.session_state.workplace_responses[3] = answer
    
    st.divider()
    
    # Medical Form (Question 51)
    st.markdown("#### Medical History Form (Question 51)")
    
    # Display medical form image
    try:
        st.image("image4.png", caption="Medical History Form - Natasha Rostov", width=600)
    except:
        st.info("""
**Patient:** Natasha Rostov  
**Date of Birth:** 7/20/67  
**Date:** 3/24/19  
**Reason for visit:** difficulty breathing  
**Duration of symptoms:** one week  
**Current conditions:** heart problems and high blood pressure  
**Medications:** high blood pressure medication
""")
    
    q = WORKPLACE_QUESTIONS[4]
    st.markdown(f"**Question {q['number']}** ({q['points']} point)")
    st.markdown(f"{q['question']}")
    
    answer = st.radio(
        "Select your answer:",
        options=q['options'],
        key=f"workplace_q_4",
        index=q['options'].index(st.session_state.workplace_responses.get(4))
              if 4 in st.session_state.workplace_responses and st.session_state.workplace_responses.get(4) in q['options']
              else 0
    )
    st.session_state.workplace_responses[4] = answer
    
    st.divider()
    
    # Energy Graph (Question 52)
    st.markdown("#### Energy Use Graph (Question 52)")
    
    # Display energy graph image
    try:
        st.image("image5.png", caption="Your Energy Use Pattern - Monthly kWh", width=600)
    except:
        st.info("""
**Your Energy Use Pattern**  
Monthly kWh usage shows peaks in summer months (June, July, August) with highest usage in August.
""")
    
    q = WORKPLACE_QUESTIONS[5]
    st.markdown(f"**Question {q['number']}** ({q['points']} point)")
    st.markdown(f"{q['question']}")
    
    answer = st.radio(
        "Select your answer:",
        options=q['options'],
        key=f"workplace_q_5",
        index=q['options'].index(st.session_state.workplace_responses.get(5))
              if 5 in st.session_state.workplace_responses and st.session_state.workplace_responses.get(5) in q['options']
              else 0
    )
    st.session_state.workplace_responses[5] = answer
    
    st.divider()
    
    # Subway Directions (Questions 53-54)
    st.markdown("#### Subway Directions (Questions 53-54)")
    
    # Display subway map image (optional)
    try:
        st.image("image6.png", caption="Washington DC Metro Map", width=600)
    except:
        pass  # If no image, show text instructions only
    
    st.info("""
**Directions to Union Station from Ronald Reagan Washington National Airport:**
1. At Ronald Reagan Washington National Airport, get on the **yellow line** going north
2. After six stops you'll get to **Gallery Place**
3. Transfer to the **red line** going east
4. The second stop is **Union Station**
""")
    
    for idx in [6, 7]:  # Questions 53-54
        q = WORKPLACE_QUESTIONS[idx]
        st.markdown(f"**Question {q['number']}** ({q['points']} point)")
        st.markdown(f"{q['question']}")
        
        answer = st.radio(
            "Select your answer:",
            options=q['options'],
            key=f"workplace_q_{idx}",
            index=q['options'].index(st.session_state.workplace_responses.get(idx))
                  if idx in st.session_state.workplace_responses and st.session_state.workplace_responses.get(idx) in q['options']
                  else 0
        )
        st.session_state.workplace_responses[idx] = answer
        st.markdown("")
    
    st.divider()
    
    # Calculate score
    correct_points = 0
    total_points = sum(q['points'] for q in WORKPLACE_QUESTIONS)
    
    for idx, q in enumerate(WORKPLACE_QUESTIONS):
        if idx in st.session_state.workplace_responses:
            if st.session_state.workplace_responses[idx] == q['correct']:
                correct_points += q['points']
    
    st.session_state.workplace_score = correct_points
    st.session_state.workplace_total = total_points
    
    # Format for submission
    workplace_text = "WORKPLACE, LIFE, AND COMMUNITY SKILLS (8 POINTS)\n"
    workplace_text += "="*60 + "\n\n"
    
    for idx, q in enumerate(WORKPLACE_QUESTIONS):
        user_answer = st.session_state.workplace_responses.get(idx, "No answer")
        is_correct = user_answer == q['correct']
        
        workplace_text += f"Q{q['number']}. {q['question']}\n"
        if 'context' in q:
            workplace_text += f"Context: {q['context']}\n"
        workplace_text += f"Student answer: {user_answer}\n"
        workplace_text += f"Correct answer: {q['correct']} {'✓' if is_correct else '✗'}\n"
        workplace_text += f"Points: {q['points'] if is_correct else 0}/{q['points']}\n\n"
    
    workplace_text += "="*60 + "\n"
    workplace_text += f"TOTAL SCORE: {correct_points}/{total_points} points\n"
    
    st.session_state.workplace_answers = workplace_text
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Back", use_container_width=True):
            st.session_state.current_section = 3
            st.rerun()
    with col3:
        if st.button("Next: Writing →", use_container_width=True, type="primary"):
            st.session_state.current_section = 5
            st.rerun()