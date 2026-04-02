import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Create a new workbook
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Project Estimates"

# Define styles
header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
header_font = Font(bold=True, color="FFFFFF", size=12)
subheader_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
subheader_font = Font(bold=True, color="FFFFFF", size=11)
subtask_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
total_fill = PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid")
total_font = Font(bold=True, size=11)
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# Set column widths
ws.column_dimensions['A'].width = 35
ws.column_dimensions['B'].width = 50
ws.column_dimensions['C'].width = 60
ws.column_dimensions['D'].width = 15

# Title
ws.merge_cells('A1:D1')
ws['A1'] = 'CustomRag Backend - Local Development Estimate'
ws['A1'].font = Font(bold=True, size=14)
ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
ws['A1'].fill = PatternFill(start_color="203864", end_color="203864", fill_type="solid")
ws['A1'].font = Font(bold=True, size=14, color="FFFFFF")
ws.row_dimensions[1].height = 25

# Summary section
row = 3
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'SUMMARY (Local Development & Running)'
ws[f'A{row}'].font = header_font
ws[f'A{row}'].fill = header_fill
ws[f'A{row}'].alignment = Alignment(horizontal='center')

row += 1
ws[f'A{row}'] = 'Total Backend Engineering (Local)'
ws[f'D{row}'] = 139
ws[f'D{row}'].font = Font(bold=True, size=12)
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].border = border

row += 1
ws[f'A{row}'] = 'Note: All components run locally (no deployment)'
ws[f'A{row}'].font = Font(italic=True, size=10)
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'].alignment = Alignment(horizontal='left')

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
    ('1. PROJECT SETUP (LOCAL)', '', '', 40, True),
    ('', 'Project Creation', 'Create backend project using FastAPI', 3, False),
    ('', 'Local Development Environment', 'Setup Python virtual environment and dependencies', 4, False),
    ('', 'User Authentication Setup', 'Implement basic user authentication for local app', 5, False),
    ('', 'Setup Local Vector DB', 'Install and configure ChromaDB locally (no Docker)', 4, False),
    ('', 'Setup File Storage', 'Implement local file storage system for documents', 3, False),
    ('', 'Download & Setup Local LLM', 'Download LLaMa model and configure Ollama locally', 8, False),
    ('', 'Test Local LLM Integration', 'Test and optimize local LLM performance', 5, False),
    ('', 'Local Environment Configuration', 'Configure .env files and local settings', 3, False),
    ('', 'Docker Setup (Optional)', 'Optional Docker setup for ChromaDB container', 5, False),
    
    ('2. AUTHENTICATION', '', '', 4, True),
    ('', 'Auto Sign-up & User Creation', 'Implement auto sign up and user creation', 4, False),
    
    ('3. DOCUMENT HANDLING', '', '', 55, True),
    ('', 'Upload API', 'Upload PDF/Word/Excel with format/type validation', 5, False),
    ('', 'Secure File Storage', 'Save uploaded files securely in structured directory', 3, False),
    ('', 'Parse Word Documents', 'Extract plain text using python-docx', 3, False),
    ('', 'Parse PDF Documents', 'Extract plain text using pdfminer.six', 4, False),
    ('', 'Parse Excel Documents', 'Extract data using openpyxl', 3, False),
    ('', 'Text Preprocessing & Chunking', 'Implement chunking strategy for optimal embeddings', 5, False),
    ('', 'Setup Local Embedding Model', 'Configure MiniLM/BGE via sentence-transformers locally', 4, False),
    ('', 'Generate Vector Embeddings', 'Batch processing for embedding generation', 8, False),
    ('', 'Optimize Embedding Pipeline', 'Implement caching and async processing', 6, False),
    ('', 'Store Embeddings in ChromaDB', 'Save vector embeddings and metadata to local ChromaDB', 4, False),
    ('', 'Semantic Search & Retrieval', 'Implement vector similarity search', 5, False),
    ('', 'Prompt Template Design', 'Design and implement prompt injection logic', 3, False),
    ('', 'Local LLM API Integration', 'Connect to locally running LLaMa via Ollama', 2, False),
    ('', 'Auto-delete Documents', 'Background task for 30-day file cleanup', 2, False),
    
    ('4. CHAT FUNCTIONALITY', '', '', 10, True),
    ('', 'Chat Session Management', 'Implement chat session creation and management', 3, False),
    ('', 'Chat History Storage', 'Store and retrieve chat history', 3, False),
    ('', 'Display Previous Chats List', 'API to display list of previous chats', 4, False),
    
    ('5. DASHBOARD & LOGS', '', '', 6, True),
    ('', 'Upload Action Logging', 'Log file uploads with user metadata and timestamp', 3, False),
    ('', 'Review Completion Logging', 'Log LLM reviews with metadata and user association', 3, False),
    
    ('6. ADMIN PANEL', '', '', 6, True),
    ('', 'FastAPI Admin Panel', 'Setup and configure admin panel for FastAPI', 6, False),
    
    ('7. LOCAL TESTING & DEBUGGING', '', '', 18, True),
    ('', 'Code Review & Bug Fixes', 'Review code and fix bugs/edge cases', 8, False),
    ('', 'Local Integration Testing', 'Test all components running locally', 6, False),
    ('', 'Documentation', 'API documentation and local setup guide', 4, False),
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
        ws[f'A{row}'].font = Font(bold=True, size=11)
        ws[f'D{row}'].font = total_font
        for col in ['A', 'B', 'C', 'D']:
            ws[f'{col}{row}'].fill = total_fill
    else:
        ws[f'B{row}'].alignment = Alignment(indent=1)

# Add embedding work breakdown section
row += 2
ws.merge_cells(f'A{row}:D{row}')
ws[f'A{row}'] = 'EMBEDDING WORK BREAKDOWN (23 hours total) - All Local'
ws[f'A{row}'].font = subheader_font
ws[f'A{row}'].fill = subheader_fill
ws[f'A{row}'].alignment = Alignment(horizontal='center')

embedding_breakdown = [
    ('Text Chunking & Preprocessing', 5),
    ('Local Embedding Model Setup (sentence-transformers)', 4),
    ('Vector Generation (local processing)', 8),
    ('Pipeline Optimization (caching/async)', 6),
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
ws[f'A{row}'] = 'CRITICAL PATH ITEMS (Local Development)'
ws[f'A{row}'].font = subheader_font
ws[f'A{row}'].fill = subheader_fill
ws[f'A{row}'].alignment = Alignment(horizontal='center')

critical_items = [
    ('Local LLM Setup & Testing (LLaMa + Ollama)', 13),
    ('Vector Embedding Pipeline (local)', 23),
    ('Document Parsing & Processing', 15),
    ('ChromaDB Local Integration', 9),
    ('Local Environment Configuration', 7),
]

for task, hours in critical_items:
    row += 1
    ws[f'B{row}'] = task
    ws[f'D{row}'] = hours
    for col in ['A', 'B', 'C', 'D']:
        ws[f'{col}{row}'].border = border
    ws[f'B{row}'].alignment = Alignment(indent=1)
    ws[f'D{row}'].font = Font(bold=True)

# Save the workbook
wb.save('/home/abdul-basit/PycharmProjects/CustomRag/Project_Estimates.xlsx')
print("Excel file 'Project_Estimates.xlsx' has been created successfully!")
