import pandas as pd
from fpdf import FPDF

print("Program started...")

# Step 1: Read data
file_path = r"C:\Users\ruchi\Desktop\New folder\Example.csv"
df = pd.read_csv(file_path)

# Step 2: Analyze data
total_students = len(df)
average_marks = df["Marks"].mean()
highest_marks = df["Marks"].max()
lowest_marks = df["Marks"].min()

dept_summary = df.groupby("Department")["Marks"].mean()

# Step 3: Create PDF
pdf = FPDF()
pdf.add_page()

pdf.set_font("Arial", style="B", size=16)
pdf.cell(200, 10, "Automated Report", ln=True, align='C')

pdf.ln(10)

pdf.set_font("Arial", size=12)
pdf.cell(200, 10, f"Total Students: {total_students}", ln=True)
pdf.cell(200, 10, f"Average Marks: {average_marks:.2f}", ln=True)
pdf.cell(200, 10, f"Highest Marks: {highest_marks}", ln=True)
pdf.cell(200, 10, f"Lowest Marks: {lowest_marks}", ln=True)

pdf.ln(10)

pdf.set_font("Arial", style="B", size=14)
pdf.cell(200, 10, "Department-wise Average Marks", ln=True)

pdf.set_font("Arial", size=12)
for dept, marks in dept_summary.items():
    pdf.cell(200, 10, f"{dept}: {marks:.2f}", ln=True)

pdf.ln(10)

pdf.set_font("Arial", style="B", size=12)
pdf.cell(60, 10, "Name", border=1)
pdf.cell(40, 10, "Marks", border=1)
pdf.cell(60, 10, "Department", border=1)
pdf.ln()

pdf.set_font("Arial", size=12)
for index, row in df.iterrows():
    pdf.cell(60, 10, str(row["Name"]), border=1)
    pdf.cell(40, 10, str(row["Marks"]), border=1)
    pdf.cell(60, 10, str(row["Department"]), border=1)
    pdf.ln()

pdf.output("report.pdf")

print("✅ Report generated successfully!")