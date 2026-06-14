# 🚀 Quick Start Guide - AI Career Mentor for Students

## ⚡ 5-Minute Setup

### Step 1: Get Your API Key (1 min)
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with Google
3. Click **"Create API Key"**
4. Copy the key

### Step 2: Configure Environment (1 min)
1. Open the `.env.example` file
2. Rename to `.env`
3. Replace `your_gemini_api_key_here` with your actual key
4. Save

### Step 3: Install & Run (3 min)
```bash
# Install dependencies
pip install -r requirements.txt

# Start the app
streamlit run app.py
```

That's it! 🎉

---

## 📖 Using the App

### First Time Users
1. **Enter your name** in the sidebar
2. **Upload your resume** (PDF format)
3. **Paste a job description**
4. **Click "Analyze Resume & JD"**
5. **Review your comprehensive report**

### Understanding Your Report

#### Match Score
How well your resume matches the job:
- 🟢 **70%+**: You're a strong candidate!
- 🟡 **50-70%**: Address some gaps
- 🔴 **<50%**: Significant mismatch

#### Skills Section
- **Found**: Your relevant skills
- **Missing**: Skills to develop
- **Roadmap**: 4-week learning plan

#### ATS Tips
Specific ways to improve resume formatting for Applicant Tracking Systems

#### Interview Questions
AI-generated questions to practice for interviews

---

## 💡 Pro Tips

✅ **Use clear PDF resumes**
- Extracted better from formatted, text-based PDFs
- Avoid scanned images

✅ **Include complete job descriptions**
- Copy entire job posting
- Include requirements section

✅ **Check multiple jobs**
- Analyze same resume against different JDs
- See pattern of skill gaps

✅ **Follow the roadmap**
- 4-week learning plan is personalized
- Focus on priority skills

✅ **Practice interview questions**
- Use generated questions for mock interviews
- Have specific examples ready

---

## 🔧 Troubleshooting

### Error: "API key not found"
**Solution:**
- Confirm `.env` file exists (not `.env.example`)
- Verify API key is correct (no extra spaces)
- Restart Streamlit after saving `.env`

### Error: "Cannot parse PDF"
**Solution:**
- Ensure PDF is not scanned image
- Try opening PDF in Adobe Reader
- PDF file might be corrupted

### Error: "Connection timeout"
**Solution:**
- Check internet connection
- Verify API key quota
- Try again after 1 minute

### Database error
**Solution:**
- Delete `career_mentor.db` file
- Restart app (database auto-recreates)

---

## 📊 Example Workflow

### Scenario: Applying for "Data Scientist Intern"

1. **Upload your resume**
   - Your CS student resume with Python, ML basics

2. **Paste job description**
   - Job wants: Python, SQL, Pandas, Machine Learning, Statistics

3. **Get analysis**
   - Match Score: 65% (Good candidate!)
   - Found Skills: Python, Data Analysis
   - Missing: SQL, Advanced ML, Statistics
   - Roadmap: Week 1 SQL, Week 2-3 ML, Week 4 Statistics

4. **Use roadmap**
   - Follow learning plan
   - Practice SQL (resources provided)

5. **Generate interview questions**
   - Get 8-10 practice questions
   - Prepare specific examples

6. **Reapply**
   - After learning, rerun analysis
   - Watch score improve!

---

## 📚 Resources

### Python Setup Help
- Windows: [Python Setup Guide](https://docs.python.org/3/using/windows.html)
- macOS: [Python Setup Guide](https://docs.python.org/3/using/mac.html)
- Linux: `apt-get install python3 python3-pip` (Ubuntu/Debian)

### Gemini API
- [Free API Key](https://aistudio.google.com/app/apikey)
- [Documentation](https://ai.google.dev/)

### Streamlit
- [Official Docs](https://docs.streamlit.io/)

---

## ✨ What's Next?

1. ✅ Set up the app
2. ✅ Upload your first resume
3. ✅ Analyze against a real job
4. ✅ Follow the learning roadmap
5. ✅ Practice interview questions
6. ✅ Apply with confidence!

---

## 🎓 About AI Career Mentor

This tool is designed specifically for students and early-career professionals to:
- Understand resume-JD alignment
- Identify skill gaps
- Get personalized learning plans
- Prepare for interviews
- Maximize chances of getting interviews

**Good luck! 🚀**

---

## 📞 Need Help?

Refer to the main `README.md` for:
- Detailed feature descriptions
- Advanced troubleshooting
- Performance optimization tips
- Privacy information
