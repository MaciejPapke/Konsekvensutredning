# Import all analysis functions
from .arealbruk_og_mobilitet import arealbruk_og_mobilitet
from .beredskaps_og_ulykkesrisiko import beredskaps_og_ulykkesrisiko
from .drikkevann import drikkevann
from .forurensning import forurensning
from .friluftsliv import friluftsliv
from .kulturminner import kulturminner
from .landbruk import landbruk
from .landskap import landskap
from .mineralressurser import mineralressurser
from .naturmangfold import naturmangfold
from .oppvekstsvilkar_og_aktiviteter import oppvekstsvilkar_og_aktiviteter
from .sosial_infrastruktur import sosial_infrastruktur
from .støy_og_luftforurensing import støy_og_luftforurensing
from .teknisk_infrastruktur import teknisk_infrastruktur
from .vann_og_vassdrag import vann_og_vassdrag


def run_analyses(state: dict):
  print("Running all analyses...")
  
  # List of all analysis functions
  analyses = [
    ("Arealbruk og mobilitet", arealbruk_og_mobilitet),
    ("Beredskaps og ulykkesrisiko", beredskaps_og_ulykkesrisiko),
    ("Drikkevann", drikkevann),
    ("Forurensning", forurensning),
    ("Friluftsliv", friluftsliv),
    ("Kulturminner", kulturminner),
    ("Landbruk", landbruk),
    ("Landskap", landskap),
    ("Mineralressurser", mineralressurser),
    ("Naturmangfold", naturmangfold),
    ("Oppvekstsvilkår og aktiviteter", oppvekstsvilkar_og_aktiviteter),
    ("Sosial infrastruktur", sosial_infrastruktur),
    ("Støy og luftforurensing", støy_og_luftforurensing),
    ("Teknisk infrastruktur", teknisk_infrastruktur),
    ("Vann og vassdrag", vann_og_vassdrag)
  ]
  
  results = {}
  
  # Run each analysis
  for name, analysis_func in analyses:
    print(f"Running {name}...")
    try:
      result = analysis_func(state)
      results[name] = result
      print(f"✓ {name} completed")
    except Exception as e:
      print(f"✗ {name} failed: {str(e)}")
      results[name] = None
  
  print(f"\nCompleted {len([r for r in results.values() if r is not None])} out of {len(analyses)} analyses")
  return results
