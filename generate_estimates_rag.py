import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Create a new workbook
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Project Estimates"

# Define styles
header_fill = PatternFill(start_color="1B4D3E", end_color="1B4D3E", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=12)
security_fill = PatternFill(start_color="D32F2F", end_color="D32F2F", fill_type="solid")
security_font = Font(bold=True, color="FFFFFF", size=11)
subheader_fill = PatternFill(start_color="2E7D6E", end_color="2E7D6E", fill_type="solid")
subheader_font = Font(bold=True, color="FFFFFF", size=11)
subtask_fill = PatternFill(start_color="B2DFDB", end_color="B2DFDB", fill_type="solid")
total_fill = PatternFill(start_color="FFE0B2", end_color="FFE0B2", fill_type="solid")
total_font = Font(bold=True, size=11)
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# Set column widths
ws.column_dimensions['A'].width = 35
ws.column_dimensions['B'].width = 45
ws.column_dimensions['C'].width = 65
ws.column_dimensions['D'].width = 15

# Title
ws.merge_cells('A1:D1')
ws['A1'] = 'CustomRag Legal Document RAG - Local Development Estimate'
ws['A1'].font = Font(bold=True, size=14, color="FFFFFF")
ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
ws['A1'].fill = PatternFill(start_color="0D47A1", end_color="0D47A1", fill_type="solid")
ws.row_dimensions[1].height = 25

# Subtitle - Privacy Focus
ws.merge_cells('A2:D2')
ws['A2'] = 'Focus: Local Deployment with Data Privacy & Security'
ws['A2'].font = Font(italic=True, size=10, color="FFFFFF")
ws['A2'].alignment = Alignment(horizontal='center')
ws['A2'].fill = PatternFill(start_color="C62828", end_color="C62828", fill_type="solid")
ws.row_dimensions[2].height = 18

# Summary section
row = 4
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'SUMMARY - Local RAG System'
ws[f'A{row}'].font = header_font
ws[f'A{row}'].fill = header_fill
ws[f'A{row}'].alignment = Alignment(horizontal='center')

row += 1
ws[f'A{row}'] = 'Total Development Hours'
ws[f'D{row}'] = 120
ws[f'D{row}'].font = Font(bold=True, size=13)
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].border = border

row += 1
ws[f'A{row}'] = 'Data Privacy/Security Included'
ws[f'D{row}'] = 12
ws[f'D{row}'].font = Font(bold=True, size=11, color="C62828")
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].border = border

# Detailed Breakdown Header
row += 2
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'DETAILED BREAKDOWN'
ws[f'A{row}'].font = header_font
ws[f'A{row}'].fill = header_fill
ws[f'A{row}'].alignment = Alignment(horizontal='center')

row += 1
ws[f'A{row}'] = 'Feature'
ws[f'B{row}'] = 'Subtask'
ws[f'C{row}'] = 'Notes'
ws[f'D{row}'] = 'Hours'
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].font = Font(bold=True)
    ws[f'{col}{row}'].fill = subtask_fill
    ws[f'{col}{row}'].border = border
    ws[f'{col}{row}'].alignment = Alignment(horizontal='center')

