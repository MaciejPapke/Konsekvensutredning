from docx import Document
from docx.shared import Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.shared import OxmlElement, qn
from docx.enum.dml import MSO_THEME_COLOR
from docx.oxml.ns import nsdecls
from docx.oxml import parse_xml
import os
from datetime import datetime


def create_document():
  """Create a new Word document."""
  return Document()


def add_title(doc, title, level=1):
  """Add a title to the document."""
  heading = doc.add_heading(title, level)
  return heading


def add_paragraph(doc, text, style=None):
  """Add a paragraph to the document."""
  para = doc.add_paragraph(text)
  if style:
    para.style = style
  return para


def add_heading(doc, text, level=1):
  """Add a heading to the document."""
  return doc.add_heading(text, level)


def set_cell_background_color(cell, color_rgb):
  """Set the background color of a table cell."""
  shading_elm = parse_xml(r'<w:shd {} w:fill="{}"/>'.format(nsdecls('w'), color_rgb))
  cell._tc.get_or_add_tcPr().append(shading_elm)


def add_forste_tabell(doc, table_dict):
  """
  Add the first table (Første tabell) with 2 columns.
  
  Args:
    doc: Word document object
    table_dict: Dictionary with key-value pairs from state["1"]["Første tabell"]
  
  Returns:
    Table object
  """
  if not table_dict:
    return None
  # Create table with 2 columns
  table = doc.add_table(rows=len(table_dict), cols=2)
  table.style = 'Table Grid'
  # Add data as key-value pairs
  for i, (key, value) in enumerate(table_dict.items()):
    table.cell(i, 0).text = str(key)
    table.cell(i, 1).text = str(value) if value else ""
    # Make keys bold
    for paragraph in table.cell(i, 0).paragraphs:
      for run in paragraph.runs:
        run.bold = True
  return table


def add_hoved_tabell(doc, table_dict):
  """
  Add the main table (Hoved tabell) with 3 columns and merged header.
  
  Args:
    doc: Word document object
    table_dict: Dictionary from state["1"]["Hoved tabell"] with nested structure
  
  Returns:
    Table object
  """
  if not table_dict:
    return None
  # Create table: 1 header row + 1 column header row + data rows
  num_rows = 1 + 1 + len(table_dict)  # merged header + column headers + data
  table = doc.add_table(rows=num_rows, cols=3)
  table.style = 'Table Grid'
  current_row = 0
  # Add merged header row "Konsekvensvurdering"
  first_row = table.rows[current_row]
  first_cell = first_row.cells[0]
  # Merge all cells in the first row
  first_cell.merge(first_row.cells[2])
  first_cell.text = "Konsekvensvurdering"
  # Make header bold and center it
  for paragraph in first_cell.paragraphs:
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in paragraph.runs:
      run.bold = True
  # Set background color to Mørk blå, Tekst 2, lysere 75% (RGB: 70, 130, 180)
  set_cell_background_color(first_cell, "4682B4")
  current_row += 1
  # Add column headers
  col_row = table.rows[current_row]
  headers = ["Tema", "Konsekvenser", "Vurdering"]
  for i, header in enumerate(headers):
    col_row.cells[i].text = header
    # Make column headers not bold and set background color to Mørk blå, Tekst 2, lysere 90% (RGB: 135, 180, 220)
    for paragraph in col_row.cells[i].paragraphs:
      for run in paragraph.runs:
        run.bold = False
    set_cell_background_color(col_row.cells[i], "87B4DC")
  current_row += 1
  # Add data rows
  for key, value_dict in table_dict.items():
    data_row = table.rows[current_row]
    data_row.cells[0].text = str(key)  # Tema
    # Extract Konsekvenser and Vurdering from nested dict
    konsekvenser = value_dict.get("Konsekvenser", "")
    vurdering = value_dict.get("Vurdering", "")
    data_row.cells[1].text = str(konsekvenser) if konsekvenser else "Ikke vurdert"
    data_row.cells[2].text = str(vurdering) if vurdering else "Ikke vurdert"
    # Make Tema column bold
    for paragraph in data_row.cells[0].paragraphs:
      for run in paragraph.runs:
        run.bold = True
    current_row += 1
  return table




def add_page_break(doc):
  """Add a page break to the document."""
  doc.add_page_break()


def format_text(paragraph, bold=False, italic=False, underline=False, 
                font_size=None, font_name=None):
  """Format text in a paragraph."""
  for run in paragraph.runs:
    run.bold = bold
    run.italic = italic
    run.underline = underline
    if font_size:
      run.font.size = Pt(font_size)
    if font_name:
      run.font.name = font_name


def save_document(doc, filename):
  """Save the document to a file. The path is used as given (see constants.OUTPUT_DIR)."""
  if not filename.endswith('.docx'):
    filename += '.docx'
  # Create the output directory if it doesn't exist
  output_dir = os.path.dirname(filename)
  if output_dir and not os.path.exists(output_dir):
    os.makedirs(output_dir)
  doc.save(filename)
  return filename


def add_picture(doc, image_path, width=None, height=None, alignment='left'):
  if not os.path.exists(image_path):
    raise FileNotFoundError(f"Image file not found: {image_path}")
  # Add paragraph for the picture
  paragraph = doc.add_paragraph()
  # Set alignment
  if alignment == 'center':
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
  elif alignment == 'right':
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
  else:
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
  # Add the picture
  run = paragraph.runs[0] if paragraph.runs else paragraph.add_run()
  picture = run.add_picture(image_path)
  # Resize if dimensions provided
  if width and height:
    picture.width = Inches(width)
    picture.height = Inches(height)
  elif width:
    picture.width = Inches(width)
    # Maintain aspect ratio
    aspect_ratio = picture.height / picture.width
    picture.height = Inches(width * aspect_ratio)
  elif height:
    picture.height = Inches(height)
    # Maintain aspect ratio
    aspect_ratio = picture.width / picture.height
    picture.width = Inches(height * aspect_ratio)
  return paragraph