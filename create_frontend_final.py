import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Create a new workbook
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Frontend Estimates"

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
ws.column_dimensions['A'].width = 35
ws.column_dimensions['B'].width = 40
ws.column_dimensions['C'].width = 65
ws.column_dimensions['D'].width = 18

# Title
ws.merge_cells('A1:D1')
ws['A1'] = 'CustomRag - Frontend (React + Express - Legal Document RAG)'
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
ws[f'A{row}'] = 'Engineering: Frontend'
ws[f'D{row}'] = 128
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].border = border

row += 1
ws[f'A{row}'] = 'Polishing and Bug Fixing'
ws[f'D{row}'] = 22
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].border = border

row += 1
ws[f'A{row}'] = 'Frontend Engineering Estimates Total'
ws[f'D{row}'] = 150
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

# Frontend Data - Simplified for Local Development
frontend_data = [
    ('Auth', '', '', '', False),
    ('', 'Login with OTP', 'UI + API integration, OTP generation & validation, token handling', 8, True),
    ('', 'Forgot Password', 'Reset flow, email verification, new password setup', 6, True),
    
    ('Core Layout & Navigation', '', '', '', False),
    ('', 'Sidebar & Layout Shell', 'Header, sidebar, breadcrumbs, role-aware navigation', 10, True),
    
    ('Knowledge Base & RAG', '', '', '', False),
    ('', 'KB Upload UI (PDF)', 'Upload PDFs to ingestion API, file validation', 10, True),
    ('', 'Ingestion Status View', 'Processing states, progress indicators, error messages', 6, True),
    ('', 'Retrieval Viewer', 'Display sources, chunks, citations, relevance scores', 8, True),
    ('', 'Search / Chat Interface', 'Query input field, answer display, formatting', 10, True),
    ('', 'Document Preview', 'Preview uploaded documents, document viewer', 6, True),
    
    ('Knowledge Base Page', '', '', '', False),
    ('', 'KB List & Management', 'Display uploaded documents, manage knowledge base', 8, True),
    ('', 'KB Search', 'Search within knowledge base, filter & sort', 6, True),
    
    ('Chat Page', '', '', '', False),
    ('', 'Chat Interface', 'Message display, conversation UI, typing indicators', 8, True),
    ('', 'Query Processing', 'Send queries, display responses with sources', 6, True),
    
    ('Session & History', '', '', '', False),
    ('', 'Session History', 'List previous queries & responses with timestamps', 6, True),
    ('', 'Conversation Viewer', 'View past conversations, context & sources', 6, True),
    
    ('Profile Page', '', '', '', False),
    ('', 'User Profile Display', 'Show user information, edit profile details', 4, True),
    ('', 'Profile Update', 'API integration for updating profile, validation', 4, True),
    ('', 'Avatar Management', 'Upload and manage user avatar', 3, True),
    
    ('Settings Page', '', '', '', False),
    ('', 'Settings UI', 'Dark mode toggle, language selection, notifications', 6, True),
    ('', 'Preference Storage', 'Local storage for user preferences', 3, True),
    
    ('About Us Page', '', '', '', False),
    ('', 'About Us Section', 'Static page with company info, team, mission', 4, True),
    
    ('Common Components', '', '', '', False),
    ('', 'Reusable UI Components', 'Forms, buttons, tables, modals, cards, alerts', 10, True),
    ('', 'Styling & Theming', 'Tailwind CSS, responsive design, dark mode support', 6, True),
    
    ('System Feedback', '', '', '', False),
    ('', 'Error Handling UI', 'API errors, ingestion failures, validation messages', 6, True),
    
    ('System Integration', '', '', '', False),
    ('', 'API Integration Layer', 'Connect React frontend to Express/Django backend', 10, True),
    ('', 'State Management', 'Auth/session state management, context API', 4, True),
    
    ('Common Features', '', '', '', False),
    ('', 'Activity Logs View', 'Basic logs for queries & ingestion events', 4, True),
    ('', 'File Upload Handler', 'Multiple file upload, drag-drop support', 5, True),
    ('', 'Loading & Skeleton States', 'Loading indicators, skeleton screens', 4, True),
]

for item in frontend_data:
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
wb.save('/home/abdul-basit/PycharmProjects/CustomRag/CustomRag_Frontend_Final.xlsx')
print("✓ Excel file 'CustomRag_Frontend_Final.xlsx' created successfully!")
print("\n" + "="*70)
print("FRONTEND ENGINEERING ESTIMATE - REACT JS + EXPRESS (Local Development)")
print("="*70)
print("Engineering: Frontend: 128 hours")
print("Polishing & Bug Fixing: 22 hours")
print("Frontend Engineering Estimates Total: 150 hours")
print("\nBreakdown by Feature:")
print("  • Auth (Login OTP + Forgot Password): 14h")
print("  • Core Layout & Navigation: 10h")
print("  • Knowledge Base & RAG: 40h")
print("  • Knowledge Base Page: 14h")
print("  • Chat Page: 14h")
print("  • Session & History: 12h")
print("  • Profile Page: 11h")
print("  • Settings Page: 9h")
print("  • About Us Page: 4h")
print("  • Common Components: 16h")
print("  • System Feedback: 6h")
print("  • System Integration: 14h")
print("  • Common Features: 13h")
print("="*70)
print("Technology Stack:")
print("  • Frontend: React JS")
print("  • Server: Express.js (for local routing & API)")
print("  • Styling: Tailwind CSS")
print("  • State Management: Context API")
print("  • Environment: Local Development (No Cloud Deployment)")
print("="*70)
print("TOTAL PROJECT: 120 (Backend) + 150 (Frontend) = 270 hours")
print("="*70)
