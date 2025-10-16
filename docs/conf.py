import os
import sys
from datetime import date

sys.path.insert(0, os.path.abspath('..'))



# -- Project information -----------------------------------------------------
project = 'WebMind'
author = 'Vatsal Varshney'

release = '5.1.1'


# -- General configuration ---------------------------------------------------

html_theme = "sphinx_rtd_theme"

templates_path = ['_templates']

exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

autodoc_member_order = 'bysource'