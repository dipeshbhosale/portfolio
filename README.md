# 🌟 Dipesh Bhosale - Personal Portfolio Website

A modern, fully-functional personal portfolio website built with **Streamlit**, featuring a dark theme with neon blue accents, responsive design, and smooth animations.

---

## 📁 Project Structure

```
portfolio/
├── app.py                      # Main home page
├── style.css                   # Custom CSS styling
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── pages/                      # Streamlit multi-page app
│   ├── 1_About_Me.py          # About Me page
│   ├── 2_Skills.py            # Skills & expertise
│   ├── 3_Projects.py          # Project showcase
│   ├── 4_Experience.py        # Professional experience
│   ├── 5_Certifications.py    # Certifications
│   └── 6_Contact.py           # Contact form
├── assets/                     # Static assets
│   ├── resume.pdf             # Resume (placeholder)
│   ├── profile_placeholder.txt # Profile image placeholder
│   ├── animations/            # Lottie animations
│   └── icons/                 # Icons and images
└── contacts/                   # Saved contact form submissions (auto-created)
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Navigate to the project directory:**
   ```powershell
   cd "c:\Users\v-dibhosale\OneDrive - Microsoft\Desktop\portfolio"
   ```

2. **Install required packages:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```powershell
   streamlit run app.py
   ```

4. **Open in browser:**
   The app will automatically open at `http://localhost:8501`

---

## 📋 Requirements

All dependencies are listed in `requirements.txt`:
- streamlit (latest version)
- Python 3.8+

---

## 🎨 Features

### ✨ Design
- **Dark theme** with neon blue accents (#00d4ff)
- **Glassmorphic cards** with blur effects
- **Responsive layout** for desktop and mobile
- **Smooth animations** and hover effects
- **Modern typography** using Google Fonts (Poppins)

### 📄 Pages

1. **Home (app.py)**
   - Hero section with name and role
   - Typewriter animation
   - Quick stats display
   - Service cards
   - Social links

2. **About Me**
   - Professional summary
   - Education details
   - Core strengths
   - Personal interests
   - Download resume option

3. **Skills**
   - Technical skills with icons
   - Tools & platforms
   - Skill categories with badges
   - Proficiency levels

4. **Projects**
   - HireMateX - HR Onboarding Dashboard
   - Face & Object Detection Chatbot
   - Detailed project descriptions
   - Technology tags

5. **Experience**
   - Wipro Limited - DevOps SRE role
   - Vertical timeline design
   - Key responsibilities
   - Achievements
   - Technologies used

6. **Certifications**
   - Microsoft AZ-900
   - GitHub Copilot
   - Udemy courses (AKS, Ansible, DevOps, AZ-104, PowerShell, Python, Terraform)
   - Certification cards with icons

7. **Contact**
   - Functional contact form
   - Form validation
   - Email, phone, LinkedIn links
   - Contact data saved to file
   - FAQ section

---

## 🛠️ Customization

### Replace Placeholder Files

1. **Resume:**
   - Add your resume PDF as `assets/resume.pdf`
   - The download button will automatically work

2. **Profile Picture:**
   - Add your photo as `assets/profile.jpg` (or .png)
   - Update references in the code if needed

3. **Lottie Animations:**
   - Download animations from [LottieFiles](https://lottiefiles.com/)
   - Save JSON files in `assets/animations/`
   - Update code to load animations

### Update Personal Information

Edit the following files to update your information:
- `app.py` - Home page content
- `pages/1_About_Me.py` - About section
- `pages/2_Skills.py` - Skills list
- `pages/3_Projects.py` - Project details
- `pages/4_Experience.py` - Work experience
- `pages/5_Certifications.py` - Certifications
- `pages/6_Contact.py` - Contact information

### Modify Styling

Edit `style.css` to customize:
- Colors (change CSS variables in `:root`)
- Fonts
- Animations
- Card styles
- Responsive breakpoints

---

## 🎨 Color Scheme

```css
Primary Color:   #00d4ff (Neon Blue)
Secondary Color: #0099cc (Blue)
Dark Background: #0a0e27 (Dark Navy)
Card Background: #151932 (Dark Blue)
Text Primary:    #ffffff (White)
Text Secondary:  #b8c1ec (Light Blue)
Text Muted:      #6c7293 (Gray)
```

---

## 📞 Contact Information

- **Email:** dipbhosale4@gmail.com
- **Phone:** +91 9307340296
- **LinkedIn:** [Dipesh Bhosale](https://www.linkedin.com/in/dipesh-bhosale-15a44a229/)

---

## 📝 Contact Form Functionality

The contact form:
- ✅ Validates name, email, and message
- ✅ Saves submissions to `contacts/` folder
- ✅ Shows success/error messages
- ✅ Clears form after submission
- ✅ Works offline (no external services needed)

Contact submissions are saved as text files with timestamps in the `contacts/` directory.

---

## 🌐 Deployment Options

### Streamlit Cloud (Free)
1. Push code to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Deploy!

### Other Options
- **Heroku:** Platform-as-a-Service deployment
- **AWS/Azure:** Cloud hosting
- **Docker:** Containerized deployment

---

## 🧑‍💻 Development

### Run in Development Mode
```powershell
streamlit run app.py
```

### Enable Debug Mode
```powershell
streamlit run app.py --server.enableXsrfProtection false
```

### Clear Cache
```powershell
streamlit cache clear
```

---

## 📚 Technologies Used

- **Framework:** Streamlit
- **Language:** Python 3.8+
- **Styling:** Custom CSS
- **Fonts:** Google Fonts (Poppins)
- **Icons:** Unicode emojis
- **Animations:** CSS animations

---

## ✅ Best Practices

This portfolio follows:
- ✅ **Clean code** - Well-commented and organized
- ✅ **Modular design** - Separate files for each page
- ✅ **Responsive UI** - Mobile-friendly layout
- ✅ **Performance** - Optimized loading
- ✅ **Accessibility** - Readable fonts and colors
- ✅ **Maintainability** - Easy to update and customize

---

## 🔧 Troubleshooting

### Port Already in Use
```powershell
streamlit run app.py --server.port 8502
```

### CSS Not Loading
- Check that `style.css` is in the same directory as `app.py`
- Clear browser cache
- Restart Streamlit server

### Form Not Submitting
- Check that the `contacts/` directory is writable
- Verify form validation logic
- Check browser console for errors

---

## 📄 License

This project is open source and available for personal use. Feel free to customize it for your own portfolio!

---

## 🙏 Acknowledgments

Built with ❤️ using:
- [Streamlit](https://streamlit.io/)
- [Google Fonts](https://fonts.google.com/)
- Modern CSS techniques

---

## 🚀 Future Enhancements

Potential improvements:
- [ ] Add blog section
- [ ] Integrate analytics
- [ ] Add dark/light theme toggle
- [ ] Include testimonials
- [ ] Add project screenshots
- [ ] Integrate actual Lottie animations
- [ ] Connect contact form to email service
- [ ] Add download statistics
- [ ] Include GitHub stats

---

**Made by Dipesh Bhosale | DevOps SRE**

*Last Updated: November 2025*
