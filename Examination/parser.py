import re
import json
import os

cyber_q = """
1. What refers to the state of the well-being of information and infrastructure in which the possibility of theft, tampering, or disruption of information and services is kept low or tolerable? A. Security Challenge B. Information Security C. Information Assurance Technical Framework D. Cyber Kill Chain
2. Which element of information security is defined as the assurance that information is accessible only to authorized people? A. Confidentiality B. Integrity C. Availability D. Authenticity
3. In the Security, Functionality, and Usability Triangle, what does the "Usability" component represent? A. The set of features provided by the system B. The restrictions imposed on accessing the system C. The GUI components used to design the system for ease of use D. The mathematical functions used to verify block data
4. Which mathematical equation accurately represents the components of a security attack? A. Attacks = Motive(Goal) + Method + Vulnerability B. Attacks = Functionality + Usability + Security C. Attacks = Reconnaissance + Scanning + Exploitation D. Attacks = Tactics + Techniques + Procedures
5. Which classification of attack involves intercepting and monitoring network traffic and data flow without tampering with the data? A. Active Attacks B. Close-in Attacks C. Insider Attacks D. Passive Attacks
6. What type of attack occurs when attackers tamper with hardware or software at its source or when it is in transit before installation? A. Distribution Attacks B. Close-in Attacks C. Insider Attacks D. Active Attacks
7. Which information security attack vector focuses on stealing information from the victim machine without the user's awareness and is generally targeted at large companies and government networks? A. Botnet B. Advanced Persistent Threats (APT) C. Ransomware D. Phishing
8. What type of malware restricts access to the computer system's files and folders and demands an online payment to remove the restrictions? A. Virus B. Worm C. Ransomware D. Botnet
9. Which proprietary information security standard provides comprehensive requirements for organizations that handle cardholder information for major debit, credit, and ATM cards? A. ISO/IEC 27001:2013 B. Payment Card Industry Data Security Standard (PCI DSS) C. Health Insurance Portability and Accountability Act (HIPAA) D. General Data Protection Regulation (GDPR)
10. Under HIPAA, which rule establishes national standards to protect individuals' electronic personal health information that is created, received, used, or maintained by a covered entity? A. Privacy Rule B. Enforcement Rule C. Security Rule D. Electronic Transactions and Code Set Standards
11. Under the Sarbanes-Oxley (SOX) Act, which title mandates that senior executives take individual responsibility for the accuracy and completeness of corporate financial reports? A. Title I: Public Company Accounting Oversight Board B. Title II: Auditor Independence C. Title III: Corporate Responsibility D. Title IV: Enhanced Financial Disclosures
12. Which regulation, drafted by the European Union, is one of the most stringent privacy and security laws globally and imposes obligations on organizations anywhere that collect data related to people in the EU? A. Sarbanes-Oxley (SOX) Act B. Digital Millennium Copyright Act (DMCA) C. Data Protection Act 2018 (DPA) D. General Data Protection Regulation (GDPR)
13. According to the GDPR Data Protection Principles, which principle states that you must keep personal data accurate and up to date? A. Data minimization B. Accuracy C. Storage limitation D. Purpose limitation
14. In the Cyber Kill Chain methodology, what phase involves an adversary collecting as much information about the target as possible to probe for weak points before actually attacking? A. Exploitation B. Reconnaissance C. Delivery D. Weaponization
15. What phase of the Cyber Kill Chain is responsible for establishing two-way communication between the victim's system and an adversary-controlled server? A. Installation B. Command and Control C. Actions on Objectives D. Delivery
16. What does the term "Tactics" refer to in Tactics, Techniques, and Procedures (TTPs)? A. The technical methods used by an attacker to achieve intermediate results B. The organizational approach followed by the threat actors to launch an attack C. A guideline that describes the way an attacker performs their attack from beginning to end D. The process of covering tracks to prevent detection
17. Which of the following is an example of a computed Indicator of Compromise (IoC)? A. IP addresses B. E-mail addresses C. Hash values D. Executing a PowerShell script
18. What category of Indicators of Compromise (IoC) includes URLs, domain names, and IP addresses? A. E-mail Indicators B. Network Indicators C. Host-Based Indicators D. Behavioral Indicators
19. Which hacker class consists of unskilled individuals who compromise systems by running scripts, tools, and software developed by real hackers? A. Gray Hats B. Script Kiddies C. Suicide Hackers D. State-Sponsored Hackers
20. Which threat actors are employed by the government to penetrate and gain top-secret information from the systems of other government or military organizations? A. State-Sponsored Hackers B. Hacktivists C. Industrial Spies D. Criminal Syndicates
21. What is the first phase of the hacking cycle? A. Scanning B. Maintaining Access C. Reconnaissance D. Clearing Tracks
22. Which reconnaissance technique involves looking through an organization's trash for discarded sensitive information? A. Sniffing B. Footprinting C. Dumpster diving D. Wiretapping
23. During which hacking phase does an attacker try to retain their ownership of the system by installing a backdoor or a Trojan? A. Scanning B. Gaining Access C. Maintaining Access D. Clearing Tracks
24. What technique involves hiding data within other data, such as in image and sound files, to avoid detection? A. Steganography B. Spoofing C. Tunneling D. Phishing
25. What is the important distinction between ethical hackers and crackers? A. Tools used B. Target selection C. Technical knowledge D. Consent
26. Which of the following is considered a non-technical skill for an ethical hacker? A. In-depth knowledge of networking concepts B. The ability to quickly learn and adapt to new technologies C. High technical knowledge of how to launch attacks D. In-depth knowledge of major operating environments
27. What advanced Google hacking operator restricts search results to the specified site or domain? A. inurl: B. site: C. info: D. link:
28. Which Google advanced search operator restricts results to only the pages containing all the query terms specified in the URL? A. allinurl: B. allintitle: C. inanchor: D. allinanchor:
29. Which advanced Google search operator displays Google's cached version of a web page instead of the current version? A. info: B. related: C. cache: D. filetype:
30. What footprinting tool automatically extracts targeted contact data (e-mail, phone, fax) and meta tags from a website? A. Whois Lookup B. ICMP Traceroute C. Web Data Extractor D. Nmap
31. In the Windows operating system, what is the default command used to perform an ICMP traceroute? A. traceroute B. tcptraceroute C. ping D. tracert
32. What security scanner explores computer networks to discover hosts, ports, and services, thus creating a "map" of the network? A. Web Data Extractor B. Nmap C. MegaPing D. Unicornscan
33. When using Unicornscan, what value in the acquired scan result helps identify the OS of the target machine? A. IP Address B. Port number C. TTL values D. MAC address
34. What Windows utility helps in troubleshooting NetBIOS name resolution problems and allows attackers to enumerate NetBIOS over TCP/IP statistics? A. Netscan B. Nbtstat C. NetBIOS Enumerator D. Traceroute
35. Which nbtstat parameter purges the name cache and reloads all #PRE-tagged entries from the Lmhosts file? A. -c B. -r C. -R D. -RR
36. Which information security element guarantees that the sender of a message cannot later deny having sent it, and the recipient cannot deny receiving it? A. Authenticity B. Integrity C. Availability D. Non-repudiation
37. Which cyber law provides a comprehensive framework for ensuring the effectiveness of information security controls over information resources that support federal operations and assets? A. The Digital Millennium Copyright Act (DMCA) B. The Federal Information Security Management Act (FISMA) C. Health Insurance Portability and Accountability Act (HIPAA) D. Sarbanes-Oxley (SOX) Act
38. What type of attack leverages backdoors created by software or hardware vendors at the time of manufacture? A. Distribution Attacks B. Close-in Attacks C. Passive Attacks D. Active Attacks
39. In the Cyber Kill Chain, which phase immediately follows the Weaponization phase? A. Exploitation B. Installation C. Delivery D. Command and Control
40. Which of the following is considered a behavioral Indicator of Compromise (IoC)? A. Unusual HTML response size B. File hashes C. Domain names D. Executing a PowerShell script
"""

