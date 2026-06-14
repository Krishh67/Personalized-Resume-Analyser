# 🎓 AI Career Mentor for Students

A comprehensive Streamlit web application that analyzes resumes against job descriptions using AI, providing detailed insights to help students land their dream internships and jobs.

## Features

✨ **Core Functionality**
- 📄 **PDF Resume Upload**: Extract text from resume PDFs
- 📋 **Job Description Analysis**: Paste and analyze job postings
- 🤖 **AI-Powered Analysis**: Uses Google Gemini API for intelligent analysis
- 📊 **Match Score**: Quantified resume-JD alignment (0-100%)
- 🔍 **Skill Analysis**: Identifies matching and missing skills

📈 **Comprehensive Reports**
- ✅ Skills Found: Matched skills from your resume
- ❌ Missing Skills: Required skills not in your resume
- 💪 Strengths: Your top resume strengths
- 🎯 Improvement Suggestions: Specific recommendations
- 🚀 ATS Optimization Tips: Pass ATS screening
- 📚 4-Week Learning Roadmap: Skill development plan
- 🔑 Top Keywords: Essential terms for ATS

📊 **Visualizations**
- 📈 Gauge Charts: Match score and ATS score visualization
- 📊 Interactive Plotly Charts: Detailed metrics

🎤 **Interview Preparation**
- Mock Interview Questions: AI-generated questions based on resume and JD
- Targeted Practice: Questions specific to your application

💾 **User Management**
- 👤 User Profiles: Save your analyses by username
- 📚 Analysis History: View all previous analyses
- 🔄 Quick Comparison: Easily compare different applications

## Project Structure

```
NayePankh/
├── app.py                 # Main Streamlit application
├── ai_analyzer.py         # Google Gemini API integration
├── resume_parser.py       # PDF parsing and text extraction
├── database.py            # SQLite database management
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .env                  # Your API key (not in git)
└── career_mentor.db      # SQLite database (auto-created)
```

## Prerequisites

- Python 3.8 or higher
- Google Gemini API Key (free tier available at [Google AI Studio](https://aistudio.google.com/app/apikey))
- pip (Python package manager)

## Installation & Setup

### 1. Clone or Download the Project

```bash
cd NayePankh
```

### 2. Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

**Step 1:** Get your Gemini API Key
- Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
- Sign in with your Google account
- Click "Create API Key"
- Copy the API key

**Step 2:** Create `.env` file
```bash
# Copy the example file
cp .env.example .env

# On Windows: copy .env.example .env
```

**Step 3:** Edit `.env`
```
GEMINI_API_KEY=your_api_key_here
```

## Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Usage Guide

### Step 1: Enter Your Name
- Enter your name in the sidebar to create/access your profile
- This allows the app to save your analysis history

### Step 2: Upload Resume
- Click "Upload resume" and select your PDF file
- The app extracts text automatically

### Step 3: Paste Job Description
- Copy and paste the complete job description
- Include job title, responsibilities, and requirements

### Step 4: Analyze
- Click "Analyze Resume & JD"
- Wait for the AI analysis to complete
- Review the comprehensive report

### Step 5: Generate Interview Questions (Optional)
- Click "Generate Interview Questions"
- Get AI-generated mock questions for practice

### View Previous Analyses
- Select your name to access your profile
- Previous analyses appear in the sidebar
- Click any analysis to review again

## Output Explained

### Match Score (0-100%)
- **80-100%**: Excellent match, apply immediately
- **60-79%**: Good match, address gaps
- **40-59%**: Possible match, significant skill gaps
- **0-39%**: Poor match, needs major improvements

### ATS Score
Indicates how well your resume will perform with Applicant Tracking Systems:
- **80-100%**: Excellent ATS optimization
- **60-79%**: Good ATS score
- **Below 60%**: Needs ATS optimization

### Learning Roadmap
Personalized 4-week plan to acquire missing skills:
- Week 1-4: Specific skills and recommended resources
- Actionable next steps

## Troubleshooting

### "GEMINI_API_KEY not found"
- Verify `.env` file exists in the project directory
- Check API key is correctly copied (no extra spaces)
- Restart the Streamlit app after creating `.env`

### PDF Upload Error
- Ensure PDF is text-based (not image-based scan)
- Try a different PDF reader tool if corrupted
- Maximum file size: 50MB

### Analysis Not Working
- Check internet connection
- Verify Gemini API key is active and has quota
- Check for API rate limiting

### Database Issues
- Delete `career_mentor.db` to reset database
- Database will be recreated on next run

## Performance Tips

- Use clear, well-formatted resumes for better extraction
- Include relevant sections: Skills, Experience, Education
- For job descriptions, include all required qualifications
- Analysis typically takes 30-60 seconds

## API Costs

- Google Gemini API free tier includes generous limits
- Each analysis uses approximately 2-3 API calls
- Estimated cost: $0-0.01 per analysis (may vary)
- Free tier: 15 requests per minute, 1500 per day

## Privacy & Data

- Resumes are analyzed but not stored as files
- Only structured analysis results saved in SQLite database
- Database stored locally on your machine
- No data sent to external servers except Gemini API

## File Descriptions

### app.py
Main Streamlit application with:
- UI components and layout
- Session state management
- Analysis result visualization
- User profile management

### ai_analyzer.py
AI integration module:
- Gemini API configuration
- Resume-JD analysis
- Interview question generation
- ATS score calculation

### resume_parser.py
PDF processing module:
- Text extraction from PDFs
- Text cleaning and normalization
- Email/phone extraction
- Resume summarization

### database.py
SQLite database module:
- User profile management
- Analysis history storage
- Data retrieval and management
- Database initialization

## Advanced Usage

### Batch Analysis
Analyze multiple resumes against the same JD:
1. Keep the JD text in the text area
2. Upload different resumes one by one
3. Compare match scores across candidates

### Custom Roadmap
The 4-week roadmap adapts based on:
- Missing skills identified
- Job requirements
- Your experience level
- Industry trends

## Future Enhancements

- Email report delivery
- Resume PDF generation
- LinkedIn integration
- More visualization options
- Multi-language support
- Advanced ATS simulation

## Contributing

Suggestions and improvements welcome! Consider:
- Better PDF extraction methods
- Additional analysis metrics
- Enhanced UI components
- Performance optimizations

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Review `.env` configuration
4. Check Gemini API quota and limits

## License

This project is provided as-is for educational purposes.

## Acknowledgments

- **Google Gemini API** for AI analysis
- **Streamlit** for the web framework
- **Plotly** for visualizations
- **PyPDF2** for PDF processing

---

**🎓 Happy coding and best of luck with your applications!**

*Version 1.0 | Last Updated: 2024*
