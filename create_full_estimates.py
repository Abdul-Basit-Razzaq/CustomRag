import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Create a new workbook
wb = openpyxl.Workbook()

# Backend Sheet
ws_backend = wb.active
ws_backend.title = "Backend"

# Frontend Sheet
ws_frontend = wb.create_sheet("Frontend")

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

# ==================== BACKEND SHEET ====================
for ws in [ws_backend, ws_frontend]:
    ws.column_dimensions['A'].width = 30
    ws.column_dimensions['B'].width = 35
    ws.column_dimensions['C'].width = 60
    ws.column_dimensions['D'].width = 18

# Backend Title
ws_backend.merge_cells('A1:D1')
ws_backend['A1'] = 'CustomRag - Backend (Django + FastAPI + Qdrant + Ollama)'
ws_backend['A1'].font = Font(bold=True, size=14, color="FFFFFF")
ws_backend['A1'].alignment = Alignment(horizontal='center', vertical='center')
ws_backend['A1'].fill = PatternFill(start_color="203864", end_color="203864", fill_type="solid")
ws_backend.row_dimensions[1].height = 25

# Backend Summary Section
row = 3
ws_backend.merge_cells(f'A{row}:D{row}')
ws_backend[f'A{row}'] = 'SUMMARY'
ws_backend[f'A{row}'].font = summary_font
ws_backend[f'A{row}'].fill = summary_fill
ws_backend[f'A{row}'].alignment = Alignment(horizontal='left')

row += 1
ws_backend[f'A{row}'] = 'Work Estimate (Hours)'

row += 1
ws_backend[f'A{row}'] = 'Engineering: Backend'
ws_backend[f'D{row}'] = 104
for col in ['A', 'B', 'C', 'D']:
    ws_backend[f'{col}{row}'].border = border

row += 1
ws_backend[f'A{row}'] = 'Polishing and Bug Fixing'
ws_backend[f'D{row}'] = 16
for col in ['A', 'B', 'C', 'D']:
    ws_backend[f'{col}{row}'].border = border

row += 1
ws_backend[f'A{row}'] = 'Backend Engineering Estimates Total'
ws_backend[f'D{row}'] = 120
ws_backend[f'A{row}'].font = Font(bold=True, size=11)
ws_backend[f'D{row}'].font = Font(bold=True, size=12)
for col in ['A', 'B', 'C', 'D']:
    ws_backend[f'{col}{row}'].fill = subtotal_fill
    ws_backend[f'{col}{row}'].border = border

# Backend Detailed Breakdown Header
row += 2
ws_backend.merge_cells(f'A{row}:D{row}')
ws_backend[f'A{row}'] = 'DETAILED BREAKDOWN'
ws_backend[f'A{row}'].font = summary_font
ws_backend[f'A{row}'].fill = summary_fill

row += 1
ws_backend.merge_cells(f'A{row}:D{row}')
ws_backend[f'A{row}'] = 'Engineering Estimate'
ws_backend[f'A{row}'].font = Font(italic=True, size=10)

row += 1
ws_backend[f'A{row}'] = 'Feature'
ws_backend[f'B{row}'] = 'Subtask'
ws_backend[f'C{row}'] = 'Notes'
ws_backend[f'D{row}'] = 'Work Estimate (Hrs)'
for col in ['A', 'B', 'C', 'D']:
    ws_backend[f'{col}{row}'].font = Font(bold=True)
    ws_backend[f'{col}{row}'].fill = section_fill
    ws_backend[f'{col}{row}'].border = border
    ws_backend[f'{col}{row}'].alignment = Alignment(horizontal='center')

