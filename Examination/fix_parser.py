import re
import json

with open("parser.py", "r", encoding="utf-8") as f:
    text = f.read()

# Extract the three blocks of text
def extract_block(var_name, text):
    pattern = rf'{var_name}\s*=\s*\"\"\"(.*?)\"\"\"'
    match = re.search(pattern, text, re.DOTALL)
    if match: return match.group(1)
    return ""

cyber_q = extract_block("cyber_q", text)
cyber_a = extract_block("cyber_a", text)
mobile_q = extract_block("mobile_q", text)
mobile_a = extract_block("mobile_a", text)
web_q = extract_block("web_q", text)
web_a = extract_block("web_a", text)

def parse_exam(q_str, a_str):
    answers = {}
    
    # normalize all newlines to standard spaces, remove invisible unicode separators
    a_str_clean = re.sub(r'\s+', ' ', a_str)
    # find all number-letter pairs: "1. B 2. A ..."
    ans_matches = re.finditer(r'(\d+)\.\s*([A-D])', a_str_clean)
    for m in ans_matches:
        answers[int(m.group(1))] = m.group(2)

    q_str_clean = re.sub(r'\s+', ' ', q_str)
    # also remove the trailing "+1" things the user had
    q_str_clean = re.sub(r'\+\d+', '', q_str_clean)
    
    questions = []
    
    # We can split by "\s+\d+\.\s+" but we need the first one. Let's just use re.finditer
    # with lookaheads
    pattern = r'(?P<num>\d+)\.\s+(?P<q>.*?)\s+A\.\s+(?P<a>.*?)\s+B\.\s+(?P<b>.*?)\s+C\.\s+(?P<c>.*?)\s+D\.\s+(?P<d>.*?)\s*(?=\d+\.\s+|$)'
    matches = list(re.finditer(pattern, q_str_clean))
    
    for m in matches:
        num = int(m.group('num'))
        q_text = m.group('q').strip()
        opts = [
            m.group('a').strip(),
            m.group('b').strip(),
            m.group('c').strip(),
            m.group('d').strip()
        ]
        
        ans_letter = answers.get(num)
        ans_idx = ord(ans_letter) - ord('A') if ans_letter else 0
        correct_ans = opts[ans_idx]
        
        questions.append({
            "id": num, # useful for debugging
            "question": q_text,
            "options": opts,
            "answer": correct_ans
        })
        
    return questions

import os
os.makedirs('data', exist_ok=True)

for name, q, a in [
    ('cyber_security', cyber_q, cyber_a),
    ('mobile_systems', mobile_q, mobile_a),
    ('web_systems', web_q, web_a)
]:
    data = parse_exam(q, a)
    print(f"Parsed {len(data)} questions for {name}")
    with open(f"data/{name}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
