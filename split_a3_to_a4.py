from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

input_path = "your_a3_document.pdf"
output_path = "split_a4.pdf"

reader = PdfReader(input_path)
page = reader.pages[0]

width = float(page.mediabox.width)
height = float(page.mediabox.height)
mid = width / 2

# Left half
reader1 = PdfReader(input_path)
left_page = reader1.pages[0]
left_page.mediabox = RectangleObject([0, 0, mid, height])

# Right half
reader2 = PdfReader(input_path)
right_page = reader2.pages[0]
right_page.mediabox = RectangleObject([mid, 0, width, height])

# Combine into one PDF
writer = PdfWriter()
writer.add_page(left_page)
writer.add_page(right_page)

with open(output_path, "wb") as f:
    writer.write(f)

print("Done! Output saved to", output_path)
