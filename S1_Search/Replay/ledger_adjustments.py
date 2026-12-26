"""Postclassification edits from publishlog.py, lines 57–76 and 79–87.
Extracted for replay. Link notes use the working bibliography at that time.
"""
import re

def apply_adjustments(rs):
    links={
    '版本 A':([836,3096],'预印本与后续出版记录相连，核查正式版本。'),
    '版本 B':([2720,2572],'预印本与后续出版记录相连，核查正式版本。'),
    '来信 C':([1846,2092],'来信与原始研究同题，不合并为两个试验。'),
    '版本 D':([3911,4046],'现稿第 260 条为 PMID 35099326。撤稿通知 PMID 35983877 指向 34797187。不可重复计数，需查出版方版本说明。'),
    '同题 E':([5153,5208],'同题且实验材料接近，核查样本与作者，不独立计数。'),
    '同题 F':([5725,5894],'同题，需核对期卷、作者和研究样本。'),
    '同题 G':([6943,6956],'同题且摘要相近，先核卷期和记录身份，仅索取一份。'),
    '同题 H':([7232,7301],'同题的鲸骨矿物研究，不能直接外推到牙科疗效。'),
    '可能同队列 I':([1914,5105],'纳米铜黏接剂。均为 36 人、216 个修复体，随访时长不同。先核对注册、地点与基线。')}
    linkmap={i:(k,v[1],','.join(rs[j-1]['pm'] for j in v[0] if j!=i)) for k,v in links.items() for i in v[0]}
    for x in rs:
     k=x['rank']
     if k in (836,2720):x.update(code='X8',reason='预印本已有相关正式出版记录。按后续报告复核，不作为独立证据。')
     if k==1846:x.update(code='X3',reason='同题来信，无摘要，不另计为原始研究。')
     if k==6845:x.update(code='X3',reason='访谈内容，未提供可独立提取的治疗比较。')
     if k in (7232,7301):x.update(code='H3',reason='天然鲸骨矿物研究。先判断检测方法能否转用，不能直接支持牙科治疗。')
     if k in (5153,5208,5725,5894,6943,6956):x.update(code='H7',reason=linkmap[k][1]+' 关联 PMID '+linkmap[k][2]+'。')
     if k==2537:x.update(code='I2',reason='犬乳牙牙髓切断术后的硬组织形成，按动物试验核查，不能按儿童试验解释。',design='动物试验')
     if k==3911:x.update(code='I3',reason='牙龈细胞增殖与纳米氧化锌。核查同题撤稿版本与当前 DOI，禁止重复计数。')
    def fix(x):
     k=x['rank']
     # Resolve topic collisions and keep route independent from subject.
     if re.search(r'non[- ]?carious cervical|adhesive in non.carious|cervical (?:lesion|restoration)|copper.containing universal adhesive',x['title'],re.I):x['area']='修复与黏接'
     if re.search(r'implant (?:stability|survival)|tapered implants|titanium implants?|dental implants?',x['title'],re.I):x['area']='种植与界面'
     if k in (805,6134,7259):x['area']='种植与界面'
     if k in (1914,5105,3994):x['area']='修复与黏接'
     if k==7259:x['endpoint']='osteocyte density'
     if k==805:x['endpoint']='primary and secondary stability'
    for x in rs:fix(x)
