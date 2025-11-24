"""
Personal Portfolio Website for Dipesh Bhosale
Built with Streamlit - Modern Dark Theme with Neon Blue Accents
"""

import streamlit as st
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Dipesh Bhosale | DevOps SRE",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    """Load custom CSS styles"""
    css_file = Path(__file__).parent / "style.css"
    if css_file.exists():
        with open(css_file) as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    else:
        st.warning("⚠️ style.css file not found. Please ensure it exists in the root directory.")

# Load CSS
load_css()

# Sidebar navigation
with st.sidebar:
    st.markdown("""
        <div class="sidebar-header">
            <h2 style="color: #00d4ff; text-align: center;">📁 Navigation</h2>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick info in sidebar
    st.markdown("""
        <div style="text-align: center; padding: 10px;">
            <p style="color: #aaa; font-size: 14px;">
                <strong>Dipesh Bhosale</strong><br>
                DevOps SRE<br>
                2.5+ Years Experience
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Social links in sidebar
    st.markdown("""
        <div style="text-align: center;">
            <a href="https://www.linkedin.com/in/dipesh-bhosale-15a44a229/" target="_blank" class="social-link">
                🔗 LinkedIn
            </a><br>
            <a href="mailto:dipbhosale4@gmail.com" class="social-link">
                📧 Email
            </a><br>
            <a href="tel:9307340296" class="social-link">
                📱 Phone
            </a>
        </div>
    """, unsafe_allow_html=True)

# Main Home Page
def main():
    # Hero Section
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div class="hero-section">
                <h1 class="hero-title">
                    Hi, I'm <span style="color: #00d4ff;">Dipesh Bhosale</span> 👋
                </h1>
                <div class="typewriter">
                    <h2>DevOps SRE | Azure Expert | Problem Solver</h2>
                </div>
                <p class="hero-description">
                    Experienced DevOps SRE with 2.5+ years at Wipro, specializing in Microsoft Azure DevOps. 
                    Passionate about automation, incident handling, and building reliable systems.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # CTA Buttons
        st.markdown("<br>", unsafe_allow_html=True)
        
        btn_col1, btn_col2, btn_col3 = st.columns(3)
        
        with btn_col1:
            st.markdown("""
                <a href="assets/resume.pdf" download class="cta-button primary">
                    📄 Download Resume
                </a>
            """, unsafe_allow_html=True)
        
        with btn_col2:
            st.markdown("""
                <a href="/Contact" class="cta-button secondary">
                    💬 Contact Me
                </a>
            """, unsafe_allow_html=True)
        
        with btn_col3:
            st.markdown("""
                <a href="https://www.linkedin.com/in/dipesh-bhosale-15a44a229/" target="_blank" class="cta-button tertiary">
                    🔗 LinkedIn Profile
                </a>
            """, unsafe_allow_html=True)
    
    with col2:
        # Animated illustration placeholder
        st.markdown("""
            <div class="animation-container">
                <div class="floating-card">
                    <div style="font-size: 120px; text-align: center;">
                        💻
                    </div>
                    <p style="text-align: center; color: #00d4ff; font-size: 18px; margin-top: 20px;">
                        Building Reliable Systems
                    </p>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Quick Stats Section
    st.markdown('<h2 class="section-title">⚡ Quick Stats</h2>', unsafe_allow_html=True)
    
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    with stat_col1:
        st.markdown("""
            <div class="stat-card">
                <div class="stat-number">2.5+</div>
                <div class="stat-label">Years Experience</div>
            </div>
        """, unsafe_allow_html=True)
    
    with stat_col2:
        st.markdown("""
            <div class="stat-card">
                <div class="stat-number">8+</div>
                <div class="stat-label">Core Skills</div>
            </div>
        """, unsafe_allow_html=True)
    
    with stat_col3:
        st.markdown("""
            <div class="stat-card">
                <div class="stat-number">7+</div>
                <div class="stat-label">Certifications</div>
            </div>
        """, unsafe_allow_html=True)
    
    with stat_col4:
        st.markdown("""
            <div class="stat-card">
                <div class="stat-number">24/7</div>
                <div class="stat-label">On-Call Ready</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # What I Do Section
    st.markdown('<h2 class="section-title">🎯 What I Do</h2>', unsafe_allow_html=True)
    
    service_col1, service_col2, service_col3 = st.columns(3)
    
    with service_col1:
        st.markdown("""
            <div class="service-card">
                <div class="service-icon">☁️</div>
                <h3>Azure DevOps</h3>
                <p>Expert in Azure Repos, Boards, Pipelines & Artifacts. Build and manage CI/CD workflows.</p>
            </div>
        """, unsafe_allow_html=True)
    
    with service_col2:
        st.markdown("""
            <div class="service-card">
                <div class="service-icon">🔧</div>
                <h3>Incident Management</h3>
                <p>Handle high-severity incidents, perform root cause analysis, and ensure SLA compliance.</p>
            </div>
        """, unsafe_allow_html=True)
    
    with service_col3:
        st.markdown("""
            <div class="service-card">
                <div class="service-icon">🤖</div>
                <h3>Automation & Scripting</h3>
                <p>Automate workflows using PowerShell, Python, and AI tools for efficient operations.</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Languages Section
    st.markdown('<h2 class="section-title">🌍 Languages</h2>', unsafe_allow_html=True)
    
    lang_col1, lang_col2, lang_col3 = st.columns(3)
    
    with lang_col1:
        st.markdown("""
            <div class="language-badge">
                🇬🇧 English
            </div>
        """, unsafe_allow_html=True)
    
    with lang_col2:
        st.markdown("""
            <div class="language-badge">
                🇮🇳 Hindi
            </div>
        """, unsafe_allow_html=True)
    
    with lang_col3:
        st.markdown("""
            <div class="language-badge">
                🇮🇳 Marathi
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style="text-align: center; color: #666; padding: 20px;">
            <p>Built with ❤️ using Streamlit | © 2025 Dipesh Bhosale</p>
            <p style="font-size: 12px;">📧 dipbhosale4@gmail.com | 📱 9307340296</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
