# app/main.py
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from google.genai import Client
from google.genai import types
# NEW: Import CORSMiddleware
from fastapi.middleware.cors import CORSMiddleware 

# Import the structured output schema and prompt
from schema import LegalSummary 
from llm_prompt import SYSTEM_PROMPT 

# --- Setup ---
app = FastAPI(title="Legal-AI-st Serverless Summarizer API")

# *** NEW: Configure and add CORS Middleware ***
# Allowing all origins for simple testing. For production, replace "*" with your frontend URL(s).
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

# REPLACE THIS WITH YOUR PROJECT ID!
PROJECT_ID = os.environ.get("GCP_PROJECT_ID", "serverless-legal-ai") 
LOCATION = os.environ.get("GCP_REGION", "us-central1") 
MODEL_NAME = "gemini-2.5-flash"

# FIX: Use implicit authentication with the running service account
client = Client(vertexai=True)

# --- API Endpoint ---

class SummarizeRequest(BaseModel):
    document_text: str = Field(..., description="The full legal text to be summarized.")

@app.post("/summarize", response_model=LegalSummary)
async def summarize_document(request: SummarizeRequest):

    if not request.document_text:
        raise HTTPException(status_code=400, detail="Document text cannot be empty.")

    # 1. Prepare content parts for Gemini
    contents = [
        types.Content(role="user", parts=[types.Part.from_text(text=f"ANALYZE THIS DOCUMENT:\n\n{request.document_text}")]),
    ]

    # 2. Configure structured JSON output
    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=LegalSummary,
        temperature=0.1,
        system_instruction=SYSTEM_PROMPT
    )

    try:
        # 3. Call the Gemini Model
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=contents,
            config=config,
        )

        json_output = response.text

        # 4. Validate and return
        return LegalSummary.model_validate_json(json_output)

    except Exception as e:
        print(f"Gemini API Error: {e}")
        raise HTTPException(
            status_code=500, 
            detail="Error processing document with Generative AI."
        )

@app.get("/")
def health_check():
    return {"status": "ok", "service": "Legal-AI-st API"}
