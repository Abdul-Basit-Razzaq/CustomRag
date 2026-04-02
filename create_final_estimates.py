import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Create a new workbook
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Estimates"

# Define styles
header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=12)
summary_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
summary_font = Font(bold=True, color="FFFFFF", size=11)
section_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
section_font = Font(bold=True, size=11)
subtotal_fill = PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid")
subtotal_font = Font(bold=True, size=10)
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# Set column widths
ws.column_dimensions['A'].width = 30
ws.column_dimensions['B'].width = 35
ws.column_dimensions['C'].width = 60
ws.column_dimensions['D'].width = 18

# Title
ws.merge_cells('A1:D1')
ws['A1'] = 'CustomRag - Legal Document RAG System'
ws['A1'].font = Font(bold=True, size=14, color="FFFFFF")
ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
ws['A1'].fill = PatternFill(start_color="203864", end_color="203864", fill_type="solid")
ws.row_dimensions[1].height = 25

# Summary Section
row = 3
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'SUMMARY'
ws[f'A{row}'].font = summary_font
ws[f'A{row}'].fill = summary_fill
ws[f'A{row}'].alignment = Alignment(horizontal='left')
ws.row_dimensions[row].height = 18

row += 1
ws[f'A{row}'] = 'Work Estimate (Hours)'
ws[f'D{row}'].alignment = Alignment(horizontal='center')

row += 1
ws[f'A{row}'] = 'Engineering: Backend'
ws[f'D{row}'] = 126
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].border = border

row += 1
ws[f'A{row}'] = 'Polishing and Bug Fixing'
ws[f'D{row}'] = 16
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].border = border

row += 1
ws[f'A{row}'] = 'Backend Engineering Estimates Total'
ws[f'D{row}'] = 142
ws[f'A{row}'].font = Font(bold=True, size=11)
ws[f'D{row}'].font = Font(bold=True, size=12)
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].fill = subtotal_fill
    ws[f'{col}{row}'].border = border

# Detailed Breakdown Header
row += 2
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'DETAILED BREAKDOWN'
ws[f'A{row}'].font = summary_font
ws[f'A{row}'].fill = summary_fill
ws[f'A{row}'].alignment = Alignment(horizontal='left')

row += 1
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'Engineering Estimate'
ws[f'A{row}'].font = Font(italic=True, size=10)

row += 1
ws[f'A{row}'] = 'Feature'
ws[f'B{row}'] = 'Subtask'
ws[f'C{row}'] = 'Notes'
ws[f'D{row}'] = 'Work Estimate (Hrs)'
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].font = Font(bold=True)
    ws[f'{col}{row}'].fill = section_fill
    ws[f'{col}{row}'].border = border
    ws[f'{col}{row}'].alignment = Alignment(horizontal='center')

# RAG Pipeline Data
rag_data = [
    # Project Setup
    ('Project Setup', '', '', '', False),
    ('', 'Project Creation', 'Suggested Techstack: Django framework', 2, True),
    ('', 'Local Qdrant Setup', 'Persistent local vector DB with clean folder mapping', 3, True),
    ('', 'Local Ollama Setup', 'Integrate local models with backend and load test', 3, True),
    ('', 'RAG Base Architecture', 'End-to-end flow wiring for ingestion, embeddings, retrieval', 2, True),
    
    # Document Ingestion
    ('Document Ingestion', '', '', '', False),
    ('', 'Category Upload Flow', 'Upload + detect 4 categories with validation rules', 4, True),
    ('', 'Metadata Schema Design', 'Flexible metadata for future categories and filtering', 2, True),
    ('', 'Zchunk Integration', 'High-quality splitting with smart chunk boundaries', 4, True),
    ('', 'Ingestion Processor', 'Process, clean and store base text for all doc types', 4, True),
    
    # Chunking & Embeddings
    ('Chunking & Embeddings', '', '', '', False),
    ('', 'Chunk Transformer', 'Stable pipeline from raw Zchunk chunks to cleaned text', 4, True),
    ('', 'Embedding Generator', 'SPLADE + fallback embedding for consistency', 4, True),
    ('', 'Embedding Payload Mapper', 'Enrich payload with category, tags, confidentiality', 2, True),
    
    # Vector Database
    ('Vector Database', '', '', '', False),
    ('', 'Qdrant Collection Setup', 'Collections + indexes for category-level control', 2, True),
    ('', 'Payload Structure', 'Store metadata cleanly for filtering & access rules', 2, True),
    ('', 'Search API', 'Vector search + hybrid search + filter conditions', 2, True),
    
    # Retrieval Pipeline
    ('Retrieval Pipeline', '', '', '', False),
    ('', 'Retrieval Logic', 'Multi-step search optimized for legal document patterns', 4, True),
    ('', 'Zerank Integration', 'Reranking flow for final ordering and relevance', 4, True),
    ('', 'Similar Case Engine', 'Score logic to surface reused work from past cases', 2, True),
    
    # LLM Engine
    ('LLM Engine', '', '', '', False),
    ('', 'Prompt Templates', 'Structured prompts for summaries, case comparisons', 4, True),
    ('', 'Context Builder', 'Build LLM context from ranked chunks with guardrails', 4, True),
    ('', 'Local Model Integration', 'Smooth interaction with Ollama models & variants', 3, True),
    
    # Admin Panel
    ('Admin Panel', '', '', '', False),
    ('', 'Upload UI', 'Clean admin tool for uploading and organizing documents', 2, True),
    ('', 'Metadata Editor', 'Category, confidentiality, tags, date, custom fields', 3, True),
    ('', 'Re-Ingestion Trigger', 'Update metadata and rebuild embeddings on demand', 2, True),
    
    # User UI
    ('User UI', '', '', '', False),
    ('', 'Basic Chat View', 'Minimal user interface to query the RAG pipeline', 4, True),
    ('', 'Retrieval Viewer', 'Show sources, chunks, citations, document previews', 4, True),
    ('', 'Session History', 'Simple log of previous queries for reference', 4, True),
    
    # Auth
    ('Auth', '', '', '', False),
    ('', 'JWT Auth', 'Standard login flow to protect all internal routes', 2, True),
    ('', 'Role-Based Filtering', 'Prevent exposure of internal docs to non-internal users', 4, True),
    
    # Deployment
    ('Deployment', '', '', '', False),
    ('', 'Docker Environment', 'Containerize backend, Qdrant, Ollama, frontend', 4, True),
    ('', 'Local Hosting Setup', 'Final environment setup + performance tuning', 3, True),
]

