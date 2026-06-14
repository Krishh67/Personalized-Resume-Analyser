"""
AI Analyzer module using Google Gemini API for resume-JD matching.
"""
import google.generativeai as genai
import json
import os
from dotenv import load_dotenv


load_dotenv()


class AIAnalyzer:
    """Handles AI-powered analysis using Google Gemini."""
    
    def __init__(self):
        """Initialize Gemini API."""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash-lite')
    
    def analyze_resume_vs_jd(self, resume_text: str, jd_text: str) -> dict:
        """
        Analyze resume against job description using Gemini.
        
        Args:
            resume_text: Extracted resume content
            jd_text: Job description content
            
        Returns:
            Dictionary with analysis results
        """
        try:
            prompt = self._create_analysis_prompt(resume_text, jd_text)
            response = self.model.generate_content(prompt)
            analysis_result = self._parse_response(response.text)
            return analysis_result
        
        except Exception as e:
            raise ValueError(f"Error during AI analysis: {str(e)}")
    
    def _create_analysis_prompt(self, resume_text: str, jd_text: str) -> str:
        """Create a detailed prompt for Gemini analysis."""
        prompt = f"""
You are an expert career mentor and recruiter. Analyze the following resume against the job description and provide a comprehensive analysis.

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}

Return a valid JSON object with EXACTLY these fields. Return ONLY JSON, no other text:
{{
    "match_score": NUMBER between 0 and 100,
    "match_summary": "Brief 1-2 sentence summary",
    "skills_found": ["skill1", "skill2"],
    "missing_skills": ["skill3", "skill4"],
    "strengths": ["strength1", "strength2"],
    "improvements": ["improvement1", "improvement2"],
    "ats_tips": ["tip1", "tip2"],
    "learning_roadmap": {{
        "week_1": "Week 1 content",
        "week_2": "Week 2 content",
        "week_3": "Week 3 content",
        "week_4": "Week 4 content"
    }},
    "top_3_keywords": ["keyword1", "keyword2", "keyword3"]
}}

Return valid JSON only. No markdown, no extra text.
"""
        return prompt
    
    def _parse_response(self, response_text: str) -> dict:
        """Parse Gemini response and extract JSON."""
        try:
            # Try to extract JSON from the response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            
            if json_start == -1 or json_end == 0:
                raise ValueError("No JSON found in response")
            
            json_str = response_text[json_start:json_end]
            
            # Clean up the JSON string: remove control characters and normalize
            json_str = json_str.replace('\n', ' ').replace('\r', ' ')
            
            analysis = json.loads(json_str)
            
            return analysis
        
        except json.JSONDecodeError as e:
            # Provide more detailed error information
            raise ValueError(f"Failed to parse AI response as JSON: {str(e)}. Response: {response_text[:500]}...")
    
    def generate_interview_questions(self, resume_text: str, jd_text: str) -> list:
        """
        Generate mock interview questions based on resume and JD.
        
        Args:
            resume_text: Extracted resume content
            jd_text: Job description content
            
        Returns:
            List of interview questions
        """
        try:
            prompt = f"""
Based on this resume and job description, generate 8-10 specific and thoughtful interview questions that would help assess the candidate's fit for this role.

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}

Return ONLY a JSON array of strings, like this:
["Question 1?", "Question 2?", ...]

Focus on questions that:
1. Probe deeper into skills mentioned in the resume
2. Address missing skills
3. Are specific to the job requirements
4. Allow the candidate to demonstrate problem-solving ability
"""
            response = self.model.generate_content(prompt)
            
            # Extract JSON from response
            json_start = response.text.find('[')
            json_end = response.text.rfind(']') + 1
            
            if json_start == -1 or json_end == 0:
                raise ValueError("No JSON array found in response")
                
            json_str = response.text[json_start:json_end]
            json_str = json_str.replace('\n', ' ').replace('\r', ' ')
            questions = json.loads(json_str)
            
            return questions
        
        except Exception as e:
            raise ValueError(f"Error generating interview questions: {str(e)}")
    
    def get_ats_score(self, resume_text: str, jd_text: str) -> dict:
        """
        Calculate detailed ATS score based on resume and JD.
        
        Args:
            resume_text: Extracted resume content
            jd_text: Job description content
            
        Returns:
            Dictionary with ATS score details
        """
        try:
            prompt = f"""
Analyze this resume for ATS (Applicant Tracking System) optimization against the job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}

Return ONLY a JSON object in this format:
{{
    "ats_score": <integer 0-100>,
    "formatting_score": <integer 0-100>,
    "keyword_match_score": <integer 0-100>,
    "critical_missing_keywords": [<list of 3-5 critical keywords>],
    "optimization_tips": [<list of specific improvements>]
}}
"""
            response = self.model.generate_content(prompt)
            
            json_start = response.text.find('{')
            json_end = response.text.rfind('}') + 1
            json_str = response.text[json_start:json_end]
            ats_data = json.loads(json_str)
            
            return ats_data
        
        except Exception as e:
            raise ValueError(f"Error calculating ATS score: {str(e)}")
