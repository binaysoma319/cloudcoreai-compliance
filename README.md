AI Compliance Analyzer - Personal Project
WHAT IT DOES:
Automatically analyzes company security 
policy documents against SOC2 and HIPAA 
control frameworks — identifying compliance 
gaps, citing evidence, and recommending 
specific remediation steps.

THE PROBLEM I SOLVED:
Enterprise Fintech and Healthcare IT teams 
spend weeks manually reviewing hundreds of 
policy documents before every audit cycle.
This is expensive, error-prone, and pulls 
engineers away from product work.

Architecture:
→ RAG (Retrieval Augmented Generation) 
 pipeline using LangChain
→ Documents chunked and embedded into 
 Azure AI Search vector index
→ GPT-4o retrieves relevant context and 
 evaluates each compliance control
→ Structured JSON output with status, 
 evidence, gaps and recommendations

TECH STACK:
Python | LangChain | Azure OpenAI | 
Azure AI Search | Azure Container Apps |
Docker | FastAPI | Streamlit | 
ChromaDB | GPT-4o | RAG

OUTCOME:
→ Working production deployment on Azure
→ Accessible via live HTTPS URL
→ Processes any PDF policy document
→ Generates downloadable compliance reports
→ Demonstrates end-to-end AI delivery
