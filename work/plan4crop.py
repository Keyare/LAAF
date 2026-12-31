"""Extract the working drawing rectangle of sheet 4 as vectors, once per design revision."""
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import RectangleObject
from pathlib import Path
folder=Path(__file__).resolve().parent
page=PdfReader(next((folder/'plans').glob('*Pg 4*'))).pages[0]
s=float(page.mediabox.width)/1650
assert abs(float(page.mediabox.height)-1100*s)<.01
page.cropbox=RectangleObject([277*s,(1100-524)*s,1397*s,950*s])
dst=PdfWriter()
out=dst.add_blank_page(1224,792)
out.merge_transformed_page(page,Transformation().scale(1/s).translate(52-277,665-950))
out.compress_content_streams()
dst.write(folder/'plan4-detail.pdf')