cyber_a = """
1. B
2. A
3. C
4. A
5. D
6. A
7. B
8. C
9. B
10. C
11. C
12. D
13. B
14. B
15. B
16. C
17. C
18. B
19. B
20. A
21. C
22. C
23. C
24. A
25. D
26. B
27. B
28. A
29. C
30. C
31. D
32. B
33. C
34. B
35. C
36. D
37. B
38. A
39. C
40. D
"""

mobile_q = """
1. What benefit allows a mobile app user to access and share information anytime or anywhere? A. Productivity B. Personalization C. Convenience D. Security
2. Which benefit of using mobile apps involves changing settings based on preferences and receiving real-time notifications? A. Convenience B. Personalization C. Productivity D. Compatibility
3. Which benefit of using mobile apps allows users to write, read, and present their reports using only their mobile phones? A. Productivity B. Convenience C. Securing users D. Personalization
4. What does an Integrated Development Environment (IDE) typically consist of? A. An emulator, a database, and an operating system B. A code editor, compiler, debugger, and a GUI builder C. A web browser, standard web technologies, and plugins D. A server, an intent filter, and a manifest file
5. Which IDE is the official environment for Android application development and is based on IntelliJ IDEA? A. Xcode B. Xamarin C. Android Studio D. Apache Cordova
6. Which development environment allows users to build apps and run them directly on their Apple devices? A. Corona B. Android Studio C. Xamarin D. Xcode
7. What programming language was created by Apple for iOS, OS X, and watchOS development? A. Kotlin B. Swift C. Lua D. C++
8. Which development environment extends the .NET developer platform with tools and libraries specifically for building cross-platform apps? A. Xamarin B. Corona C. Apache Cordova D. Android Studio
9. Which free, cross-platform framework is ideal for creating mobile apps and games and uses the Lua scripting language? A. Apache Cordova B. Corona C. Xcode D. Xamarin
10. Which open-source mobile development framework allows the use of standard web technologies like HTML5, CSS3, and JavaScript? A. Android Studio B. Xamarin C. Apache Cordova D. Corona
11. Which app development challenge involves addressing the needs of target users and studying the current market scenario? A. Supporting multiple screen types B. Securing users C. Maximizing app performance D. Understanding the market and the user
12. Which app development challenge affects how screens and UI elements are designed due to the different sizes and shapes of devices? A. Supporting multiple screen types B. Remaining compatible with older versions C. Maximizing app performance D. Understanding the market and the user
13. The performance of an app is affected by factors such as battery life, multimedia content, and internet access under which challenge? A. Supporting multiple screen types B. Maximizing app performance C. Securing users D. Remaining compatible with older versions
14. In the challenge of securing users, what is considered the most valuable asset that must be protected at all times? A. The app's source code B. The device's battery life C. The users' data D. The manifest file
15. Why is remaining compatible with older versions considered a challenge in mobile app development? A. Older versions use different programming languages B. Not all users may have upgraded or may be able to upgrade their devices C. Emulators cannot run older versions of operating systems D. Cross-platform frameworks do not support older devices
16. Which phase of the app development workflow involves installing the chosen IDE, creating an emulator, and connecting hardware devices? A. Development B. Building and Running C. Setup D. Publishing
17. During which app development workflow phase do you write code, design a UI, and create resources for different device types? A. Setup B. Development C. Debugging, Profiling, and Testing D. Publishing
18. Which workflow phase involves building the project into a package that can be installed and run on an emulator or an Android-powered device? A. Debugging, Profiling, and Testing B. Setup C. Development D. Building and Running
19. Which iterative phase focuses on eliminating bugs and optimizing app performance? A. Debugging, Profiling, and Testing B. Building and Running C. Setup D. Publishing
20. During the "Publishing" phase of the workflow, what is done to the app? A. It is written and designed for a UI B. It is tested for bugs and optimized C. It is configured, built for release, and distributed to users D. It is installed on a local emulator for the first time
21. Which programming language used in Android development combines object-oriented and functional programming features? A. C++ B. Kotlin C. Swift D. C#
22. In Kotlin, which keyword is used to declare a variable that never changes? A. var B. val C. int D. constant
23. In Kotlin, which keyword is used to declare a variable that can change? A. val B. string C. let D. var
24. What are the essential building blocks of an Android app called? A. Intent filters B. App components C. Manifest files D. Development environments
25. Which app component is the entry point for interacting with the user and represents a single screen with a user interface? A. Broadcast receiver B. Service C. Activity D. Content provider
26. Which app component runs in the background to perform long-running operations or work for remote processes? A. Service B. Activity C. Intent D. Broadcast receiver
27. Which app component enables the system to deliver events, such as a low battery announcement, outside of a regular user flow? A. Content provider B. Service C. Activity D. Broadcast receiver
28. Which app component manages a shared set of app data that can be requested by another app? A. Content provider B. Broadcast receiver C. Intent filter D. Service
29. What is defined as a message by an Intent object that describes an action to perform and activates activities, services, and broadcast receivers? A. A manifest B. An emulator C. An intent D. A category
30. What file details the components that exist in an Android app? A. MainActivity.java B. AndroidManifest.xml C. AppTheme.css D. strings.xml
31. What is the root element of the AndroidManifest.xml file? A. <application> B. <activity> C. <intent-filter> D. <manifest>
32. Which element must be the last element inside the <manifest> element? A. <application> B. <activity> C. <provider> D. <action>
33. Which two elements are required in the manifest file and should occur only once? A. <activity> and <service> B. <manifest> and <application> C. <intent-filter> and <action> D. <receiver> and <provider>
34. In the manifest file's app components, what subclass does the <receiver> tag represent? A. Activity B. Service C. BroadcastReceiver D. ContentProvider
35. Which manifest element specifies the types of intents that an activity, service, or broadcast receiver can respond to? A. <category> B. <action> C. <uses-permission> D. <intent-filter>
36. Which programming language used in Android development is close to C# and Java, making it easy for programmers to switch between them? A. Kotlin B. Swift C. C++ D. Lua
37. Which element in the AndroidManifest.xml file contains sub-elements that declare each of the application's components? A. <manifest> B. <application> C. <intent-filter> D. <activity>
38. In the manifest file, what serves as the default icon and label for each of the app's components? A. The icon and label set in the <intent-filter> element B. The icon and label set in the <manifest> element C. The icon and label set in the <application> element D. The icon and label set in the <activity> element
39. What tag is required in the manifest file for each subclass of an Activity? A. <service> B. <receiver> C. <provider> D. <activity>
40. What tag is used in the manifest file to declare each subclass of a Service? A. <service> B. <activity> C. <receiver> D. <intent-filter>
41. What tag is used in the manifest file to declare each subclass of a ContentProvider? A. <provider> B. <service> C. <receiver> D. <action>
42. What must be declared in the manifest file for the app to access protected parts of the system or other apps? A. The app's package name B. The hardware and software features C. The permissions that the app needs D. The default icon and label
43. Which element adds an action to an intent filter? A. <category> B. <action> C. <manifest> D. <provider>
44. Which element adds a category name to an intent filter? A. <action> B. <category> C. <receiver> D. <uses-permission>
45. According to the manifest file guidelines, which element dictates the hardware and software used or required by the app? A. <uses-permission> B. <uses-feature> C. <intent-filter> D. <action>
"""

