"""
Personal Portfolio - Dipesh Bhosale
DevOps SRE Professional
"""

import streamlit as st
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Dipesh Bhosale | DevOps SRE Portfolio",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
css_file = Path(__file__).parent / "style.css"
if css_file.exists():
    with open(css_file, encoding='utf-8') as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Hero Section with Contact Info
col_main, col_contact = st.columns([2.2, 1])

with col_main:
    st.markdown("""
        <div class="hero-section">
            <h1 class="hero-title">Dipesh Bhosale</h1>
            <h2 class="hero-subtitle">DevOps Site Reliability Engineer</h2>
            <div class="hero-description">
                Experienced DevOps SRE with 2.7+ years at Wipro Limited, specializing in Microsoft Azure DevOps.
                Expert in cloud infrastructure, incident management, and reliability engineering.
            </div>
            <div style="margin-top: 35px; padding: 16px 24px; background: rgba(255,255,255,0.95); border-radius: 12px; border: 2px solid rgba(255,255,255,0.3); backdrop-filter: blur(10px); position: relative; z-index: 1;">
                <p style="margin: 0; color: #1a1a1a; font-size: 0.9rem; font-weight: 500;">
                    <strong style="color: #0a0a0a; font-weight: 700;">Languages:</strong> English, Hindi, Marathi
                </p>
            </div>
        </div>
    """, unsafe_allow_html=True)

with col_contact:
    # Resume download button
    resume_file = Path(__file__).parent / "assets" / "resume.pdf"
    if resume_file.exists():
        with open(resume_file, "rb") as pdf_file:
            pdf_bytes = pdf_file.read()
    
    st.markdown("""
        <div style="padding-top: 0px;">
            <div class="contact-card-small">
                <span class="contact-icon-small">EMAIL</span>
                <div>
                    <div class="contact-label-small">Email Address</div>
                    <div class="contact-value-small">
                        <a href="mailto:dipbhosale4@gmail.com" 
                           style="color: #000; text-decoration: none; font-size: 0.85rem;">dipbhosale4@gmail.com</a>
                    </div>
                </div>
            </div>
            <div class="contact-card-small">
                <span class="contact-icon-small">PHONE</span>
                <div>
                    <div class="contact-label-small">Mobile Number</div>
                    <div class="contact-value-small">+91 9307340296</div>
                </div>
            </div>
            <div class="contact-card-small">
                <span class="contact-icon-small">LINKEDIN</span>
                <div>
                    <div class="contact-label-small">LinkedIn Profile</div>
                    <div class="contact-value-small">
                        <a href="https://www.linkedin.com/in/dipesh-bhosale-15a44a229/" 
                           target="_blank" style="color: #000; text-decoration: none; font-size: 0.85rem;">View Profile</a>
                    </div>
                    <div style="color: #666; font-size: 0.75rem; margin-top: 4px;">900+ connections</div>
                </div>
            </div>
            <div class="contact-card-small">
                <span class="contact-icon-small">GITHUB</span>
                <div>
                    <div class="contact-label-small">GitHub Profile</div>
                    <div class="contact-value-small">
                        <a href="https://github.com/dipeshbhosale" 
                           target="_blank" style="color: #000; text-decoration: none; font-size: 0.85rem;">View Profile</a>
                    </div>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Resume download as contact card with hyperlink
    if resume_file.exists():
        st.markdown("""
            <div class="contact-card-small" style="margin-top: 14px;">
                <span class="contact-icon-small">RESUME</span>
                <div>
                    <div class="contact-label-small">Download Resume</div>
                    <div class="contact-value-small">
                        <a href="data:application/pdf;base64,{}" 
                           download="Dipesh_Bhosale_Resume.pdf"
                           style="color: #000; text-decoration: none; font-size: 0.85rem;">Download PDF</a>
                    </div>
                </div>
            </div>
        """.format(__import__('base64').b64encode(pdf_bytes).decode()), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Quick Stats
st.markdown('<h2 class="section-title">✨ Professional Highlights</h2>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
        <div class="stat-card">
            <div class="stat-number">2.7+</div>
            <div class="stat-label">Years Experience</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="stat-card">
            <div class="stat-number">500+</div>
            <div class="stat-label">Incidents Resolved</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="stat-card">
            <div class="stat-number">8+</div>
            <div class="stat-label">Certifications</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
        <div class="stat-card">
            <div class="stat-number">99.9%</div>
            <div class="stat-label">SLA Compliance</div>
        </div>
    """, unsafe_allow_html=True)

