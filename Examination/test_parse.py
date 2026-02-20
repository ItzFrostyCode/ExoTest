import re

q_str = """1. What refers to the state of the well-being of information and infrastructure in which the possibility of theft, tampering, or disruption of information and services is kept low or tolerable? A. Security Challenge B. Information Security C. Information Assurance Technical Framework D. Cyber Kill Chain
2. Which element of information security is defined as the assurance that information is accessible only to authorized people? A. Confidentiality B. Integrity C. Availability D. Authenticity"""

# Let's split by line since each line seems to be a question in the provided text.
for line in q_str.strip().split('\n'):
    m = re.match(r'(\d+)\.\s+(.*?)\s+A\.\s+(.*?)\s+B\.\s+(.*?)\s+C\.\s+(.*?)\s+D\.\s+([^A-Z]*.*?)(\s*\+1)?$', line.strip())
    if m:
        print(m.group(1), "MATCHED")
    else:
        print("FAIL:", line)