# Backend Data
backend_data = [
    ('Project Setup', '', '', '', False),
    ('', 'Project Creation', 'Suggested Techstack: Django framework', 2, True),
    ('', 'Local Qdrant Setup', 'Persistent local vector DB with clean folder mapping', 3, True),
    ('', 'Local Ollama Setup', 'Integrate local models with backend and load test', 3, True),
    ('', 'RAG Base Architecture', 'End-to-end flow wiring for ingestion, embeddings, retrieval', 2, True),
    
    ('Document Ingestion', '', '', '', False),
    ('', 'Category Upload Flow', 'Upload + detect 4 categories with validation rules', 4, True),
    ('', 'Metadata Schema Design', 'Flexible metadata for future categories and filtering', 2, True),
    ('', 'Zchunk Integration', 'High-quality splitting with smart chunk boundaries', 4, True),
    ('', 'Ingestion Processor', 'Process, clean and store base text for all doc types', 4, True),
    
    ('Chunking & Embeddings', '', '', '', False),
    ('', 'Chunk Transformer', 'Stable pipeline from raw Zchunk chunks to cleaned text', 4, True),
    ('', 'Embedding Generator', 'SPLADE + fallback embedding for consistency', 4, True),
    ('', 'Embedding Payload Mapper', 'Enrich payload with category, tags, confidentiality', 2, True),
    
    ('Vector Database', '', '', '', False),
    ('', 'Qdrant Collection Setup', 'Collections + indexes for category-level control', 2, True),
    ('', 'Payload Structure', 'Store metadata cleanly for filtering & access rules', 2, True),
    ('', 'Search API', 'Vector search + hybrid search + filter conditions', 2, True),
    
    ('Retrieval Pipeline', '', '', '', False),
    ('', 'Retrieval Logic', 'Multi-step search optimized for legal document patterns', 4, True),
    ('', 'Zerank Integration', 'Reranking flow for final ordering and relevance', 4, True),
    ('', 'Similar Case Engine', 'Score logic to surface reused work from past cases', 2, True),
    
    ('LLM Engine', '', '', '', False),
    ('', 'Prompt Templates', 'Structured prompts for summaries, case comparisons', 4, True),
    ('', 'Context Builder', 'Build LLM context from ranked chunks with guardrails', 4, True),
    ('', 'Local Model Integration', 'Smooth interaction with Ollama models & variants', 3, True),
    
    ('Admin Panel', '', '', '', False),
    ('', 'Upload UI', 'Clean admin tool for uploading and organizing documents', 2, True),
    ('', 'Metadata Editor', 'Category, confidentiality, tags, date, custom fields', 3, True),
    ('', 'Re-Ingestion Trigger', 'Update metadata and rebuild embeddings on demand', 2, True),
    
    ('Auth', '', '', '', False),
    ('', 'JWT Auth', 'Standard login flow to protect all internal routes', 2, True),
    ('', 'Role-Based Filtering', 'Prevent exposure of internal docs to non-internal users', 4, True),
    
    ('Deployment', '', '', '', False),
    ('', 'Docker Environment', 'Containerize backend, Qdrant, Ollama, frontend', 4, True),
    ('', 'Local Hosting Setup', 'Final environment setup + performance tuning', 3, True),
]

for item in backend_data:
    row += 1
    ws_backend[f'A{row}'] = item[0]
    ws_backend[f'B{row}'] = item[1]
    ws_backend[f'C{row}'] = item[2]
    ws_backend[f'D{row}'] = item[3]
    
    for col in ['A', 'B', 'C', 'D']:
        ws_backend[f'{col}{row}'].border = border
    
    if not item[4] and item[0]:
        ws_backend[f'A{row}'].font = section_font
        ws_backend[f'A{row}'].fill = section_fill
    else:
        if item[4]:
            ws_backend[f'B{row}'].alignment = Alignment(indent=1)
            ws_backend[f'C{row}'].alignment = Alignment(wrap_text=True)

# ==================== FRONTEND SHEET ====================
# Frontend Title
ws_frontend.merge_cells('A1:D1')
ws_frontend['A1'] = 'CustomRag - Frontend (React JS - Local Development)'
ws_frontend['A1'].font = Font(bold=True, size=14, color="FFFFFF")
ws_frontend['A1'].alignment = Alignment(horizontal='center', vertical='center')
ws_frontend['A1'].fill = PatternFill(start_color="203864", end_color="203864", fill_type="solid")
ws_frontend.row_dimensions[1].height = 25