mobile_a = """
1. C
2. B
3. A
4. B
5. C
6. D
7. B
8. A
9. B
10. C
11. D
12. A
13. B
14. C
15. B
16. C
17. B
18. D
19. A
20. C
21. B
22. B
23. D
24. B
25. C
26. A
27. D
28. A
29. C
30. B
31. D
32. A
33. B
34. C
35. D
36. C
37. B
38. C
39. D
40. A
41. A
42. C
43. B
44. B
45. B
"""

web_q = """
1. What is the standard markup language for creating Web pages, no matter how simple or complex? A. Cascading Style Sheet (CSS) B. HyperText Markup Language (HTML) C. JavaScript D. Application Programming Interface (API)
2. Who introduced HTML as a technology standard in 1993? A. Joe Casabona B. W3Schools C. World Wide Web Consortium D. Tim Berners-Lee
3. Which organization manages the specifications of what is in HTML and what is not? A. World Wide Web Consortium (W3C) B. Apple C. Microsoft D. Adobe
4. What is a critical requirement for saving an HTML document so it can be read as such by web browsers? A. Saving it with a .txt extension B. Saving it with a .html file extension C. Saving it with a .css extension D. Saving it as a Microsoft Word document
5. What component of an HTML document consists of a start tag, content, and an end tag? A. HTML Element B. HTML Attribute C. HTML Property D. HTML Declaration
6. What is placed within an element's opening tag to provide additional styling, and is also known as a name=value pair? A. HTML Element B. HTML Tag C. HTML Attribute D. HTML Form
7. What are the strings or sequence of characters enclosed inside the angle brackets (<,>) called? A. Elements B. Attributes C. Tags D. Values
8. How many levels of headings are available in HTML? A. Three (3) levels B. Four (4) levels C. Five (5) levels D. Six (6) levels
9. Which attribute specifies the URL of the webpage the link goes to? A. src B. href C. alt D. rel
10. What type of URL directs a user to a file within the same website? A. Absolute URL B. Relative URL C. External URL D. Static URL
11. What tag is used to construct an alternative way to interact with the server and collect user inputs? A. <table> B. <ul> C. <form> D. <div>
12. In an HTML table, which tag indicates the top row that acts as a title for the type of information in each column? A. <tr> B. <td> C. <th> D. <tbody>
13. Which attribute is used to join two or more columns in an HTML table? A. rowspan B. border C. margin D. colspan
14. Which tag tells the browser what type of document is about to be processed, without which the HTML document will not work? A. <html> B. <!DOCTYPE> C. <head> D. <title>
15. Which HTML tag is also referred to as the "root element" and is the container for all other HTML elements except for <!DOCTYPE>? A. <head> B. <meta> C. <body> D. <html>
16. Which tag is used to specify the page description, author of the document, character coding, and other data about data? A. <title> B. <script> C. <meta> D. <link>
17. Which tag defines the connection between the current document and an external source? A. <link> B. <script> C. <meta> D. <style>
18. What language provides the style and describes how a webpage should look in terms of colors, fonts, and spacing? A. HyperText Markup Language B. JavaScript C. Cascading Style Sheet D. Extensible Markup Language
19. In a CSS syntax or ruleset, what do you call the specific HTML element to be styled? A. Declaration B. Property C. Selector D. Value
20. What do you call the approach when the CSS ruleset is placed inside the HTML document using the <style> tag? A. External Style Sheet B. Internal Style Sheet C. Inline Style Sheet D. Font Stack
21. When using an External Style Sheet, what tag is used in the head of the HTML document to reference the separate file? A. <style> B. <meta> C. <body> D. <link>
22. What CSS process uses a comma-separated list of fonts from highest to lowest priority to define the font? A. Font stack B. Font style C. Font weight D. Font size
23. Which CSS property uses units of measurement such as pixels (px) and percentages (%) to resize text? A. font-family B. font-weight C. text-align D. font-size
24. Which CSS property applies different boldness to text using values such as normal, lighter, bold, and bolder? A. font-style B. text-decoration C. font-weight D. text-align
25. Which CSS property allows emphasis lines to be added to text, such as underline, overline, and line-through? A. font-style B. text-decoration C. text-align D. font-weight
26. Which method defines colors in CSS using a six-character code preceded by a # symbol? A. RGB B. Color names C. Hexadecimal (hex) values D. System default
27. Which descriptor value is used to set the background image without repetition? A. repeat-x B. repeat-y C. no-repeat D. auto
28. In the CSS box model, what property adds spacing around the content outside of the padding and borders? A. margin B. padding C. canvas D. width
29. Which CSS border style creates a three-dimensional border that looks like it is carved into the canvas? A. Solid B. Ridge C. Outset D. Groove
30. Which tag is used to embed an image or an animated image on an HTML webpage and has no closing tag? A. <canvas> B. <video> C. <img> D. <figure>
31. Within the <img> tag, which attribute is used to determine an alternate text for the image? A. src B. href C. alt D. style
32. What HTML tag is used to define an unordered list that is marked by bullets? A. <ol> B. <li> C. <ul> D. <dl>
33. In an HTML description list, which tag is used to describe each term? A. <dl> B. <dt> C. <dd> D. <li>
34. Which tag is specifically used to color or mark up a part of a text or document? A. <div> B. <span> C. <nav> D. <p>
35. What HTML tag represents a page section specifically reserved for major blocks of navigation links? A. <ul> B. <form> C. <div> D. <nav>
36. What symbol is used to specify the unique ID of an element in an HTML link? A. @ B. # C. * D. %
37. Which attribute of the <label> tag must be equal to the ID attribute of the <input> element to attach them? A. name B. value C. type D. for
38. Which input type allows users to select one of the available options? A. <input type="checkbox"> B. <input type="text"> C. <input type="radio"> D. <input type="button">
39. Which input type allows users to select as many options as possible out of the available options? A. <input type="radio"> B. <input type="checkbox"> C. <input type="submit"> D. <input type="date">
40. What is the expected format for the <input type="date"> control? A. hh:mm B. yyyy-mm C. Week#-yyyy D. mm-dd-yyyy
41. Which input type displays a button for sending the form data to a form handler? A. <input type="reset"> B. <input type="submit"> C. <input type="button"> D. <button type="submit">
42. In an HTML form, which attribute specifies the address where the submitted data will be sent? A. action B. method C. value D. for
43. Which tag is used to define an audio file, using the <source> element for the audio source file? A. <audio> B. <video> C. <canvas> D. <sound>
44. Which attribute is used to display a thumbnail before playing a video in the <video> tag? A. controls B. src C. alt D. poster
45. Which tag is used as a container to draw graphics such as paths, boxes, circles, and text, but requires JavaScript to actually draw the graphics? A. <canvas> B. <img> C. <video> D. <figure>
"""

