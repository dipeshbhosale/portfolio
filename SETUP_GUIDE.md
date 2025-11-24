# 🚀 SETUP GUIDE - Dipesh Bhosale Portfolio

## Quick Setup (3 Simple Steps)

### Step 1: Install Dependencies
Open PowerShell in the portfolio folder and run:
```powershell
pip install -r requirements.txt
```

### Step 2: Run the Website
Option A - Using the run script:
```powershell
.\run.ps1
```

Option B - Direct command:
```powershell
streamlit run app.py
```

### Step 3: Open in Browser
The website will automatically open at: http://localhost:8501

---

## 📝 Customization Checklist

### Essential Updates
- [ ] Replace `assets/resume.pdf` with your actual resume
- [ ] Add your profile picture as `assets/profile.jpg`
- [ ] Update LinkedIn URL (if different)
- [ ] Update GitHub URL when available

### Optional Updates
- [ ] Add project LinkedIn post links in `pages/3_Projects.py`
- [ ] Add more projects to showcase
- [ ] Update certification details if you have more
- [ ] Customize color scheme in `style.css`
- [ ] Add Lottie animations from lottiefiles.com

---

## 🎨 Color Customization

To change the color scheme, edit the `:root` section in `style.css`:

```css
:root {
    --primary-color: #00d4ff;     /* Main accent color */
    --secondary-color: #0099cc;   /* Secondary accent */
    --dark-bg: #0a0e27;          /* Background color */
    --card-bg: #151932;          /* Card background */
}
```

Popular alternatives:
- **Purple:** `--primary-color: #a855f7;`
- **Green:** `--primary-color: #10b981;`
- **Orange:** `--primary-color: #f59e0b;`
- **Pink:** `--primary-color: #ec4899;`

---

## 📁 File Structure Overview

```
portfolio/
├── app.py                    ← Main home page
├── style.css                 ← All styling
├── requirements.txt          ← Dependencies
├── run.ps1                   ← Quick start script
├── README.md                 ← Full documentation
├── SETUP_GUIDE.md           ← This file
│
├── .streamlit/
│   └── config.toml          ← Streamlit configuration
│
├── pages/                   ← All website pages
│   ├── 1_About_Me.py
│   ├── 2_Skills.py
│   ├── 3_Projects.py
│   ├── 4_Experience.py
│   ├── 5_Certifications.py
│   └── 6_Contact.py
│
└── assets/                  ← Images & files
    ├── resume.pdf           ← Your resume
    ├── profile.jpg          ← Your photo
    ├── animations/          ← Lottie files
    └── icons/               ← Custom icons
```

---

## 🔧 Common Issues & Solutions

### Issue: CSS not loading
**Solution:** 
- Make sure `style.css` is in the same folder as `app.py`
- Restart the Streamlit server
- Clear browser cache (Ctrl + Shift + Delete)

### Issue: Port already in use
**Solution:** 
```powershell
streamlit run app.py --server.port 8502
```

### Issue: Contact form not working
**Solution:** 
- The `contacts/` folder will be auto-created
- Make sure you have write permissions in the portfolio folder

### Issue: Resume download not working
**Solution:** 
- Add your actual `resume.pdf` file to the `assets/` folder
- Make sure it's named exactly `resume.pdf`

---

## 🌐 Deployment to Internet

### Option 1: Streamlit Cloud (Free & Easy)

1. Create a GitHub account (if you don't have one)
2. Create a new repository
3. Upload your portfolio files to GitHub
4. Go to [share.streamlit.io](https://share.streamlit.io)
5. Connect your GitHub repository
6. Click "Deploy"

Your portfolio will be live at: `https://yourname-portfolio.streamlit.app`

### Option 2: Heroku

1. Install Heroku CLI
2. Create `Procfile`:
   ```
   web: streamlit run app.py --server.port=$PORT
   ```
3. Deploy:
   ```powershell
   heroku create your-portfolio-name
   git push heroku main
   ```

### Option 3: Azure/AWS

Deploy using Docker container or App Service

---

## 📧 Contact Form Data

Contact form submissions are saved in the `contacts/` folder as text files:
- Filename format: `contact_YYYYMMDD_HHMMSS.txt`
- Contains: Name, Email, Message, Timestamp
- Check this folder regularly for new messages

---

## 🎓 Learning Resources

Want to customize further? Learn more:

**Streamlit:**
- [Official Docs](https://docs.streamlit.io/)
- [Cheat Sheet](https://docs.streamlit.io/library/cheatsheet)

**CSS:**
- [MDN CSS Guide](https://developer.mozilla.org/en-US/docs/Web/CSS)
- [CSS Tricks](https://css-tricks.com/)

**Lottie Animations:**
- [LottieFiles](https://lottiefiles.com/)

---

## ✨ Features Included

✅ Fully responsive design
✅ Dark theme with neon accents
✅ Multi-page navigation
✅ Contact form with validation
✅ Resume download functionality
✅ Social media links
✅ Smooth animations
✅ Professional layout
✅ Easy to customize
✅ Production-ready code

---

## 🚀 Next Steps

1. ✅ Run the website locally
2. ⬜ Add your resume and photo
3. ⬜ Update personal information
4. ⬜ Test all pages
5. ⬜ Customize colors (optional)
6. ⬜ Deploy to internet
7. ⬜ Share with the world!

---

## 💡 Tips for Success

- **Keep it updated:** Regularly add new projects and certifications
- **Test thoroughly:** Check all links and forms before deploying
- **Mobile-friendly:** Test on different devices
- **Professional content:** Proofread all text
- **High-quality assets:** Use good photos and resume
- **Monitor contacts:** Check the contacts folder for messages

---

## 📞 Need Help?

If you encounter any issues:
1. Check this guide first
2. Read the README.md file
3. Search Streamlit documentation
4. Check browser console for errors

---

**Happy Coding! 🎉**

Your portfolio is ready to impress!