# Frontend Summary Section
row = 3
ws_frontend.merge_cells(f'A{row}:D{row}')
ws_frontend[f'A{row}'] = 'SUMMARY'
ws_frontend[f'A{row}'].font = summary_font
ws_frontend[f'A{row}'].fill = summary_fill
ws_frontend[f'A{row}'].alignment = Alignment(horizontal='left')

row += 1
ws_frontend[f'A{row}'] = 'Work Estimate (Hours)'

row += 1
ws_frontend[f'A{row}'] = 'Engineering: Frontend'
ws_frontend[f'D{row}'] = 108
for col in ['A', 'B', 'C', 'D']:
    ws_frontend[f'{col}{row}'].border = border

row += 1
ws_frontend[f'A{row}'] = 'Polishing and Bug Fixing'
ws_frontend[f'D{row}'] = 26
for col in ['A', 'B', 'C', 'D']:
    ws_frontend[f'{col}{row}'].border = border

row += 1
ws_frontend[f'A{row}'] = 'Frontend Engineering Estimates Total'
ws_frontend[f'D{row}'] = 134
ws_frontend[f'A{row}'].font = Font(bold=True, size=11)
ws_frontend[f'D{row}'].font = Font(bold=True, size=12)
for col in ['A', 'B', 'C', 'D']:
    ws_frontend[f'{col}{row}'].fill = subtotal_fill
    ws_frontend[f'{col}{row}'].border = border

# Frontend Detailed Breakdown Header
row += 2
ws_frontend.merge_cells(f'A{row}:D{row}')
ws_frontend[f'A{row}'] = 'DETAILED BREAKDOWN'
ws_frontend[f'A{row}'].font = summary_font
ws_frontend[f'A{row}'].fill = summary_fill

row += 1
ws_frontend.merge_cells(f'A{row}:D{row}')
ws_frontend[f'A{row}'] = 'Engineering Estimate'
ws_frontend[f'A{row}'].font = Font(italic=True, size=10)

row += 1
ws_frontend[f'A{row}'] = 'Feature'
ws_frontend[f'B{row}'] = 'Subtask'
ws_frontend[f'C{row}'] = 'Notes'
ws_frontend[f'D{row}'] = 'Work Estimate (Hrs)'
for col in ['A', 'B', 'C', 'D']:
    ws_frontend[f'{col}{row}'].font = Font(bold=True)
    ws_frontend[f'{col}{row}'].fill = section_fill
    ws_frontend[f'{col}{row}'].border = border
    ws_frontend[f'{col}{row}'].alignment = Alignment(horizontal='center')

# Frontend Data - LOCAL ONLY, NO DEPLOYMENT
frontend_data = [
    ('Project Setup', '', '', '', False),
    ('', 'React Project Creation', 'Create React JS project with local dev environment', 2, True),
    ('', 'Local Configuration', 'Setup env variables, API endpoints for local backend', 2, True),
    
    ('Authentication', '', '', '', False),
    ('', 'Login/Logout UI', 'Login form, token handling, session management', 6, True),
    ('', 'Signup/Password Reset', 'User signup, password reset, forgot password flows', 8, True),
    ('', 'Role-Based Route Guards', 'Private/public routing, dynamic menus by role', 8, True),
    ('', 'Frontend RBAC Enforcement', 'Hide/disable UI elements based on roles', 6, True),
    
    ('Users Management', '', '', '', False),
    ('', 'User Management UI', 'Block/suspend users, manage user access', 5, True),
    ('', 'Create New Users', 'Admin panel to create users, send credentials', 6, True),
    ('', 'View/List Users', 'Display users in role-aware view with filters', 3, True),
    ('', 'Edit User Roles', 'Assign and manage user roles with boundaries', 4, True),
    
    ('Profile', '', '', '', False),
    ('', 'Profile Details UI', 'Add and manage user profile information', 4, True),
    ('', 'Role-Based Profile Access', 'Enforce access controls on profile pages', 4, True),
    
    ('Dashboard', '', '', '', False),
    ('', 'Admin Dashboard', 'Display platform hierarchy, statistics, overview', 12, True),
    ('', 'Sidebar Navigation', 'Role-aware navigation menu and breadcrumbs', 6, True),
    ('', 'Dashboard Analytics', 'Key metrics, usage stats, activity logs', 6, True),
    
    ('Knowledge Base & RAG', '', '', '', False),
    ('', 'KB Upload UI', 'Upload files, manage documents, assign to agents', 8, True),
    ('', 'Search Integration', 'Display search results from Qdrant with filters', 6, True),
    ('', 'Document Preview', 'Show document content, sources, citations', 4, True),
    
    ('Agent Management', '', '', '', False),
    ('', 'Agent CRUD UI', 'Create, edit, delete agents and templates', 8, True),
    ('', 'Agent Configuration', 'Configure agent settings and parameters', 4, True),
    
    ('Approval & Governance', '', '', '', False),
    ('', 'Approval UI', 'List, filter, approve/reject requests', 8, True),
    ('', 'Status Indicators', 'Display approval status, disable unauthorized actions', 4, True),
    
    ('Botpress Integration', '', '', '', False),
    ('', 'Botpress Chat Widget', 'Connect and display Botpress chat interface', 8, True),
    
    ('Analytics & Logs', '', '', '', False),
    ('', 'Event Logs Display', 'Show conversation events and activity logs', 6, True),
    
    ('Common Components', '', '', '', False),
    ('', 'Reusable UI Components', 'Buttons, forms, tables, modals, notifications', 8, True),
    ('', 'Styling & Theming', 'CSS/Tailwind setup, responsive design', 6, True),
]

