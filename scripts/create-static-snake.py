"""Preserve upstream contribution colors while disabling motion in static variants."""
from pathlib import Path
import xml.etree.ElementTree as ET

NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
for name in ('github-snake', 'github-snake-dark'):
    source = Path('dist') / f'{name}.svg'
    root = ET.fromstring(source.read_text())
    for parent in root.iter():
        for child in list(parent):
            if child.tag.split('}')[-1] in ('animate', 'animateTransform', 'animateMotion', 'set'):
                parent.remove(child)
    override = ET.SubElement(root, f'{{{NS}}}style')
    override.text = '*{animation:none!important;transition:none!important}'
    (source.parent / f'{name}-static.svg').write_text(ET.tostring(root, encoding='unicode'))
print('Generated static light and dark contribution artwork.')