# Tech Stack (Icons)
st.markdown('<h2 class="section-title">🧩 Tech Stack</h2>', unsafe_allow_html=True)
st.markdown("""
    <div class="tech-stack-grid">
        <div class="tech-item" title="Microsoft Azure">
            <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/azure/azure-original.svg" alt="Azure" />
            <span>Azure</span>
        </div>
        <div class="tech-item" title="Azure DevOps">
            <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/azuredevops/azuredevops-original.svg" alt="Azure DevOps" />
            <span>Azure DevOps</span>
        </div>
        <div class="tech-item" title="Python">
            <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="Python" />
            <span>Python</span>
        </div>
        <div class="tech-item" title="Azure Data Explorer (Kusto)">
            <img src="https://images.credly.com/images/f6178cc3-79de-4b8a-bc54-900af603459e/blob.png" alt="Azure Data Explorer" style="width:48px;height:48px;object-fit:contain;background:#fff;border-radius:12px;padding:4px;" />
            <span>Azure Data Explorer</span>
        </div>
        <div class="tech-item" title="HTML5">
            <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/html5/html5-original.svg" alt="HTML5" />
            <span>HTML5</span>
        </div>
        <div class="tech-item" title="CI/CD Pipelines">
            <div style="width:48px;height:48px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#4facfe,#00f2fe);color:#fff;font-weight:700;border-radius:12px;font-size:0.7rem;letter-spacing:1px;">CI/CD</div>
            <span>CI/CD</span>
        </div>
        <div class="tech-item" title="Generative AI">
            <img src="https://cdn.jsdelivr.net/npm/simple-icons@v9/icons/openai.svg" alt="GenAI" style="width:48px;height:48px;object-fit:contain;filter:invert(30%) sepia(18%) saturate(900%) hue-rotate(108deg) brightness(92%) contrast(95%);background:#fff;border-radius:12px;padding:6px;" />
            <span>GenAI</span>
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Core Competencies
st.markdown('<h2 class="section-title">💡 Core Competencies</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
        <div class="skill-card">
            <h3>Cloud and DevOps</h3>
            <ul>
                <li>Microsoft Azure Cloud</li>
                <li>Azure DevOps Platform</li>
                <li>CI/CD Pipelines (Classic and YAML)</li>
                <li>Infrastructure as Code</li>
                <li>Azure Portal Administration</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="skill-card">
            <h3>Programming and Scripting</h3>
            <ul>
                <li>PowerShell Automation</li>
                <li>Python Development</li>
                <li>KQL (Kusto Query Language)</li>
                <li>SQL Database Queries</li>
                <li>HTML/HTML5</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
        <div class="skill-card">
            <h3>Site Reliability Engineering</h3>
            <ul>
                <li>Incident and Problem Management</li>
                <li>Root Cause Analysis (RCA)</li>
                <li>On-call Support (24/7)</li>
                <li>SLA Management</li>
                <li>Azure Data Explorer</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Current Role Overview
st.markdown('<h2 class="section-title">💼 Current Position</h2>', unsafe_allow_html=True)

st.markdown("""
    <div class="experience-card">
        <div class="exp-header">
            <div>
                <h3 class="exp-title">DevOps Site Reliability Engineer</h3>
                <p class="exp-company">Wipro Limited - Microsoft Azure DevOps Project</p>
            </div>
            <div class="exp-duration" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); color: white; padding: 12px 24px; border-radius: 25px; font-size: 1.05rem; font-weight: 700; box-shadow: 0 4px 15px rgba(79, 172, 254, 0.4);">May 2022 - Present | 2.7+ Years</div>
        </div>
        <p class="exp-description">
            Driving reliability and operational excellence for Microsoft Azure DevOps services by supporting critical service components, managing incident flows, automating deployments through CI/CD pipelines, and ensuring stable, uninterrupted service delivery for enterprise customers.
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# What I Do
st.markdown('<h2 class="section-title">🚀 What I Do</h2>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class="strength-card">
            <h4>Azure DevOps Operations</h4>
            <ul>
                <li>Worked on Azure Repos, Boards, Pipelines and Artifacts</li>
                <li>Worked on Bugs, User Stories, and daily Tasks</li>
                <li>Worked sprint-wise on Azure DevOps service deployments using Azure CI/CD Pipelines (Classic and YAML)</li>
                <li>Create/Modify wiki as per new services and updates</li>
            </ul>
        </div>
        <br>
        <div class="strength-card">
            <h4>Data Analysis and Monitoring</h4>
            <ul>
                <li>Worked on SQL Server to extract relevant data for investigation and analysis</li>
                <li>Gained a solid understanding of KQL scripts, allowing intermediate-level modification of monitor queries</li>
                <li>Skilled in using AI platforms for rapid problem-solving, enhancing efficiency in scripting, communication, and data analysis</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class="strength-card">
            <h4>Incident and Escalation Management</h4>
            <ul>
                <li>Being active as a weekend primary On-call for High Severity issues</li>
                <li>Managed incoming volumes, customer incidents, and escalations, ensuring all tasks were managed promptly</li>
                <li>Able to understand the stakeholder's issues/escalations and providing the root cause and resolution</li>
                <li>Quickly adapted to new environments and proactively took ownership to resolve issues, consistently meeting SLAs</li>
            </ul>
        </div>
        <br>
        <div class="strength-card">
            <h4>Problem Solving and Development</h4>
            <ul>
                <li>Identified bugs in the functionality and features in customer service and reported to Microsoft developers and done with the follow-ups/resolution</li>
                <li>Demonstrated strong problem-solving skills by providing root causes and implementing effective resolutions</li>
                <li>Vibe Coding (Clean, Readable and Maintainable Code Practices)</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Education Section
st.markdown('<h2 class="section-title">🎓 Education</h2>', unsafe_allow_html=True)

st.markdown("""
    <div class="experience-card">
        <div class="exp-header">
            <div>
                <h3 class="exp-title">Bachelor's Degree - B.Sc. (Computer Science)</h3>
                <p class="exp-company">College of Computer Science and Information Technology, Latur, Maharashtra</p>
            </div>
            <div class="exp-duration" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 12px 24px; border-radius: 25px; font-size: 1.1rem; font-weight: 700; box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);">CGPA: 8.0</div>
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Certifications and Awards Section
col1, col2 = st.columns(2)

with col1:
    st.markdown('<h2 class="section-title">🏆 Certifications</h2>', unsafe_allow_html=True)
    st.markdown("""
        <div class="cert-card-large">
            <div class="cert-header">
                <img src="https://images.credly.com/size/340x340/images/be8fcaeb-c769-4858-b567-ffaaa73ce8cf/image.png" 
                     alt="Azure Fundamentals" style="width: 100px; height: 100px; object-fit: contain; margin-right: 20px;">
                <div>
                    <h3>Microsoft Azure Fundamentals (AZ-900)</h3>
                    <p class="cert-issuer">Microsoft</p>
                </div>
            </div>
        </div>
        <br>
        <div class="cert-card-large">
            <div class="cert-header">
                <img src="https://github.githubassets.com/images/modules/site/copilot/copilot.png" 
                     alt="GitHub Copilot" style="width: 100px; height: 100px; object-fit: contain; margin-right: 20px; background: #000; padding: 10px; border-radius: 10px;">
                <div>
                    <h3>GitHub Copilot Certification</h3>
                    <p class="cert-issuer">GitHub</p>
                </div>
            </div>
        </div>
        <br>
        <div class="cert-card-large">
            <h4 style="color: #000; margin-bottom: 15px;">Udemy Professional Courses</h4>
            <ul style="list-style: none; padding: 0;">
                <li style="padding: 5px 0; color: #333;">✓ Azure Kubernetes Service (AKS)</li>
                <li style="padding: 5px 0; color: #333;">✓ Ansible Automation</li>
                <li style="padding: 5px 0; color: #333;">✓ Complete DevOps</li>
                <li style="padding: 5px 0; color: #333;">✓ Azure Administrator (AZ-104)</li>
                <li style="padding: 5px 0; color: #333;">✓ PowerShell Scripting</li>
                <li style="padding: 5px 0; color: #333;">✓ Python Programming</li>
                <li style="padding: 5px 0; color: #333;">✓ Terraform Infrastructure as Code</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown('<h2 class="section-title">🌟 Awards Received</h2>', unsafe_allow_html=True)
    st.markdown("""
        <div class="cert-card-large">
            <h4 style="color: #000; margin-bottom: 20px;">Habit Flagbearer Awards</h4>
            <div style="margin-bottom: 20px;">
                <h5 style="color: #000; font-size: 1.1rem; margin-bottom: 8px;">Customer Appreciation Victory League</h5>
                <p style="color: #666; font-size: 0.95rem;">Recognized for exceptional customer service and support excellence</p>
            </div>
            <div style="margin-bottom: 20px;">
                <h5 style="color: #000; font-size: 1.1rem; margin-bottom: 8px;">PWC-CSS Escalation (Being Responsive)</h5>
                <p style="color: #666; font-size: 0.95rem;">Awarded for outstanding responsiveness in critical escalations</p>
            </div>
            <div style="margin-bottom: 20px;">
                <h5 style="color: #000; font-size: 1.1rem; margin-bottom: 8px;">Inspiring Performance</h5>
                <p style="color: #666; font-size: 0.95rem;">Honored for consistently delivering inspiring work performance</p>
            </div>
            <div style="margin-bottom: 20px;">
                <h5 style="color: #000; font-size: 1.1rem; margin-bottom: 8px;">Always Communicate</h5>
                <p style="color: #666; font-size: 0.95rem;">Recognized for maintaining excellent communication standards</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Personal Projects Section
st.markdown('<h2 class="section-title">🔥 Personal Projects</h2>', unsafe_allow_html=True)

# Project 1 - BuzzBot
st.markdown("""
    <div class="project-card">
        <h3 class="project-title">BuzzBot - AI Chatbot Assistant</h3>
        <p class="project-description">
            An intelligent AI chatbot built with Python and Streamlit that chats, searches images, grabs news, 
            finds movies, and reads your files. Clean UI, good vibes, smarter conversations.
        </p>
        <div class="project-details">
            <div><strong>Technologies:</strong> Python, Streamlit, AI/ML</div>
            <div><strong>Key Features:</strong></div>
            <ul>
                <li>Natural language conversation capabilities</li>
                <li>Image search functionality</li>
                <li>Real-time news aggregation</li>
                <li>Movie recommendations and search</li>
                <li>File reading and analysis</li>
                <li>Clean and intuitive user interface</li>
            </ul>
            <div class="project-tags">
                <span class="project-tag">Python</span>
                <span class="project-tag">Streamlit</span>
                <span class="project-tag">AI Chatbot</span>
                <span class="project-tag">NLP</span>
            </div>
        </div>
        <a href="https://lnkd.in/gD5tzHjt" target="_blank" class="project-link" style="display: inline-block; margin-top: 15px; padding: 12px 24px; background: #87ceeb; color: white; text-decoration: none; border-radius: 8px; font-weight: 600;">
            Try BuzzBot Live
        </a>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Project 2 - Video Buddy
st.markdown("""
    <div class="project-card">
        <h3 class="project-title">Video Buddy - AI Video Assistant</h3>
        <p class="project-description">
            Your shortcut from 'Play' to 'Productive'. An AI-powered tool that transforms YouTube videos into 
            actionable insights, helping you learn more in less time without rewatching or manual note-taking.
        </p>
        <div class="project-details">
            <div><strong>Technologies:</strong> Python, Whisper AI, YouTube API, NLP</div>
            <div><strong>Key Features:</strong></div>
            <ul>
                <li>Accepts any YouTube link including Shorts</li>
                <li>Fast or high-quality transcription using Whisper</li>
                <li>Automatic video segmentation for Q&A</li>
                <li>Generates clean, concise bullet-point notes</li>
                <li>One-click download for quick access</li>
                <li>Smart content summarization</li>
            </ul>
            <div class="project-tags">
                <span class="project-tag">Python</span>
                <span class="project-tag">Whisper AI</span>
                <span class="project-tag">YouTube API</span>
                <span class="project-tag">NLP</span>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Project 3 - DataGlob
st.markdown("""
    <div class="project-card">
        <h3 class="project-title">DataGlob - Data Analysis and Presentation Tool</h3>
        <p class="project-description">
            Your all-in-one web app that transforms messy spreadsheets into clean insights and presentation-ready 
            slides. Built for analysts, consultants, and anyone who needs to turn data into insights without the drama.
        </p>
        <div class="project-details">
            <div><strong>Technologies:</strong> Python, Streamlit, Pandas, Matplotlib, Seaborn, python-pptx</div>
            <div><strong>Key Features:</strong></div>
            <ul>
                <li>Upload multiple files (Excel/CSV)</li>
                <li>Auto data cleaning suggestions</li>
                <li>Quick stats and summaries for numbers and text</li>
                <li>Fully interactive chart builder</li>
                <li>Real-time chart previews with easy-to-understand descriptions</li>
                <li>Customize your PowerPoint deck your way</li>
                <li>1-click export to clean, professional presentations</li>
                <li>Windows users get sneak peek of slides before download</li>
            </ul>
            <div class="project-tags">
                <span class="project-tag">Python</span>
                <span class="project-tag">Pandas</span>
                <span class="project-tag">Data Visualization</span>
                <span class="project-tag">PowerPoint</span>
            </div>
        </div>
        <a href="https://lnkd.in/gtQZV67c" target="_blank" class="project-link" style="display: inline-block; margin-top: 15px; padding: 12px 24px; background: #87ceeb; color: white; text-decoration: none; border-radius: 8px; font-weight: 600;">
            Try DataGlob Live
        </a>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Project 4 - Face Recognition System
st.markdown("""
    <div class="project-card">
        <h3 class="project-title">AI Computer Vision - Face Recognition System</h3>
        <p class="project-description">
            Comprehensive face recognition system with multiple detection capabilities. A complete end-to-end 
            solution with next-level computer vision approaches and flexible architecture.
        </p>
        <div class="project-details">
            <div><strong>Technologies:</strong> Python, YOLOv8, MediaPipe, OpenCV, FastAPI, scikit-learn</div>
            <div><strong>Key Features:</strong></div>
            <ul>
                <li>Object Detection using YOLOv8 (Ultralytics) with multiple model options from nano to xlarge</li>
                <li>Gesture Recognition via MediaPipe and scikit-learn for real-time hand tracking</li>
                <li>Multiple interfaces: OpenCV UI, Gradio web interface, FastAPI endpoints</li>
                <li>Performance optimization with GPU acceleration and dynamic resource management</li>
                <li>Comprehensive data visualization and logging with matplotlib and pandas</li>
                <li>Flexible architecture: ultra-fast to high-accuracy modes</li>
                <li>Custom gesture training capabilities</li>
            </ul>
            <div class="project-tags">
                <span class="project-tag">Computer Vision</span>
                <span class="project-tag">YOLOv8</span>
                <span class="project-tag">MediaPipe</span>
                <span class="project-tag">FastAPI</span>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Project 5 - HireMateX
st.markdown("""
    <div class="project-card">
        <h3 class="project-title">HireMateX - AI-Powered HR Onboarding Platform</h3>
        <p class="project-description">
            Built for Google Hackathon, HireMateX is an AI-powered platform designed to automate and streamline 
            employee onboarding for large organizations. Reduces onboarding time by up to 50%.
        </p>
        <div class="project-details">
            <div><strong>Technologies:</strong> Python, Streamlit, RAG AI, JSON Backend, Email and Teams Integrations</div>
            <div><strong>Key Features:</strong></div>
            <ul>
                <li>AI-Powered RAG Assistant for real-time HR and candidate support</li>
                <li>Smart Calendar and Task Manager for interview scheduling and onboarding tracking</li>
                <li>AI-driven Resume and Document Insights</li>
                <li>Automated Duplicate Detection for clean data</li>
                <li>Automated Email Invites and Notifications</li>
                <li>Role-Based Dashboards with modern, responsive UI</li>
                <li>Email and Microsoft Teams integrations</li>
            </ul>
            <div class="project-tags">
                <span class="project-tag">Python</span>
                <span class="project-tag">Streamlit</span>
                <span class="project-tag">RAG AI</span>
                <span class="project-tag">HR Tech</span>
                <span class="project-tag">Google Hackathon</span>
            </div>
        </div>
        <div style="margin-top: 20px; padding: 20px; background: rgba(135, 206, 235, 0.1); border-radius: 10px; border-left: 4px solid #87ceeb;">
            <h4 style="color: #000; margin: 0 0 10px 0;">Impact</h4>
            <ul style="margin: 0; padding-left: 20px;">
                <li>Reduces onboarding time by up to 50%</li>
                <li>Enhances data accuracy and decision-making</li>
                <li>Scalable, secure and enterprise-ready</li>
            </ul>
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)