for item in frontend_data:
    row += 1
    ws_frontend[f'A{row}'] = item[0]
    ws_frontend[f'B{row}'] = item[1]
    ws_frontend[f'C{row}'] = item[2]
    ws_frontend[f'D{row}'] = item[3]
    
    for col in ['A', 'B', 'C', 'D']:
        ws_frontend[f'{col}{row}'].border = border
    
    if not item[4] and item[0]:
        ws_frontend[f'A{row}'].font = section_font
        ws_frontend[f'A{row}'].fill = section_fill
    else:
        if item[4]:
            ws_frontend[f'B{row}'].alignment = Alignment(indent=1)
            ws_frontend[f'C{row}'].alignment = Alignment(wrap_text=True)

# Save the workbook
wb.save('/home/abdul-basit/PycharmProjects/CustomRag/CustomRag_Full_Estimates.xlsx')
print("✓ Excel file 'CustomRag_Full_Estimates.xlsx' created successfully!")
print("\n" + "="*60)
print("BACKEND ESTIMATE (Django + FastAPI + Qdrant + Ollama)")
print("="*60)
print("├─ Engineering: Backend: 104 hours")
print("├─ Polishing & Bug Fixing: 16 hours")
print("└─ Total: 120 hours")
print("\nBreakdown:")
print("  • Project Setup: 10h")
print("  • Document Ingestion: 14h")
print("  • Chunking & Embeddings: 10h")
print("  • Vector Database: 6h")
print("  • Retrieval Pipeline: 10h")
print("  • LLM Engine: 11h")
print("  • Admin Panel: 7h")
print("  • Auth: 6h")
print("  • Deployment (Local): 7h")
print("\n" + "="*60)
print("FRONTEND ESTIMATE (React JS - Local Development)")
print("="*60)
print("├─ Engineering: Frontend: 108 hours")
print("├─ Polishing & Bug Fixing: 26 hours")
print("└─ Total: 134 hours")
print("\nBreakdown:")
print("  • Project Setup: 4h")
print("  • Authentication: 28h")
print("  • Users Management: 18h")
print("  • Profile: 8h")
print("  • Dashboard: 24h")
print("  • Knowledge Base & RAG: 18h")
print("  • Agent Management: 12h")
print("  • Approval & Governance: 12h")
print("  • Botpress Integration: 8h")
print("  • Analytics & Logs: 6h")
print("  • Common Components: 14h")
print("\n" + "="*60)
print("TOTAL PROJECT ESTIMATE: 254 hours")
print("="*60)
print("All running locally - no cloud deployment, complete data privacy control")
