from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from reportlab.pdfgen import canvas
import os


def convert(svg_file, pdf_file):
    # 载入SVG文件
    drawing = svg2rlg(svg_file)
    # 获取SVG的尺寸
    width = drawing.width
    height = drawing.height
    # 创建PDF文件
    c = canvas.Canvas(pdf_file, pagesize=(width, height))
    # 将SVG绘制到PDF中
    renderPDF.draw(drawing, c, 0, 0)
    c.save()


if __name__ == '__main__':
    name = 'Fig/'
    for file in os.listdir(name):
        convert(name + file, name + file.replace('svg', 'pdf'))
