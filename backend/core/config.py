import os 
from pathlib import Path 

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Api-data
APP_TITLE='ATS RESUME ANALYZER API'
APP_VERSION='1.0.0'
APP_DESCRIPTION='Analyse resumes against job description using nlp+ml'

ALLOWED_ORIGIN = [
    "hhtps://localhost:5173",
    "https://localhost:3000",
    "https://127.0.0.1:5173"
]

# File Size
MAX_FILE_SIZE_MB=5
MAX_FILE_SIZE_BYTES=MAX_FILE_SIZE_MB*1024*1024

# Supported MIME types and their short names
SUPPORTED_MIME_TYPES= {
    'application/pdf':'pdf',
    'application/msword':'doc',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document':'docx'
}

SUPPORTED_EXTENSIONS={'.pdf','.doc','.docx'}

SPACY_MODEL_PRIMARY="en_core_web_md" #better accuracy
SPACY_MODEL_SECONDARY="en_core_web_sm"
SENTENCE_TRANSFORMER_MODEL=os.getenv("SENTENCE_TRANSFORMER_MODEL","all-MiniLM-L6-v2")

# Score component weights -> this is business logic treated as config
SCORE_WEIGHTS= {
    "formatting":20,"keyword":25,"content":25,
    "skill_validation":15,"ats_compatability":15
    }

JD_KEYWORD_WEIGHT=0.6
JD_SEMANTIC_WEIGHT=0.4

SUPABASE_URL=os.getenv('SUPABASE_URL','')
SUPABASE_KEY=os.getenv('SUPABASE_KEY','')
SUPABASE_ANON_KEY=os.getenv('SUPABASE_ANON_KEY','')
SUPABASE_JWT_SECRET=os.getenv('SUPABASE_JWT_SECRET','')
GROQ_API_KEY=os.getenv('GROQ_API_KEY','')