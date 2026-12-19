from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT = Path(__file__).resolve().parent.parent / "agile" / "ProjectRobot2_Agile.xlsx"

wb = Workbook()

HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(bold=True, color="FFFFFF")
TITLE_FONT = Font(bold=True, size=14)
BLOCK_FILL = PatternFill("solid", fgColor="D9E2F3")
THIN = Side(style="thin", color="B7B7B7")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def style_header(ws, row, first_col, last_col):
    for col in range(first_col, last_col + 1):
        cell = ws.cell(row=row, column=col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER
    ws.row_dimensions[row].height = 28


def style_block(ws, first_row, last_row, first_col, last_col):
    for row in ws.iter_rows(min_row=first_row, max_row=last_row, min_col=first_col, max_col=last_col):
        for cell in row:
            cell.border = BORDER
            cell.alignment = Alignment(vertical="top", wrap_text=True)


# ---------------------------------------------------------------- Summary
ws = wb.active
ws.title = "Summary"
ws["A1"] = "Project Robot2 - Agile Project Management"
ws["A1"].font = TITLE_FONT

summary = [
    ("Project", "Using Agile with micro:bit Robot - Face Recognition"),
    ("Course", "Project Semester 5 (IoT)"),
    ("Agile framework", "Scrum"),
    ("Sprint length", "3 days per sprint"),
    ("Roles", "Product Owner, Scrum Master, Developer"),
    ("Branches", "product-owner, scrum-master, developer (merged into main)"),
    ("Total story points", 45),
]
row = 3
for label, value in summary:
    ws.cell(row=row, column=1, value=label).font = Font(bold=True)
    ws.cell(row=row, column=2, value=value)
    row += 1

ws["A11"] = "Sprint overview"
ws["A11"].font = Font(bold=True, size=12)
headers = ["Sprint", "Time-box", "Sprint goal", "Selected stories", "Planned points", "Completed points", "Status"]
for i, h in enumerate(headers, start=1):
    ws.cell(row=12, column=i, value=h)
style_header(ws, 12, 1, len(headers))

sprints = [
    (1, "Days 1-3", "Build the robot platform, LED number display, movement and Agile setup", "US-01, US-02, US-03, US-08", 14, 14, "Done"),
    (2, "Days 4-6", "Recognise three faces on the K210 and send the face ID to the micro:bit", "US-04, US-05, US-07", 16, 16, "Done"),
    (3, "Days 7-9", "Add face-feature hashing, complete integration and prepare delivery artefacts", "US-06, US-09, US-10", 15, 10, "In progress"),
]
for r, values in enumerate(sprints, start=13):
    for c, value in enumerate(values, start=1):
        ws.cell(row=r, column=c, value=value)
style_block(ws, 13, 15, 1, len(headers))
ws.column_dimensions["A"].width = 20
ws.column_dimensions["B"].width = 22
ws.column_dimensions["C"].width = 62
ws.column_dimensions["D"].width = 36
ws.column_dimensions["E"].width = 15
ws.column_dimensions["F"].width = 17
ws.column_dimensions["G"].width = 12

# ---------------------------------------------------------------- Backlog
ws = wb.create_sheet("Backlog")
headers = ["ID", "Epic", "User story", "Acceptance criteria", "Priority", "Estimate", "Sprint"]
for i, h in enumerate(headers, start=1):
    ws.cell(row=1, column=i, value=h)
style_header(ws, 1, 1, len(headers))

stories = [
    ("US-01", "Robot platform", "As a developer, I want to assemble the micro:bit and Tinybit car so that the robot can run a Python program.", "The micro:bit is mounted on the Tinybit board; the car powers on; a program runs.", "High", 3, 1),
    ("US-02", "LED display", "As a user, I want the LED matrix to show 1, 2 and 3 so that face identities are visible.", "The LED matrix displays 1, 2 and 3 on demand.", "High", 3, 1),
    ("US-03", "Robot movement", "As a developer, I want the car to move and stop so that the robot can be demonstrated.", "Button A drives forward for about 0.8 s and stops; button B stops the car.", "High", 5, 1),
    ("US-04", "Face recognition", "As a developer, I want the K210 to detect and recognise up to three faces with pretrained models.", "The three models load; the camera detects a face; the LCD shows a face rectangle.", "High", 8, 2),
    ("US-05", "Face mapping", "As a user, I want each recognised face to map to a number so that the correct number is displayed.", "Face IDs 01/02/03 are sent to the micro:bit and shown as 1/2/3.", "High", 5, 2),
    ("US-06", "Face data protection", "As a privacy-conscious user, I want face features hashed so that raw images are not stored.", "A SHA-256 digest is produced for enrolled/matched features and written to /sd/face_hashes.txt; no raw images are saved.", "High", 5, 3),
    ("US-07", "UART link", "As a developer, I want the K210 to send face results over UART so that the micro:bit can display them.", "Frames $08Y01#, $08Y02#, $08Y03#, $08N-1# and $08N-2# are received by the micro:bit.", "High", 3, 2),
    ("US-08", "Agile process", "As a team member, I want sprint plans, user stories and a burndown chart so that the Agile process can be evidenced.", "Three sprints are time-boxed; backlog, sprint plan and burndown data are in the Excel workbook.", "Medium", 3, 1),
    ("US-09", "Integration", "As a user, I want the complete face-recognition robot to work so that the project can be demonstrated in a video.", "Recognised faces show 1/2/3; an unknown face shows NO; the car can move.", "High", 5, 3),
    ("US-10", "Documentation", "As a team member, I want a technical report, presentation and video so that the project can be submitted.", "The report has the required sections, screenshots and source-code links; the Bilibili video is linked.", "Medium", 5, 3),
]
for r, values in enumerate(stories, start=2):
    for c, value in enumerate(values, start=1):
        ws.cell(row=r, column=c, value=value)
style_block(ws, 2, 1 + len(stories), 1, len(headers))
ws.freeze_panes = "A2"
ws.auto_filter.ref = "A1:G11"
for col, width in zip("ABCDEFG", [10, 22, 70, 80, 12, 12, 10]):
    ws.column_dimensions[col].width = width

# ---------------------------------------------------------------- Sprint Plan
ws = wb.create_sheet("Sprint Plan")
headers = ["Sprint", "Time-box", "Sprint goal", "Selected stories", "Key tasks", "Definition of Done"]
for i, h in enumerate(headers, start=1):
    ws.cell(row=1, column=i, value=h)
style_header(ws, 1, 1, len(headers))
plan_rows = [
    (1, "Days 1-3", "Working robot platform, LED numbers and movement", "US-01, US-02, US-03, US-08",
     "Set up repo and branches; assemble robot; flash Tinybit firmware; test LED 1/2/3; test A/B motor control; create Agile workbook",
     "Car powers on; LED shows 1/2/3; car moves and stops; sprint artefacts committed"),
    (2, "Days 4-6", "Three-face recognition and UART display", "US-04, US-05, US-07",
     "Verify SD models; load three models; implement detection/landmark/feature extraction; BOOT enrolment; UART frames; micro:bit parser",
     "Three faces enrolled; recognised faces show 1/2/3; unknown face shows NO"),
    (3, "Days 7-9", "Hashing, integration and delivery", "US-06, US-09, US-10",
     "SHA-256 feature hashing; hash log; integration test; video; presentation; reports; merge branches",
     "End-to-end demo works; hash log exists; video and report prepared; branches merged and kept"),
]
for r, values in enumerate(plan_rows, start=2):
    for c, value in enumerate(values, start=1):
        ws.cell(row=r, column=c, value=value)
style_block(ws, 2, 4, 1, len(headers))
for col, width in zip("ABCDEF", [10, 14, 42, 28, 80, 60]):
    ws.column_dimensions[col].width = width

# ---------------------------------------------------------------- Burndown
ws = wb.create_sheet("Burndown")
ws["A1"] = "Sprint Burndown Charts"
ws["A1"].font = TITLE_FONT

burndown = [
    ("Sprint 1 Burndown", [14, 10, 6, 0], [14, 9, 5, 0]),
    ("Sprint 2 Burndown", [16, 12, 6, 0], [16, 11, 5, 0]),
    ("Sprint 3 Burndown", [15, 11, 5, 5], [15, 10, 5, 0]),
]
start_row = 3
for title, actual, planned in burndown:
    ws.cell(row=start_row, column=1, value=title).font = Font(bold=True, size=12)
    ws.cell(row=start_row, column=1).fill = BLOCK_FILL
    ws.cell(row=start_row + 1, column=1, value="Day")
    ws.cell(row=start_row + 1, column=2, value="Planned remaining")
    ws.cell(row=start_row + 1, column=3, value="Actual remaining")
    style_header(ws, start_row + 1, 1, 3)
    for day in range(4):
        r = start_row + 2 + day
        ws.cell(row=r, column=1, value=day)
        ws.cell(row=r, column=2, value=planned[day])
        ws.cell(row=r, column=3, value=actual[day])
    style_block(ws, start_row + 2, start_row + 5, 1, 3)

    chart = LineChart()
    chart.title = title
    chart.y_axis.title = "Story points remaining"
    chart.x_axis.title = "Day"
    chart.height = 7
    chart.width = 13
    data = Reference(ws, min_col=2, max_col=3, min_row=start_row + 1, max_row=start_row + 5)
    cats = Reference(ws, min_col=1, min_row=start_row + 2, max_row=start_row + 5)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    ws.add_chart(chart, "F%d" % start_row)
    start_row += 10

for col, width in zip("ABC", [12, 20, 20]):
    ws.column_dimensions[col].width = width

# ---------------------------------------------------------------- Agile Process
ws = wb.create_sheet("Agile Process")
headers = ["Agile concept", "How it is applied in this project"]
for i, h in enumerate(headers, start=1):
    ws.cell(row=1, column=i, value=h)
style_header(ws, 1, 1, 2)
concepts = [
    ("Iteration and incremental development", "Three three-day sprints; each sprint produces a working increment (platform, vision, protection/delivery)."),
    ("Collaboration", "The student acts as Product Owner, Scrum Master and Developer, using one branch per role and merging the work into main."),
    ("Feedback", "Sprint reviews test the robot after each increment; the retrospective records problems and improvements."),
    ("Prioritisation", "The product backlog is ordered by value: a working recognition loop first, then hashing and documentation."),
    ("Time-boxing", "Each sprint is fixed at three days; unfinished stories return to the backlog."),
]
for r, values in enumerate(concepts, start=2):
    for c, value in enumerate(values, start=1):
        ws.cell(row=r, column=c, value=value)
style_block(ws, 2, 1 + len(concepts), 1, 2)
ws.column_dimensions["A"].width = 38
ws.column_dimensions["B"].width = 100

# ---------------------------------------------------------------- Git Roles
ws = wb.create_sheet("Git Roles")
headers = ["Role", "Branch", "Main contribution", "Merge into main", "Branch kept"]
for i, h in enumerate(headers, start=1):
    ws.cell(row=1, column=i, value=h)
style_header(ws, 1, 1, len(headers))
roles = [
    ("Product Owner", "product-owner", "Product backlog, user stories, acceptance criteria", "Yes", "Yes"),
    ("Scrum Master", "scrum-master", "Sprint plan, burndown data, retrospective", "Yes", "Yes"),
    ("Developer", "developer", "K210 and micro:bit source code and integration", "Yes", "Yes"),
]
for r, values in enumerate(roles, start=2):
    for c, value in enumerate(values, start=1):
        ws.cell(row=r, column=c, value=value)
style_block(ws, 2, 4, 1, len(headers))
for col, width in zip("ABCDE", [18, 18, 60, 18, 14]):
    ws.column_dimensions[col].width = width

wb.save(OUT)
print("Wrote", OUT)
