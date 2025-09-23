import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from word import word_utils
from datetime import datetime
from constants import OUTPUT_DIR, OUTPUT_FILE_NAME_POSTFIX

def create_filled_word_file(state):
  doc = word_utils.create_document()
  for innspill_nummer, innspill_data in state.items():
    # Get the first innspill data
    innspill_data = state.get(innspill_nummer, {})
    oversikt = innspill_data.get("Oversikt", {})
    # Create heading with journalpostnummer and gårds- og bruksnr
    journalpostnummer = oversikt.get("journalpostnummer", "JPxx")
    gards_bruksnr = oversikt.get("gårds- og bruksnr", "xx/xx")
    heading = f"Innspill {innspill_nummer} - {journalpostnummer}, gårds- og bruksnr. {gards_bruksnr}"
    word_utils.add_heading(doc, heading, 2)
    # Add tables
    word_utils.add_forste_tabell(doc, innspill_data.get("Første tabell", {}))
    # Add newline between tables
    doc.add_paragraph()
    word_utils.add_hoved_tabell(doc, innspill_data.get("Hoved tabell", {}))
  # Save document
  today = datetime.today().strftime('%Y-%m-%d')
  word_utils.save_document(doc, f"{OUTPUT_DIR}{today}{OUTPUT_FILE_NAME_POSTFIX}")