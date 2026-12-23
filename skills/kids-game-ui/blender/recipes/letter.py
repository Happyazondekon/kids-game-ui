"""python3 blender/render_asset.py blender/recipes/letter.py --set CHAR=A COLOR=#EF4444 --name letter_a"""
from bubble_studio import letter
VIEW='icon'
CHAR,COLOR='A','#1C86F0'
def build():
    return letter(CHAR,COLOR)