# Data
data = [
    ('1. PROJECT SETUP', '', '', 10, True),
    ('', 'Project Creation', 'Django framework with FastAPI for APIs', 2, False),
    ('', 'Local Qdrant Setup', 'Persistent local vector DB with folder mapping', 3, False),
    ('', 'Local Ollama Setup', 'Integrate local models with backend and load test', 3, False),
    ('', 'RAG Base Architecture', 'End-to-end flow: ingestion → embeddings → retrieval', 2, False),
    
    ('2. DOCUMENT INGESTION', '', '', 14, True),
    ('', 'Category Upload Flow', 'Upload + detect 4 categories with validation rules', 4, False),
    ('', 'Metadata Schema Design', 'Flexible metadata for categories and filtering', 2, False),
    ('', 'Zchunk Integration', 'High-quality splitting with smart chunk boundaries', 4, False),
    ('', 'Ingestion Processor', 'Process, clean and store base text for all doc types', 4, False),
    
    ('3. CHUNKING & EMBEDDINGS', '', '', 10, True),
    ('', 'Chunk Transformer', 'Stable pipeline from raw chunks to cleaned text', 4, False),
    ('', 'Embedding Generator', 'SPLADE + fallback embedding for consistency', 4, False),
    ('', 'Embedding Payload Mapper', 'Enrich payload with category, tags, confidentiality', 2, False),
    
    ('4. VECTOR DATABASE', '', '', 6, True),
    ('', 'Qdrant Collection Setup', 'Collections + indexes for category-level control', 2, False),
    ('', 'Payload Structure', 'Store metadata cleanly for filtering & access rules', 2, False),
    ('', 'Search API', 'Vector search + hybrid search + filter conditions', 2, False),
    
    ('5. RETRIEVAL PIPELINE', '', '', 10, True),
    ('', 'Retrieval Logic', 'Multi-step search optimized for legal patterns', 4, False),
    ('', 'Zerank Integration', 'Reranking flow for final ordering and relevance', 4, False),
    ('', 'Similar Case Engine', 'Score logic to surface reused work from cases', 2, False),
    
    ('6. LLM ENGINE', '', '', 11, True),
    ('', 'Prompt Templates', 'Structured prompts for summaries, case comparisons', 4, False),
    ('', 'Context Builder', 'Build LLM context from ranked chunks with guardrails', 4, False),
    ('', 'Local Model Integration', 'Smooth interaction with Ollama models & variants', 3, False),
    
    ('7. ADMIN PANEL', '', '', 7, True),
    ('', 'Upload UI', 'Clean admin tool for uploading and organizing documents', 2, False),
    ('', 'Metadata Editor', 'Category, confidentiality, tags, date, custom fields', 3, False),
    ('', 'Re-Ingestion Trigger', 'Update metadata and rebuild embeddings on demand', 2, False),
    
    ('8. USER INTERFACE', '', '', 12, True),
    ('', 'Basic Chat View', 'Minimal user interface to query the RAG pipeline', 4, False),
    ('', 'Retrieval Viewer', 'Show sources, chunks, citations, document previews', 4, False),
    ('', 'Session History', 'Simple log of previous queries for reference', 4, False),
    
    ('9. AUTHENTICATION & RBAC', '', '', 6, True),
    ('', 'JWT Auth', 'Standard login flow to protect all internal routes', 2, False),
    ('', 'Role-Based Filtering', 'Prevent exposure of internal docs to non-internal users', 4, False),
    
    ('10. DEPLOYMENT & LOCAL HOSTING', '', '', 7, True),
    ('', 'Docker Environment', 'Containerize backend, Qdrant, Ollama, frontend', 4, False),
    ('', 'Local Hosting Setup', 'Final environment setup + performance tuning', 3, False),
    
    ('11. DATA PRIVACY & SECURITY', '', '', 12, True),
    ('', 'Encryption at Rest', 'AES-256 encryption for stored documents and embeddings', 3, False),
    ('', 'Secure Communication', 'TLS/SSL for all local communication channels', 2, False),
    ('', 'Access Control Policies', 'Fine-grained permissions and audit logging', 3, False),
    ('', 'Data Retention Policy', 'Auto-purge old documents with configurable retention', 2, False),
    ('', 'Privacy Compliance', 'GDPR-ready deletion, data export, compliance testing', 2, False),
    
    ('12. TESTING & VALIDATION', '', '', 5, True),
    ('', 'Integration Testing', 'Test all components end-to-end locally', 3, False),
    ('', 'Security Testing', 'Privacy and access control verification', 2, False),
]

for item in data:
    row += 1
    ws[f'A{row}'] = item[0]
    ws[f'B{row}'] = item[1]
    ws[f'C{row}'] = item[2]
    ws[f'D{row}'] = item[3]
    
    for col in ['A', 'B', 'C', 'D']:
        ws[f'{col}{row}'].border = border
    
    if item[4]:  # If it's a category header
        if 'PRIVACY' in item[0]:
            ws[f'A{row}'].fill = security_fill
            ws[f'A{row}'].font = security_font
            for col in ['B', 'C', 'D']:
                ws[f'{col}{row}'].fill = security_fill
                ws[f'{col}{row}'].font = security_font
        else:
            ws[f'A{row}'].font = Font(bold=True, size=11)
            ws[f'D{row}'].font = total_font
            for col in ['A', 'B', 'C', 'D']:
                ws[f'{col}{row}'].fill = total_fill
    else:
        ws[f'B{row}'].alignment = Alignment(indent=1)

