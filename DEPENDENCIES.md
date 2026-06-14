# 📦 Dependencies Guide

This document explains each dependency used in the AI Career Mentor project.

## Core Dependencies

### Streamlit (1.40.0)
**Purpose**: Web application framework
- Creates interactive web apps with Python
- No frontend code needed (Python only)
- Built-in components (buttons, text areas, charts)
- Session state management
- Deploy easily to Streamlit Cloud

```bash
# Usage in project:
streamlit run app.py
```

### Google Generative AI (0.7.2)
**Purpose**: Gemini API client library
- Access to Google's Gemini AI model
- JSON responses from prompts
- Rate limiting and quota management
- Free tier: 15 requests/minute, 1500/day

```python
# Usage in project:
import google.generativeai as genai
response = model.generate_content(prompt)
```

### PyPDF2 (4.0.1)
**Purpose**: PDF processing library
- Extract text from PDF files
- Multi-page support
- Handle various PDF formats
- Error handling for corrupted files

```python
# Usage in project:
from PyPDF2 import PdfReader
reader = PdfReader(file)
text = reader.pages[0].extract_text()
```

### Plotly (5.23.0)
**Purpose**: Interactive data visualization
- Gauge charts for scores
- Interactive charts
- Responsive design
- Hover information
- Export to HTML/PNG

```python
# Usage in project:
import plotly.graph_objects as go
fig = go.Figure(data=[go.Gauge(...)])
st.plotly_chart(fig)
```

### Pandas (2.2.0)
**Purpose**: Data manipulation and analysis
- Data frames for structured data
- CSV reading/writing
- Data aggregation
- Time series handling

```python
# Usage in project:
import pandas as pd
df = pd.DataFrame(analysis_results)
```

### Python-dotenv (1.0.1)
**Purpose**: Environment variable management
- Load `.env` files
- Secure API key storage
- Prevent credentials in code
- Different configs per environment

```python
# Usage in project:
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')
```

## Optional But Useful

### SQLite3 (Built-in)
**Purpose**: Local database
- Zero-setup database
- File-based storage
- No server needed
- Perfect for small to medium apps

```python
# Usage in project:
import sqlite3
conn = sqlite3.connect('career_mentor.db')
```

---

## Installation Details

### Automatic Installation
```bash
pip install -r requirements.txt
```

### Manual Installation
```bash
pip install streamlit==1.40.0
pip install PyPDF2==4.0.1
pip install python-dotenv==1.0.1
pip install google-generativeai==0.7.2
pip install plotly==5.23.0
pip install pandas==2.2.0
```

### Specific Python Version
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

## Dependency Management

### Check Installed Packages
```bash
pip list
```

### Update All Packages
```bash
pip install --upgrade -r requirements.txt
```

### Create Your Own requirements.txt
```bash
pip freeze > requirements.txt
```

### Use Different Versions
Edit `requirements.txt`:
```
streamlit==1.35.0  # Older version
PyPDF2>=4.0.0      # Any version 4.0 or newer
google-generativeai  # Latest version
```

---

## API Usage & Costs

### Gemini API (Free Tier)
- **Limit**: 15 requests/minute, 1500/day
- **Cost**: Free with limits, ~$0.10 per million tokens for paid
- **Tokens**: ~2000 per analysis
- **Estimated Monthly**: $0-5 for light use

### How to Get Free Key
1. Go to https://aistudio.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API Key"
4. Copy key to `.env` file

---

## Troubleshooting Installation

### "pip: command not found"
**Windows**: Use `python -m pip install ...`
**macOS/Linux**: Use `pip3 install ...`

### "Module not found" errors
```bash
# Verify installation
python -c "import streamlit; print(streamlit.__version__)"

# Reinstall if needed
pip install --force-reinstall streamlit==1.40.0
```

### Virtual Environment Issues
```bash
# Create fresh virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### Proxy Issues
```bash
pip install -r requirements.txt --proxy [user:passwd@]proxy.server:port
```

---

## Version Compatibility

### Tested On
- Python 3.8, 3.9, 3.10, 3.11
- Windows 10/11, macOS, Linux

### Minimum Requirements
- Python 3.8+
- pip 20.0+
- 200MB disk space

---

## Security Notes

✅ **Safe Packages**
- All packages are from official PyPI
- No malicious code
- Regularly maintained

⚠️ **API Key Security**
- Never commit `.env` to git
- Use `.env.example` as template
- Regenerate key if accidentally exposed
- Use environment variables in production

---

## Performance Impact

| Package | Impact | Size |
|---------|--------|------|
| streamlit | UI Framework | ~150MB |
| google-generativeai | API Client | ~2MB |
| PyPDF2 | PDF Processing | ~1MB |
| plotly | Charts | ~3MB |
| pandas | Data Handling | ~10MB |
| python-dotenv | Env Vars | <1MB |
| **Total** | **Minimal** | **~166MB** |

---

## Updating Packages

### Check for Updates
```bash
pip list --outdated
```

### Update Specific Package
```bash
pip install --upgrade streamlit
```

### Update All Packages
```bash
pip install --upgrade -r requirements.txt
```

---

## Uninstalling

### Remove Single Package
```bash
pip uninstall streamlit
```

### Remove All
```bash
pip uninstall -r requirements.txt -y
```

---

## Alternative Packages (If Needed)

| Use Case | Alternative | When to Use |
|----------|-----------|-----------|
| Streamlit | Flask, Django | Need more control |
| PyPDF2 | pdfplumber | Better text extraction |
| Plotly | Matplotlib | Simpler charts |
| Gemini API | OpenAI API | Different AI model |
| SQLite | PostgreSQL | Large-scale app |

---

## Production Deployment

### Create Production requirements.txt
```bash
# Pin exact versions
pip freeze > requirements-prod.txt

# Review and clean up
# Remove development packages
```

### Docker Installation
```dockerfile
FROM python:3.9-slim
RUN pip install -r requirements.txt
```

### Cloud Platform Requirements
- **Streamlit Cloud**: Automatic
- **Heroku**: Procfile + requirements.txt
- **AWS Lambda**: requirements.txt in zip
- **Google Cloud**: requirements.txt in app.yaml

---

## Common Issues & Solutions

### "Failed building wheel for PyPDF2"
**Cause**: Missing C compiler
**Solution**: 
```bash
# Windows: Install Visual C++ Build Tools
# macOS: xcode-select --install
# Linux: apt-get install build-essential
```

### "google.auth.exceptions.DefaultCredentialsError"
**Cause**: API key not properly set
**Solution**:
```bash
# Check .env exists and is readable
# Verify API_KEY is set
echo $GEMINI_API_KEY  # Should print your key
```

### "No module named 'plotly'"
**Solution**:
```bash
pip install plotly==5.23.0
```

---

## Best Practices

✅ **Always use virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

✅ **Keep requirements.txt updated**
- Update when adding new packages
- Commit to version control
- Document breaking changes

✅ **Use pinned versions**
- Ensures consistency
- Prevents breaking updates
- Better for production

✅ **Regular security updates**
```bash
pip install --upgrade pip
pip list --outdated
```

---

## Support & Resources

- [PyPI Official Registry](https://pypi.org)
- [Pip Documentation](https://pip.pypa.io)
- [Virtual Environments Guide](https://docs.python.org/3/tutorial/venv.html)
- [Streamlit Community](https://discuss.streamlit.io)
- [Google Gemini Docs](https://ai.google.dev)

---

**Happy coding! 🚀**
