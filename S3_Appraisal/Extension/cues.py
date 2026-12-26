"""Article search patterns. Cues guide review and cannot establish eligibility."""
import re
g=re.compile(r'\bmicro[- ]?(?:powder|filled|filler|particle|crystal|silica|zirconia|size|grain|grade|hydroxy|HA\b|TiO)|micro.{0,24}(?:and|vs|versus|or|/).{0,10}nano|nano.{0,24}(?:and|vs|versus|or|/).{0,10}micro|\b(?:coarse|larger particles|different (?:particle )?sizes|micron[- ]sized|micromet[re]{2}[- ]sized)\b',re.I)
me=re.compile(r'(?:tensile|shear|flexur\w*|bend\w*|bond|fracture|compressi\w*|biaxial|failure|rupture|breaking|push.out).{0,14}(?:strength|stress|resistance|load)|wear (?:test|loss|depth|resistance|rate)|abrasive wear|\b[μµ]?TBS\b|\b(?:SBS|DTS|FS|UCS|MPa)\b',re.I)
clin=re.compile(r'(?:(?:silver diam[m]?ine|SDF\b|diamine fluoride|caries arrest|arrest.{0,12}lesions)|implant stability|resonance frequency analysis|\bISQ\b|implant survival)',re.I)

def flags(segments):
    texts = list(segments)
    return [any(p.search(s) for s in texts) for p in (g, me, clin)]
