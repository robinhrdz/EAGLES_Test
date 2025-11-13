import streamlit as st
from sheets_sender import enviar_a_sheets
from tab_tracker import reset_tab_counter, get_tab_count

def calculate_section_score(section_name, questions_module):
    """Generic function to calculate scores"""
    correct_points = 0
    total_points = sum(q['points'] for q in questions_module)
    
    responses_key = f'{section_name}_responses'
    if responses_key not in st.session_state:
        return 0, total_points
    
    for idx, q in enumerate(questions_module):
        if idx in st.session_state[responses_key]:
            if st.session_state[responses_key][idx] == q['correct']:
                correct_points += q['points']
    
    return correct_points, total_points

def show_review():
    st.markdown("### 📋 Review Your Answers")
    st.caption("Please review all your answers before submitting.")
    
    st.divider()
    
    # Student Information
    st.markdown("### 👤 Student Information")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info(f"**Name:** {st.session_state.student_name}")
    with col2:
        st.info(f"**Email:** {st.session_state.student_email}")
    with col3:
        st.info(f"**Class:** {st.session_state.student_class}")
    
    st.divider()
    
    # Recalculate all scores (but don't display them yet)
    from listening import LISTENING_QUESTIONS
    from grammar import GRAMMAR_QUESTIONS
    from vocabulary import VOCABULARY_QUESTIONS
    from workplace_skills import WORKPLACE_QUESTIONS
    from writing import WRITING_QUESTIONS
    from reading1 import READING_QUESTIONS_1
    from reading2 import READING_QUESTIONS_2
    
    listening_score, listening_total = calculate_section_score('listening', LISTENING_QUESTIONS)
    grammar_score, grammar_total = calculate_section_score('grammar', GRAMMAR_QUESTIONS)
    vocabulary_score, vocabulary_total = calculate_section_score('vocabulary', VOCABULARY_QUESTIONS)
    workplace_score, workplace_total = calculate_section_score('workplace', WORKPLACE_QUESTIONS)
    writing_score, writing_total = calculate_section_score('writing', WRITING_QUESTIONS)
    reading1_score, reading1_total = calculate_section_score('reading1', READING_QUESTIONS_1)
    reading2_score, reading2_total = calculate_section_score('reading2', READING_QUESTIONS_2)
    
    # Save to session state
    st.session_state.listening_score = listening_score
    st.session_state.listening_total = listening_total
    st.session_state.grammar_score = grammar_score
    st.session_state.grammar_total = grammar_total
    st.session_state.vocabulary_score = vocabulary_score
    st.session_state.vocabulary_total = vocabulary_total
    st.session_state.workplace_score = workplace_score
    st.session_state.workplace_total = workplace_total
    st.session_state.writing_score = writing_score
    st.session_state.writing_total = writing_total
    st.session_state.reading1_score = reading1_score
    st.session_state.reading1_total = reading1_total
    st.session_state.reading2_score = reading2_score
    st.session_state.reading2_total = reading2_total
    
    total_score = listening_score + grammar_score + vocabulary_score + workplace_score + writing_score + reading1_score + reading2_score
    total_possible = listening_total + grammar_total + vocabulary_total + workplace_total + writing_total + reading1_total + reading2_total
    percentage = (total_score / total_possible * 100) if total_possible > 0 else 0
    
    # Check completion for each section
    listening_complete = 'listening_responses' in st.session_state and len(st.session_state.listening_responses) > 0
    grammar_complete = 'grammar_responses' in st.session_state and len(st.session_state.grammar_responses) > 0
    vocabulary_complete = 'vocabulary_responses' in st.session_state and len(st.session_state.vocabulary_responses) > 0
    workplace_complete = 'workplace_responses' in st.session_state and len(st.session_state.workplace_responses) > 0
    writing_complete = 'writing_responses' in st.session_state and len(st.session_state.writing_responses) > 0
    reading1_complete = 'reading1_responses' in st.session_state and len(st.session_state.reading1_responses) > 0
    reading2_complete = 'reading2_responses' in st.session_state and len(st.session_state.reading2_responses) > 0
    
    # Completion checklist
    st.markdown("### ✅ Completion Checklist")
    
    col1, col2, col3, col4 = st.columns(4)
    all_complete = True
    
    with col1:
        if listening_complete:
            st.success("✅ Listening")
        else:
            st.error("❌ Listening")
            all_complete = False
    
    with col2:
        if grammar_complete:
            st.success("✅ Grammar")
        else:
            st.error("❌ Grammar")
            all_complete = False
    
    with col3:
        if vocabulary_complete:
            st.success("✅ Vocabulary")
        else:
            st.error("❌ Vocabulary")
            all_complete = False
    
    with col4:
        if workplace_complete:
            st.success("✅ Workplace")
        else:
            st.error("❌ Workplace")
            all_complete = False
    
    col5, col6, col7 = st.columns(3)
    
    with col5:
        if writing_complete:
            st.success("✅ Writing")
        else:
            st.error("❌ Writing")
            all_complete = False
    
    with col6:
        if reading1_complete:
            st.success("✅ Reading I")
        else:
            st.error("❌ Reading I")
            all_complete = False
    
    with col7:
        if reading2_complete:
            st.success("✅ Reading II")
        else:
            st.error("❌ Reading II")
            all_complete = False
    
    st.divider()
    
    # Final confirmation
    if all_complete:
        st.success("🎉 All sections completed! You're ready to submit.")
        acepto = st.checkbox("✅ I confirm this is my own work and I have reviewed all my answers", value=False)
    else:
        st.error("⚠️ Please complete ALL sections before submitting.")
        acepto = False
    
    st.markdown("")
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Back to Edit", use_container_width=True):
            st.session_state.current_section = 7
            st.rerun()
    
    with col3:
        submit_button = st.button(
            "🚀 Submit Test", 
            use_container_width=True, 
            type="primary", 
            disabled=not (acepto and all_complete)
        )
        
        if submit_button:
            if not all_complete:
                st.error("❌ Please complete ALL sections before submitting.")
            else:
                switches = get_tab_count()
                
                try:
                    with st.spinner("📤 Submitting your test..."):
                        # Send to Google Sheets
                        enviar_a_sheets(
                            st.session_state.student_name,
                            st.session_state.student_email,
                            st.session_state.student_class,
                            st.session_state.listening_answers,
                            st.session_state.grammar_answers,
                            st.session_state.vocabulary_answers,
                            st.session_state.workplace_answers,
                            st.session_state.writing_answers,
                            st.session_state.reading1_answers,
                            st.session_state.reading2_answers,
                            switches,
                            listening_score=listening_score,
                            listening_total=listening_total,
                            grammar_score=grammar_score,
                            grammar_total=grammar_total,
                            vocabulary_score=vocabulary_score,
                            vocabulary_total=vocabulary_total,
                            workplace_score=workplace_score,
                            workplace_total=workplace_total,
                            writing_score=writing_score,
                            writing_total=writing_total,
                            reading1_score=reading1_score,
                            reading1_total=reading1_total,
                            reading2_score=reading2_score,
                            reading2_total=reading2_total,
                            total_score=total_score,
                            total_possible=total_possible
                        )
                    
                    st.success("✅ Test submitted successfully!")
                    st.balloons()
                    
                    # NOW display final scores AFTER submission
                    st.markdown("### 📊 Your Final Scores")
                    
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("🔊 Listening", f"{listening_score}/{listening_total}", f"{listening_score/listening_total*100:.0f}%")
                    with col2:
                        st.metric("📝 Grammar", f"{grammar_score}/{grammar_total}", f"{grammar_score/grammar_total*100:.0f}%")
                    with col3:
                        st.metric("📚 Vocabulary", f"{vocabulary_score}/{vocabulary_total}", f"{vocabulary_score/vocabulary_total*100:.0f}%")
                    with col4:
                        st.metric("🛠️ Workplace", f"{workplace_score}/{workplace_total}", f"{workplace_score/workplace_total*100:.0f}%")
                    
                    col5, col6, col7 = st.columns(3)
                    with col5:
                        st.metric("✍️ Writing", f"{writing_score}/{writing_total}", f"{writing_score/writing_total*100:.0f}%")
                    with col6:
                        st.metric("📖 Reading I", f"{reading1_score}/{reading1_total}", f"{reading1_score/reading1_total*100:.0f}%")
                    with col7:
                        st.metric("📖 Reading II", f"{reading2_score}/{reading2_total}", f"{reading2_score/reading2_total*100:.0f}%")
                    
                    st.markdown("---")
                    st.success(f"🎯 **TOTAL: {total_score}/{total_possible} points ({percentage:.1f}%)**")
                    
                    if switches > 5:
                        st.warning(f"⚠️ Note: {switches} tab switches were detected during the test.")
                    else:
                        st.info(f"✅ Test completed with {switches} tab switch(es).")
                    
                    reset_tab_counter()
                    
                    st.markdown("")
                    if st.button("🔄 Start New Test", use_container_width=True):
                        for key in list(st.session_state.keys()):
                            del st.session_state[key]
                        st.rerun()
                    
                except Exception as e:
                    st.error(f"❌ Submission error: {e}")
                    with st.expander("🔍 Error Details"):
                        st.code(str(e))