for item in rag_data:
    row += 1
    ws[f'A{row}'] = item[0]
    ws[f'B{row}'] = item[1]
    ws[f'C{row}'] = item[2]
    ws[f'D{row}'] = item[3]
    
    for col in ['A', 'B', 'C', 'D']:
        ws[f'{col}{row}'].border = border
    
    if not item[4] and item[0]:  # Section header
        ws[f'A{row}'].font = section_font
        ws[f'A{row}'].fill = section_fill
    else:
        if item[4]:  # Data row
            ws[f'B{row}'].alignment = Alignment(indent=1)
            ws[f'C{row}'].alignment = Alignment(wrap_text=True)

# Python Script Task Section
row += 2
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'Python Script Task'
ws[f'A{row}'].font = summary_font
ws[f'A{row}'].fill = summary_fill
ws[f'A{row}'].alignment = Alignment(horizontal='left')

row += 1
ws[f'A{row}'] = 'Feature'
ws[f'B{row}'] = 'Subtask'
ws[f'C{row}'] = 'Notes'
ws[f'D{row}'] = 'Work Estimate (Hrs)'
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].font = Font(bold=True)
    ws[f'{col}{row}'].fill = section_fill
    ws[f'{col}{row}'].border = border
    ws[f'{col}{row}'].alignment = Alignment(horizontal='center')

python_data = [
    ('Document Formatting Engine', '', '', '', False),
    ('', 'Region-Based Format Selector', 'Map selected region to correct Word formatting template', 2, True),
    ('', 'Template Setup', 'Margins, font sizes, spacing, header/footer structure', 3, True),
    ('', 'DOCX Formatting Processor', 'Apply template formatting across full document', 3, True),
    ('', 'Output Generator', 'Produce final formatted DOCX for download', 2, True),
    ('', 'Local Project Setup', 'Set up codebase structure, dependencies, document utils', 1, True),
]

for item in python_data:
    row += 1
    ws[f'A{row}'] = item[0]
    ws[f'B{row}'] = item[1]
    ws[f'C{row}'] = item[2]
    ws[f'D{row}'] = item[3]
    
    for col in ['A', 'B', 'C', 'D']:
        ws[f'{col}{row}'].border = border
    
    if not item[4] and item[0]:  # Section header
        ws[f'A{row}'].font = section_font
        ws[f'A{row}'].fill = section_fill
    else:
        if item[4]:  # Data row
            ws[f'B{row}'].alignment = Alignment(indent=1)
            ws[f'C{row}'].alignment = Alignment(wrap_text=True)

# Save the workbook
wb.save('/home/abdul-basit/PycharmProjects/CustomRag/CustomRag_Estimates.xlsx')
print("✓ Excel file 'CustomRag_Estimates.xlsx' created successfully!")
print("\nEstimate Summary:")
print("├─ Backend Engineering: 104 hours")
print("├─ Polishing & Bug Fixing: 16 hours")
print("└─ Total: 120 hours")
print("\nStack: Django + FastAPI + Qdrant + Ollama (All Local)")
