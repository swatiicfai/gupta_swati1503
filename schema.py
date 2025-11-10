# app/schema.py
from pydantic import BaseModel, Field
from typing import List

class Clause(BaseModel):
    category: str = Field(..., description="e.g., 'IP Rights', 'Data Usage', 'Liability', 'Usage Restrictions'")
    summary: str = Field(..., description="A concise, developer-friendly summary of the clause.")
    flag: bool = Field(..., description="Set to True if this clause is unusually restrictive or high-risk.")

class LegalSummary(BaseModel):
    project_id: str = "Legal-AI-st"
    document_type: str = Field(..., description="The type of document analyzed (e.g., 'T&C', 'Privacy Policy', 'EULA').")
    risk_level: str = Field(..., description="Overall risk rating. Must be 'Low', 'Medium', or 'High'.")
    developer_abstract: str = Field(..., description="A short, 3-4 sentence plain-language summary for the developer.")
    key_clauses: List[Clause]
    high_risk_flags: List[str] = Field(..., description="A list of specific, high-risk issues found (e.g., 'Broad IP grant to service provider').")