web_a = """
1. B
2. D
3. A
4. B
5. A
6. C
7. C
8. D
9. B
10. B
11. C
12. C
13. D
14. B
15. D
16. C
17. A
18. C
19. C
20. B
21. D
22. A
23. D
24. C
25. B
26. C
27. C
28. A
29. D
30. C
31. C
32. C
33. C
34. B
35. D
36. B
37. D
38. C
39. B
40. D
41. B
42. A
43. A
44. D
45. A
"""

def parse_exam(q_str, a_str):
    answers = {}
    for line in a_str.strip().split('\\n'):
        line = line.strip()
        if not line: continue
        match = re.match(r'(\\d+)\\.\\s*([A-D])', line)
        if match:
            answers[int(match.group(1))] = match.group(2)
            
    questions = []
    
    # Strip random extra characters if any
    q_str = re.sub(r'\\+\\d+', '', q_str)
    
    out_q = q_str.strip() + "\\n999. end A. b B. c C. d D. e"
    # Find iter
    pattern = r'(?P<num>\\d+)\\.\\s+(?P<q>.*?)\\s+A\\.\\s+(?P<a>.*?)\\s+B\\.\\s+(?P<b>.*?)\\s+C\\.\\s+(?P<c>.*?)\\s+D\\.\\s+(?P<d>.*?)\\s*(?=\\n\\d+\\.\\s|$)'
    matches = list(re.finditer(pattern, out_q, re.DOTALL))
    
    for m in matches:
        num = int(m.group('num'))
        if num == 999: break
        
        q_text = m.group('q').strip().replace('\\n', ' ')
        opts = [
            m.group('a').strip().replace('\\n', ' '),
            m.group('b').strip().replace('\\n', ' '),
            m.group('c').strip().replace('\\n', ' '),
            m.group('d').strip().replace('\\n', ' ')
        ]
        
        ans_letter = answers.get(num)
        ans_idx = ord(ans_letter) - ord('A') if ans_letter else 0
        correct_ans = opts[ans_idx]
        
        questions.append({
            "question": q_text,
            "options": opts,
            "answer": correct_ans
        })
        
    return questions

os.makedirs('/Users/joshuawaymanarabejo/Documents/Projects/Websites/Examination/data', exist_ok=True)

with open('/Users/joshuawaymanarabejo/Documents/Projects/Websites/Examination/data/cyber_security.json', 'w') as f:
    json.dump(parse_exam(cyber_q, cyber_a), f, indent=2)

with open('/Users/joshuawaymanarabejo/Documents/Projects/Websites/Examination/data/mobile_systems.json', 'w') as f:
    json.dump(parse_exam(mobile_q, mobile_a), f, indent=2)

with open('/Users/joshuawaymanarabejo/Documents/Projects/Websites/Examination/data/web_systems.json', 'w') as f:
    json.dump(parse_exam(web_q, web_a), f, indent=2)
    
print("Parsed and saved JSON files.")
