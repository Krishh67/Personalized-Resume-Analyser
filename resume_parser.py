"""
Resume parser module for extracting text from PDF files.
"""
import PyPDF2
from io import BytesIO
import re


class ResumeParser:
    """Handles PDF resume parsing and text extraction."""
    
    @staticmethod
    def extract_text_from_pdf(pdf_file) -> str:
        """
        Extract text from a PDF file.
        
        Args:
            pdf_file: File object from Streamlit file uploader
            
        Returns:
            Extracted text from PDF
            
        Raises:
            ValueError: If PDF cannot be parsed
        """
        try:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            text = ""
            
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text += page.extract_text()
            
            if not text.strip():
                raise ValueError("No text could be extracted from the PDF. Please ensure the PDF contains selectable text.")
            
            return text
        
        except Exception as e:
            raise ValueError(f"Error parsing PDF: {str(e)}")
    
    @staticmethod
    def clean_text(text: str) -> str:
        """Clean and normalize extracted text."""
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep important ones
        text = re.sub(r'[\x00-\x08\x0B-\x0C\x0E-\x1F\x7F]', '', text)
        return text.strip()
    
    @staticmethod
    def extract_email(text: str) -> str:
        """Extract email address from resume text."""
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        match = re.search(email_pattern, text)
        return match.group(0) if match else "Not found"
    
    @staticmethod
    def extract_phone(text: str) -> str:
        """Extract phone number from resume text."""
        phone_pattern = r'(?:\+\d{1,3}[-.\s]?)?\(?(\d{3})\)?[-.\s]?(\d{3})[-.\s]?(\d{4})'
        match = re.search(phone_pattern, text)
        return match.group(0) if match else "Not found"
    
    @staticmethod
    def get_resume_summary(text: str, max_chars: int = 500) -> str:
        """Get a brief summary of the resume."""
        lines = text.split('.')
        summary = '. '.join(lines[:min(3, len(lines))]) + '.'
        return summary[:max_chars]
