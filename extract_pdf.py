import fitz
def extract_text_from_pdf(pdf_path):
    doc=fitz.open(pdf_path)
    text=""
    for page in doc:
        if page.get_text()=="----------------------------------":
            continue
        else: text+=page.get_text().upper()
    doc.close()
    return text
if __name__=="__main__":
    manual="F:\RAG\industrial-copilot\s71200_system_manual_en-US_en-US.pdf"
    content=extract_text_from_pdf(manual)
    print(content[100:200])
 