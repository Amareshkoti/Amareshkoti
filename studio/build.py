"""Redraw every image in ../assets. Needs: pip install uharfbuzz numpy. Fonts download on first run."""
import awakening
import city
import mind
import opening

for scene in (opening, awakening, mind, city):
    scene.build()
