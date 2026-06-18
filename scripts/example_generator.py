#!/usr/bin/env python3
"""
Example: Generate a draw.io architecture diagram programmatically,
then convert to Visio-compatible SVG.

Usage:
    python example_generator.py
    # Creates architecture.drawio and architecture.svg
    python drawio_to_svg.py architecture.drawio output.svg
"""

import xml.etree.ElementTree as ET

# ── Helpers ──
def geom(x, y, w, h):
    g = ET.Element("mxGeometry")
    g.set("x", str(x)); g.set("y", str(y))
    g.set("width", str(w)); g.set("height", str(h))
    g.set("as", "geometry")
    return g

def pt(x, y):
    p = ET.Element("mxPoint")
    p.set("x", str(x)); p.set("y", str(y))
    return p

def nid(counter):
    counter[0] += 1
    return str(counter[0])

# ── Document Setup ──
root = ET.Element("mxfile")
diag = ET.SubElement(root, "diagram", {"id": "example", "name": "Architecture"})
graph = ET.SubElement(diag, "mxGraphModel", {
    "dx": "800", "dy": "600", "grid": "1", "gridSize": "10",
    "page": "1", "pageWidth": "1100", "pageHeight": "750",
    "background": "#FFFFFF"
})
mx_root = ET.SubElement(graph, "root")
ET.SubElement(mx_root, "mxCell", {"id": "0"})
ET.SubElement(mx_root, "mxCell", {"id": "1", "parent": "0"})

cnt = [100]
BR = "\n"

# ── Add your shapes here ──

# Example: Layer background
ET.SubElement(mx_root, "mxCell", {
    "id": nid(cnt), "parent": "1", "vertex": "1",
    "value": "第一层级：控制器层",
    "style": "rounded=1;whiteSpace=wrap;html=1;fillColor=#E8F4FC;strokeColor=#90C8E8;strokeWidth=2;fontSize=14;fontStyle=1"
}).append(geom(30, 80, 1040, 140))

# Example: Device box
ET.SubElement(mx_root, "mxCell", {
    "id": nid(cnt), "parent": "1", "vertex": "1",
    "value": f"设备名称{BR}描述信息",
    "style": "rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#90C8E8;strokeWidth=1.5;fontSize=11;fontStyle=1"
}).append(geom(50, 100, 240, 100))

# Example: Connection line with label
ET.SubElement(mx_root, "mxCell", {
    "id": nid(cnt), "parent": "1", "edge": "1",
    "value": "协议/连接说明",
    "style": "endArrow=block;html=1;strokeColor=#2E8B57;strokeWidth=2;fontSize=9;fontColor=#2E8B57"
}).append(ET.fromstring(
    f'<mxGeometry relative="1" as="geometry">'
    f'<mxPoint x="170" y="220" as="sourcePoint"/>'
    f'<mxPoint x="170" y="260" as="targetPoint"/>'
    f'</mxGeometry>'
))

# ── Write to file ──
xml_str = ET.tostring(root, encoding="unicode").replace("ns0:", "").replace("ns1:", "")
with open("architecture.drawio", "w", encoding="utf-8") as f:
    f.write(xml_str)
print("Created: architecture.drawio")
