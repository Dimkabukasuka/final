import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
import openpyxl
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.mime.text import MIMEText
import os

def plot_matplotlib(df, x, y, filename):
    plt.figure(figsize=(8, 5))
    plt.plot(df[x], df[y])
    plt.xlabel(x)
    plt.ylabel(y)
    plt.title(f'{y} vs {x}')
    plt.savefig(filename)
    plt.close()

def plot_seaborn(df, x, y, filename):
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x=x, y=y)
    plt.title(f'{y} vs {x}')
    plt.savefig(filename)
    plt.close()

def plot_plotly(df, x, y, filename):
    fig = px.line(df, x=x, y=y, title=f'{y} vs {x}')
    fig.write_image(filename)

def export_to_pdf(report_text, image_files, filename):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()
    story = [Paragraph(report_text, styles['Normal'])]
    for img in image_files:
        story.append(Spacer(1, 12))
        story.append(Image(img, width=400, height=300))
    doc.build(story)

def export_to_excel(df, filename):
    df.to_excel(filename, index=False)

def send_email(subject, body, to, attachments, smtp_server, smtp_port, login, password):
    msg = MIMEMultipart()
    msg['From'] = login
    msg['To'] = to
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    for file in attachments:
        with open(file, 'rb') as f:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f'attachment; filename={os.path.basename(file)}')
        msg.attach(part)
    server = smtplib.SMTP(smtp_server, smtp_port)
    server.starttls()
    server.login(login, password)
    server.sendmail(login, to, msg.as_string())
    server.quit()

# Пример использования:
if __name__ == "__main__":
    # df = pd.read_csv("data.csv")
    # plot_matplotlib(df, "x_col", "y_col", "plot.png")
    # plot_seaborn(df, "x_col", "y_col", "scatter.png")
    # plot_plotly(df, "x_col", "y_col", "plotly.png")
    # export_to_pdf("Отчёт", ["plot.png", "scatter.png"], "report.pdf")
    # export_to_excel(df, "report.xlsx")
    # send_email("Отчёт", "Смотрите вложения", "to@example.com", ["report.pdf"], "smtp.example.com", 587, "login", "password")
    pass
