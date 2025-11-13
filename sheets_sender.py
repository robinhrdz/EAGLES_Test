import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
import streamlit as st
import re

def sanitize_sheet_name(name):
    """Clean the name to be valid in Google Sheets"""
    name = re.sub(r'[\[\]*?:\\/]', '_', name)
    name = name[:100]
    return name

def enviar_a_sheets(nombre, email, clase, listening, grammar, vocabulary, workplace, writing, reading1, reading2, switches, **scores):
    """Send test results to Google Sheets"""
    try:
        scope = [
            'https://spreadsheets.google.com/feeds',
            'https://www.googleapis.com/auth/drive'
        ]
        
        creds = Credentials.from_service_account_info(
            st.secrets["gcp_service_account"], 
            scopes=scope
        )
        
        client = gspread.authorize(creds)
        spreadsheet_name = st.secrets["sheets"]["spreadsheet_name"]
        spreadsheet = client.open(spreadsheet_name)
        
        # Create sheet name
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
        sheet_name = sanitize_sheet_name(f"{nombre} - {timestamp}")
        
        try:
            worksheet = spreadsheet.add_worksheet(title=sheet_name, rows=1000, cols=10)
        except gspread.exceptions.APIError:
            sheet_name = sanitize_sheet_name(f"{nombre} - {timestamp} (2)")
            worksheet = spreadsheet.add_worksheet(title=sheet_name, rows=1000, cols=10)
        
        # Calculate percentages
        def calc_pct(score, total):
            return (score/total*100) if total > 0 else 0
        
        # Format score texts
        listening_text = f"AUTO-GRADED: {scores.get('listening_score', 0)}/{scores.get('listening_total', 0)} ({calc_pct(scores.get('listening_score', 0), scores.get('listening_total', 1)):.1f}%)"
        grammar_text = f"AUTO-GRADED: {scores.get('grammar_score', 0)}/{scores.get('grammar_total', 0)} ({calc_pct(scores.get('grammar_score', 0), scores.get('grammar_total', 1)):.1f}%)"
        vocabulary_text = f"AUTO-GRADED: {scores.get('vocabulary_score', 0)}/{scores.get('vocabulary_total', 0)} ({calc_pct(scores.get('vocabulary_score', 0), scores.get('vocabulary_total', 1)):.1f}%)"
        workplace_text = f"AUTO-GRADED: {scores.get('workplace_score', 0)}/{scores.get('workplace_total', 0)} ({calc_pct(scores.get('workplace_score', 0), scores.get('workplace_total', 1)):.1f}%)"
        writing_text = f"AUTO-GRADED: {scores.get('writing_score', 0)}/{scores.get('writing_total', 0)} ({calc_pct(scores.get('writing_score', 0), scores.get('writing_total', 1)):.1f}%)"
        reading1_text = f"AUTO-GRADED: {scores.get('reading1_score', 0)}/{scores.get('reading1_total', 0)} ({calc_pct(scores.get('reading1_score', 0), scores.get('reading1_total', 1)):.1f}%)"
        reading2_text = f"AUTO-GRADED: {scores.get('reading2_score', 0)}/{scores.get('reading2_total', 0)} ({calc_pct(scores.get('reading2_score', 0), scores.get('reading2_total', 1)):.1f}%)"
        
        total_score = scores.get('total_score', 0)
        total_possible = scores.get('total_possible', 0)
        total_pct = calc_pct(total_score, total_possible)
        
        # Build data
        data = [
            ["FUTURE 3 2e - FINAL TEST SUBMISSION"],
            [""],
            ["Student Information"],
            ["Name:", nombre],
            ["Email:", email],
            ["Class:", clase],
            ["Submission Time:", datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
            [""],
            ["="*80],
            ["SCORE SUMMARY"],
            ["="*80],
            [""],
            ["Section", "Score", "Percentage"],
            ["Listening (12 pts)", f"{scores.get('listening_score', 0)}/12", f"{calc_pct(scores.get('listening_score', 0), 12):.1f}%"],
            ["Grammar (26 pts)", f"{scores.get('grammar_score', 0)}/26", f"{calc_pct(scores.get('grammar_score', 0), 26):.1f}%"],
            ["Vocabulary (8 pts)", f"{scores.get('vocabulary_score', 0)}/8", f"{calc_pct(scores.get('vocabulary_score', 0), 8):.1f}%"],
            ["Workplace Skills (8 pts)", f"{scores.get('workplace_score', 0)}/8", f"{calc_pct(scores.get('workplace_score', 0), 8):.1f}%"],
            ["Writing (4 pts)", f"{scores.get('writing_score', 0)}/4", f"{calc_pct(scores.get('writing_score', 0), 4):.1f}%"],
            ["Reading I (5 pts)", f"{scores.get('reading1_score', 0)}/5", f"{calc_pct(scores.get('reading1_score', 0), 5):.1f}%"],
            ["Reading II (5 pts)", f"{scores.get('reading2_score', 0)}/5", f"{calc_pct(scores.get('reading2_score', 0), 5):.1f}%"],
            [""],
            ["TOTAL", f"{total_score}/{total_possible}", f"{total_pct:.1f}%"],
            [""],
            ["="*80],
            ["LISTENING SECTION (12 points)"],
            ["="*80],
            [""]
        ]
        
        # Add listening
        if listening:
            for line in listening.split('\n'):
                data.append([line])
        data.extend([[""], [listening_text], [""]])
        
        # Add grammar
        data.extend([
            ["="*80],
            ["GRAMMAR SECTION (26 points)"],
            ["="*80],
            [""]
        ])
        if grammar:
            for line in grammar.split('\n'):
                data.append([line])
        data.extend([[""], [grammar_text], [""]])
        
        # Add vocabulary
        data.extend([
            ["="*80],
            ["VOCABULARY SECTION (8 points)"],
            ["="*80],
            [""]
        ])
        if vocabulary:
            for line in vocabulary.split('\n'):
                data.append([line])
        data.extend([[""], [vocabulary_text], [""]])
        
        # Add workplace
        data.extend([
            ["="*80],
            ["WORKPLACE SKILLS SECTION (8 points)"],
            ["="*80],
            [""]
        ])
        if workplace:
            for line in workplace.split('\n'):
                data.append([line])
        data.extend([[""], [workplace_text], [""]])
        
        # Add writing
        data.extend([
            ["="*80],
            ["WRITING SECTION (4 points)"],
            ["="*80],
            [""]
        ])
        if writing:
            for line in writing.split('\n'):
                data.append([line])
        data.extend([[""], [writing_text], [""]])
        
        # Add reading1
        data.extend([
            ["="*80],
            ["READING I SECTION (5 points)"],
            ["="*80],
            [""]
        ])
        if reading1:
            for line in reading1.split('\n'):
                data.append([line])
        data.extend([[""], [reading1_text], [""]])
        
        # Add reading2
        data.extend([
            ["="*80],
            ["READING II SECTION (5 points)"],
            ["="*80],
            [""]
        ])
        if reading2:
            for line in reading2.split('\n'):
                data.append([line])
        data.extend([[""], [reading2_text], [""]])
        
        # Add security metrics
        data.extend([
            [""],
            ["="*80],
            ["SECURITY METRICS"],
            ["="*80],
            ["Tab switches:", switches],
            ["Status:", "HIGH ACTIVITY - Review recommended" if switches > 5 else "Normal activity"]
        ])
        
        # Write data
        worksheet.update('A1', data, value_input_option='RAW')
        
        # Format headers
        worksheet.format('A1', {'textFormat': {'bold': True, 'fontSize': 14}})
        worksheet.format('A3', {'textFormat': {'bold': True}, 'backgroundColor': {'red': 0.9, 'green': 0.9, 'blue': 0.9}})
        
        print(f"\n{'='*50}")
        print(f"✅ Sheet created: {sheet_name}")
        print(f"✅ Total rows: {len(data)}")
        print(f"{'='*50}\n")
        
        return True
        
    except Exception as e:
        raise Exception(f"Error saving to Google Sheets: {str(e)}")