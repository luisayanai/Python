# watermark exercise

import pypdf

template = pypdf.PdfReader(open('mergedPdf.pdf', 'rb'))
watermark = pypdf.PdfReader(open('wtr.pdf', 'rb'))
output = pypdf.PdfWriter()

for i in range(template.get_num_pages()):
    page = template.get_page(i)
    page.merge_page(watermark.get_page(0))
    output.add_page(page)

    with open('watermarked_output.pdf', 'wb') as file:
        output.write(file)
