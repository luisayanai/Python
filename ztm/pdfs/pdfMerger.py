import pypdf
from sys import argv

files = argv[1:] # gets all arguments from index 1 to the last

merger = pypdf.PdfWriter()
for pdf in files:
    merger.append(pdf)  

merger.write("mergedPdf.pdf")
merger.close()