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
ws.column_dimensions['A'].width = 30
ws.column_dimensions['B'].width = 35
ws.column_dimensions['C'].width = 60
ws.column_dimensions['D'].width = 18

# Title
ws.merge_cells('A1:D1')
ws['A1'] = 'CustomRag - Frontend (React JS - Legal Document RAG)'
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
ws[f'D{row}'] = 362
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].border = border

row += 1
ws[f'A{row}'] = 'Polishing and Bug Fixing'
ws[f'D{row}'] = 58
for col in ['A', 'B', 'C', 'D']:
    ws[f'{col}{row}'].border = border

row += 1
ws[f'A{row}'] = 'Frontend Engineering Estimates Total'
ws[f'D{row}'] = 420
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

# Frontend Data
frontend_data = [
    ('Auth', '', '', '', False),
    ('', 'Login / Logout', 'UI + API integration, token handling, redirect by role', 8, True),
    ('', 'Role-Based Route Guards', 'Private/public routing based on role', 6, True),
    
    ('Core Layout & Navigation', '', '', '', False),
    ('', 'Sidebar & Layout Shell', 'Header, sidebar, breadcrumbs; role-aware', 10, True),
    
    ('Knowledge Base & RAG', '', '', '', False),
    ('', 'KB Upload UI (PDF)', 'Upload PDFs to ingestion API', 10, True),
    ('', 'Ingestion Status View', 'Processing states and errors', 6, True),
    ('', 'Retrieval Viewer', 'Sources, chunks, citations', 8, True),
    ('', 'Search / Chat Interface', 'Query input + answer display', 10, True),
    ('', 'Document Preview', 'Preview uploaded documents', 6, True),
    
    ('Session & History', '', '', '', False),
    ('', 'Session History', 'List previous queries & responses', 6, True),
    ('', 'Conversation Viewer', 'View past context & sources', 6, True),
    
    ('Common Components', '', '', '', False),
    ('', 'Reusable UI Components', 'Forms, buttons, tables, modals', 10, True),
    ('', 'Styling & Theming', 'Clean UI, responsive layout', 6, True),
    
    ('System Feedback', '', '', '', False),
    ('', 'Error Handling UI', 'API errors, ingestion failures', 6, True),
    
    ('System Integration', '', '', '', False),
    ('', 'API Integration Layer', 'Connect frontend to backend APIs', 10, True),
    ('', 'State Management', 'Auth/session state management', 4, True),
    
    ('Logs', '', '', '', False),
    ('', 'Activity Logs View', 'Basic logs for queries & ingestion', 4, True),
    
    ('Profile', '', '', '', False),
    ('', 'Add Profile Details', 'API + UI to add profile details. Users can only add for themselves', 4, True),
    ('', 'Manage / Update Profile', 'API + UI to update profile details. Enforce role-based access', 4, True),
    ('', 'Role-Aware Access Controls', 'Integrate RBAC checks across profile pages and user actions', 4, True),
    
    ('Reseller Dashboard', '', '', '', False),
    ('', 'Hierarchy Views', 'Display platform → reseller → tenant → agents', 12, True),
    ('', 'Reseller Onboarding UI', 'Create tenants, assign domains, logos, branding', 12, True),
    ('', 'White-Label Settings', 'Logo, color scheme, domain management', 8, True),
    ('', 'Navigation', 'Sidebar & breadcrumb navigation. Role-aware', 8, True),
    
    ('Tenant Dashboard', '', '', '', False),
    ('', 'Hierarchy Views', 'Display tenant → agents → users in tree/list views', 12, True),
    ('', 'Data Import UI', 'Upload CSV/Excel, map fields, validate data', 8, True),
    ('', 'Sync Status / Logs', 'Show import/sync status and errors', 4, True),
    ('', 'Navigation', 'Sidebar & breadcrumb navigation. Role-aware', 8, True),
    
    ('Approval & Governance Controls', '', '', '', False),
    ('', 'Approval Requests UI', 'List, filter, approve/reject buttons based on role', 12, True),
    ('', 'Approval Status Indicators', 'PENDING / APPROVED / REJECTED labels; disable unauthorized', 8, True),
    
    ('Agent Management & Lifecycle', '', '', '', False),
    ('', 'Agent CRUD UI', 'Create/edit/delete agents, templates, versioning', 12, True),
    ('', 'Deployment Controls', 'Select channels (web chat, voice, phone)', 8, True),
    
    ('LLM & Provider Abstraction', '', '', '', False),
    ('', 'Provider Selection UI', 'Display provider options per scope', 8, True),
    ('', 'Provider Status / Overrides', 'Show default vs overridden providers', 4, True),
    
    ('Knowledge Base & RAG Management', '', '', '', False),
    ('', 'KB CRUD UI', 'Upload files, link URLs, assign KBs to agents', 10, True),
    ('', 'Index / Search Integration', 'Display search results from Qdrant; role-based visibility', 8, True),
    
    ('AI Orchestration & Runtime Control', '', '', '', False),
    ('', 'Agent Runtime Control', 'Start/stop agents, show runtime status', 8, True),
    ('', 'Event Logs / Analytics', 'Display recent conversation events', 6, True),
    
    ('Voice Gateway Integration', '', '', '', False),
    ('', 'Voice Session UI', 'WebRTC client, join/leave, mute/unmute', 10, True),
    ('', 'Voice Status Indicators', 'Speaking/listening states, barge-in status', 6, True),
    
    ('Botpress', '', '', '', False),
    ('', 'Chat Widget', 'Connect with botpress to create a chat bot', 12, True),
    
    ('Usage Metering & Cost Controls', '', '', '', False),
    ('', 'Metering Dashboard', 'Token usage, voice minutes, quotas per tenant', 8, True),
    ('', 'Alerts / Thresholds', 'Show warning if limits approached; role-based visibility', 4, True),
    
    ('Subscription & Billing (Stripe)', '', '', '', False),
    ('', 'Subscription Management UI', 'View plan, upgrade/downgrade, manage payment methods', 8, True),
    ('', 'Billing History', 'Display invoices, receipts; role-based access', 8, True),
    
    ('Multilingual Support', '', '', '', False),
    ('', 'Language Selector', 'Per user/agent; integrate translation APIs', 12, True),
    ('', 'Display Translations', 'Text & chat display in user\'s language; voice labels/controls', 12, True),
    
    ('AI Builder Access & Wrapper Logic', '', '', '', False),
    ('', 'Simple Prompt Builder', 'Display button → navigate to Botpress dashboard via deep link', 12, True),
    ('', 'Visual Canvas Builder', 'Display button → navigate via SSO/deep link; approved users', 12, True),
    ('', 'Automation Workflow Builder', 'Display button → navigate via SSO/deep link; approval-gated', 12, True),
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
wb.save('/home/abdul-basit/PycharmProjects/CustomRag/CustomRag_Frontend_Detailed.xlsx')
print("✓ Excel file 'CustomRag_Frontend_Detailed.xlsx' created successfully!")
print("\n" + "="*60)
print("FRONTEND ENGINEERING ESTIMATE - REACT JS")
print("="*60)
print("Engineering: Frontend: 362 hours")
print("Polishing & Bug Fixing: 58 hours")
print("Frontend Engineering Estimates Total: 420 hours")
print("\nBreakdown by Feature:")
print("  • Auth: 14h")
print("  • Core Layout & Navigation: 10h")
print("  • Knowledge Base & RAG: 40h")
print("  • Session & History: 12h")
print("  • Common Components: 16h")
print("  • System Feedback: 6h")
print("  • System Integration: 14h")
print("  • Logs: 4h")
print("  • Profile: 12h")
print("  • Reseller Dashboard: 40h")
print("  • Tenant Dashboard: 32h")
print("  • Approval & Governance: 20h")
print("  • Agent Management: 20h")
print("  • LLM & Provider: 12h")
print("  • Knowledge Base Management: 18h")
print("  • AI Orchestration: 14h")
print("  • Voice Gateway: 16h")
print("  • Botpress: 12h")
print("  • Usage Metering: 12h")
print("  • Billing (Stripe): 16h")
print("  • Multilingual Support: 24h")
print("  • AI Builder: 36h")
print("="*60)
print("Frontend: React JS - Local Development")
