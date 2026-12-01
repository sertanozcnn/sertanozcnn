"""Convert SVG labels to real Schibsted Grotesk outlines at build time."""
from functools import lru_cache
from pathlib import Path
import xml.etree.ElementTree as ET
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT = Path(__file__).resolve().parents[1] / 'assets/fonts/SchibstedGrotesk.ttf'
NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)

@lru_cache(maxsize=8)
def font_at(weight):
    return instantiateVariableFont(TTFont(FONT), {'wght': weight})

def outline_svg(source):
    root = ET.fromstring(source)
    for node in root.iter(f'{{{NS}}}text'):
        value = ''.join(node.itertext())
        font = font_at(int(node.get('font-weight', '400')))
        glyphs = font.getGlyphSet()
        cmap = font.getBestCmap()
        size = float(node.get('font-size', '20'))
        scale = size / font['head'].unitsPerEm
        spacing = float(node.get('letter-spacing', '2' if node.get('class') == 'mono' else '0'))
        names = [cmap[ord(char)] for char in value]
        width = sum(font['hmtx'][name][0] * scale for name in names) + max(0,len(names)-1)*spacing
        x, y = float(node.get('x','0')), float(node.get('y','0'))
        if node.get('text-anchor') == 'middle': x -= width/2
        elif node.get('text-anchor') == 'end': x -= width
        paths = []
        for name in names:
            pen = SVGPathPen(glyphs, ntos=lambda n: format(n,'.3f').rstrip('0').rstrip('.') if n else '0')
            glyphs[name].draw(TransformPen(pen, (scale,0,0,-scale,x,y)))
            paths.append(pen.getCommands())
            x += font['hmtx'][name][0] * scale + spacing
        fill = node.get('fill', '#f4f0e9')
        node.clear()
        node.tag = f'{{{NS}}}path'
        node.set('d', ''.join(paths))
        node.set('fill', fill)
        node.set('aria-label', value)
    return ET.tostring(root, encoding='unicode') + '\n'
