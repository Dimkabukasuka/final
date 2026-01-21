import PyPDF2

pdf_path = "c:/Users/ASUS/Desktop/итоговый/final/report.pdf"

with open(pdf_path, "rb") as f:
    reader = PyPDF2.PdfReader(f)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"

with open("c:/Users/ASUS/Desktop/итоговый/final/report_text.txt", "w", encoding="utf-8") as out:
    out.write(text)

print("Текст отчёта сохранён в report_text.txt")
