import pymupdf


#EXTRACTION

def Extraction(pdf_path:str)->str:
    doc=pymupdf.open(pdf_path) #opens a pdf
    out=open("output.txt",'wb') #cretae output.txt
    for page in doc: #iterates each page
        text=page.get_text().encode("utf-8")
        out.write(text)  #write all page content
        out.write(bytes((12,)))  #seprator after each page

    out.close()
    doc.close()

    return "Extraction completed"

print(Extraction(r"C:\Users\mansi\OneDrive\Desktop\Document-Extraction\Mansi_Yadav_Resume (1).pdf"))
with open("output.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)


