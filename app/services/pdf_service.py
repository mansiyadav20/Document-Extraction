# 1.Open PDF	-  Load the uploaded PDF using PyMuPDF.
# 2. Validate PDF - Check whether the file can be opened as a valid PDF.
# 3. Count pages -	Find the total number of pages.
# 4. Access pages - Read and process individual pages.
# 5. Convert pages to images - Render each PDF page into PNG/JPEG using get_pixmap().
# 6. Multi-page support

import pymupdf

#open
def open(pdf_path:str)->str:
    doc=pymupdf.open(pdf_path)
    return doc

#validate
def validate_pdf(pdf_path: str) -> bool:
    try:
        doc = pymupdf.open(pdf_path)
        is_valid = doc.is_pdf
        doc.close()
        return is_valid

    except Exception:
        return False
    
#count
def count_pages(doc):
    return doc.page_count

#single page
def get_page(doc, page_number: int):
    if page_number < 0 or page_number >= doc.page_count:
        raise ValueError("Invalid page number")

    return doc[page_number]

#scanned
def convert_to_image(doc,page_number:int,output_path:str):
    page=get_page(doc,page_number)
    pix=page.get_pixmap()

    pix.save(output_path)
    return output_path

def convert_all_pages_to_images(doc):
    image_paths = []

    for page_number in range(doc.page_count):
        page = doc[page_number]

        pix = page.get_pixmap()

        image_path = f"page_{page_number + 1}.png"
        pix.save(image_path)

        image_paths.append(image_path)

    return image_paths



pdf=open(r"C:\Users\mansi\OneDrive\Desktop\Document-Extraction\app\services\Mansi_Yadav_Resume (1).pdf")
image_path=convert_to_image(pdf,0,"page1.png")

print("image save at",image_path)

pdf.close()