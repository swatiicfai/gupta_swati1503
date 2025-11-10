DevRisk Guard: Serverless Legal Analysis🚀 
Gemini-powered risk intelligence: Instantly turn complex T&Cs into actionable developer data.
Project Overview
DevRisk Guard is a highly efficient, serverless application designed to instantly analyze lengthy legal documents (like Terms & Conditions or EULAs) and extract critical developer risk information. It leverages the advanced capabilities of the Gemini API's Structured Output feature to convert dense legal jargon into predictable, easy-to-read JSON, which is then rendered as a developer-friendly risk report.
The application is deployed entirely on Google Cloud Platform (GCP) using a low-cost, scalable serverless architecture.
Features
Instant Risk Scoring: Provides an Overall Developer Risk rating (e.g., High) for immediate assessment.
Structured Output: Uses the Gemini API with Pydantic schemas to ensure the output is always valid JSON, making integration easy.
Actionable Warnings: Flags specific, high-risk clauses such as one-sided indemnification or severe liability limitations.
Serverless Architecture: Runs entirely on Cloud Run, providing automatic scaling and pay-per-use efficiency.
🛠️ Technology Stack
Component Technology RoleFrontend HTML, CSS, JavaScript Static webpage for UI and API interaction. Backend/APIPython, FastAPIREST API deployed to Cloud Run, handling requests and business logic.AI EngineVertex AI Gemini API (gemini-2.5-flash)Core intelligence for analyzing text and generating structured output.DeploymentGoogle Cloud RunFully managed serverless container platform.Data StructuringPydanticDefines the reliable JSON schema for the Gemini response.☁️ Getting Started & DeploymentThis project requires a Google Cloud Project with Billing enabled.1. PrerequisitesA GCP Project (e.g., serverless-legal-ai).The gcloud CLI installed and configured.Docker installed.2. Enable APIs and Set PermissionsEnsure the following API is enabled and your Cloud Run service account has the necessary role:Enable the Vertex AI API in your GCP project.Grant the Vertex AI User IAM role to your Cloud Run service account (e.g., [PROJECT_NUMBER]-compute@developer.gserviceaccount.com). This is crucial for authentication.3. Project Structure.
├── main.py             # FastAPI application with Gemini logic and CORS Middleware
├── schema.py           # Pydantic models for structured output
├── llm_prompt.py       # System instruction/prompt for Gemini
├── Dockerfile          # Defines the environment for Cloud Run
└── index.html          # Frontend web page (Static HTML/JS)
4. Deploy to Cloud RunAssuming your Dockerfile and Python code (main.py) are configured for FastAPI:Bash# 1. Build the Docker image
gcloud auth configure-docker
docker build -t gcr.io/serverless-legal-ai/legal-analyzer .

# 2. Push the image to Container Registry
docker push gcr.io/serverless-legal-ai/legal-analyzer

# 3. Deploy the service to Cloud Run
# Ensure to replace [REGION] (e.g., us-central1)
gcloud run deploy legal-analyzer \
    --image gcr.io/serverless-legal-ai/legal-analyzer \
    --region [REGION] \
    --platform managed \
    --set-env-vars=GCP_PROJECT_ID=serverless-legal-ai \
    --allow-unauthenticated \
    --timeout 300
Note: The --allow-unauthenticated flag is necessary for the static index.html to access the API without client authentication.🐛 Troubleshooting (Lessons Learned)IssueCauseSolutionAnalysis Failed: Failed to FetchCORS Policy on the browser blocked cross-origin requests.Added FastAPI's CORSMiddleware to main.py allowing requests from all origins (allow_origins=["*"]).Authentication/Permission ErrorsCloud Run service account lacked permission to call Vertex AI.Granted the Vertex AI User IAM role to the service account.Structured Output FailureIncorrect API usage for the system instruction.Moved the system prompt from the contents array to the dedicated config object using the system_instruction parameter.⏭️ What's NextStatic Hosting: Move the index.html frontend to a dedicated static hosting service like Cloud Storage or GitHub Pages for a fully public, professional demo link.File Upload: Implement support for analyzing documents directly from file uploads (PDF/DOCX) instead of just copy-pasted text, using a combination of Cloud Storage and file parsing libraries.Advanced Analysis: Extend the Pydantic schema to include clauses specific to data privacy (GDPR/CCPA) and intellectual property rights.
<img width="1048" height="918" alt="Screenshot 2025-11-10 225907" src="https://github.com/user-attachments/assets/8c1bc20e-5c8a-4e39-a060-73ae73673efa" />
![Screenshot_10-11-2025_231523_](https://github.com/user-attachments/assets/a57f1437-1e9d-4a2b-9f01-2dfac81e3331)