# Add embedding work breakdown section
row += 2
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'EMBEDDING & VECTOR WORK BREAKDOWN (23 hours total)'
ws[f'A{row}'].font = subheader_font
ws[f'A{row}'].fill = subheader_fill
ws[f'A{row}'].alignment = Alignment(horizontal='center')

embedding_breakdown = [
    ('Zchunk Integration & Chunking', 4),
    ('Local Embedding Model (SPLADE)', 4),
    ('Vector Generation Pipeline', 8),
    ('Qdrant Integration & Indexing', 7),
]

for task, hours in embedding_breakdown:
    row += 1
    ws[f'B{row}'] = task
    ws[f'D{row}'] = hours
    for col in ['A', 'B', 'C', 'D']:
        ws[f'{col}{row}'].border = border
    ws[f'B{row}'].alignment = Alignment(indent=1)

# Critical Path section
row += 2
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'CRITICAL PATH & PRIORITIES'
ws[f'A{row}'].font = subheader_font
ws[f'A{row}'].fill = subheader_fill
ws[f'A{row}'].alignment = Alignment(horizontal='center')

critical_items = [
    ('Local Qdrant + Ollama Setup', 6, 'Foundation'),
    ('Document Ingestion Pipeline', 14, 'Core Feature'),
    ('Embedding & Vector Pipeline', 23, 'Core Feature'),
    ('Retrieval & RAG Logic', 10, 'Core Feature'),
    ('Data Privacy & Encryption', 12, 'Security (P0)'),
    ('Auth & Access Control', 6, 'Security (P0)'),
    ('LLM Integration & Testing', 11, 'Core Feature'),
]

for task, hours, priority in critical_items:
    row += 1
    ws[f'B{row}'] = task
    ws[f'D{row}'] = hours
    ws[f'C{row}'] = priority
    for col in ['A', 'B', 'C', 'D']:
        ws[f'{col}{row}'].border = border
    ws[f'B{row}'].alignment = Alignment(indent=1)
    if 'Security' in priority or 'Privacy' in task:
        ws[f'B{row}'].font = Font(color="C62828", bold=True)
        ws[f'C{row}'].font = Font(color="C62828", bold=True)

# Key Features section
row += 2
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'KEY FEATURES - LOCAL DEPLOYMENT'
ws[f'A{row}'].font = subheader_font
ws[f'A{row}'].fill = subheader_fill
ws[f'A{row}'].alignment = Alignment(horizontal='center')

features = [
    'Django + FastAPI backend (fully local)',
    'Qdrant vector DB (local, persistent)',
    'Ollama for local LLM (no external API calls)',
    'All data stored locally with AES-256 encryption',
    'No cloud dependencies - complete privacy control',
    'Role-based access with audit logging',
    'Zchunk for intelligent document chunking',
    'SPLADE embeddings for legal document optimization',
]

for feature in features:
    row += 1
    ws[f'B{row}'] = feature
    ws.merge_cells(f'B{row}:D{row}')
    for col in ['A', 'B', 'C', 'D']:
        ws[f'{col}{row}'].border = border
    ws[f'B{row}'].alignment = Alignment(indent=1, wrap_text=True)

# Save the workbook
wb.save('/home/abdul-basit/PycharmProjects/CustomRag/Project_Estimates_RAG.xlsx')
print("Excel file 'Project_Estimates_RAG.xlsx' has been created successfully!")
print("\nEstimate Summary:")
print("- Total Development: 120 hours")
print("- Data Privacy & Security: 12 hours (integrated)")
print("- Local Deployment: All components run locally")
print("- Key Focus: Legal document RAG with complete data privacy")
