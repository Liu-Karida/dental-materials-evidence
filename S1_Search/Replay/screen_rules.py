"""Dated title/abstract screen, English reason code + Chinese author notes.
Pure local classification. Inputs are PubMed titles, abstracts, indexing and notice metadata.
Access and prior citation do not determine topic fit. No full-text inclusion is inferred.
"""
import re
def rg(s):return re.compile(s,re.I)
def match(rx,t):
 v=rx.search(t)
 return v.group().strip() if v else ''
def normal(t):
 return re.sub(r'\s+',' ',re.sub('[‐‑‒–—−]','-',t)).strip()
topics=[
('种植与界面',r'\b(?:dental implants?|oral implants?|endosseous implants?|peri[- ]?implant\w*|implant[- ](?:abutment|stability|surfaces?|osseointegration|failure)|osseointegrat\w*|abutments?|implantology|implant dentistry|implant site\w*|implant placement)\b'),
('牙周与牙周再生',r'\b(?:periodont\w*|gingiv\w*|subgingival|supragingival|intrabony|attachment loss|guided tissue regeneration|Porphyromonas gingivalis|P\. gingivalis)\b'),
('牙髓与根管',r'\b(?:endodont\w*|root[- ]canal\w*|periapical|apical periodont\w*|pulpotom\w*|dental pulp\w*|pulp capping|pulpal|pulp tissue|pulp regeneration|intracanal|pulpectom\w*|pulp stem|odontoblast\w*|gutta[- ]?percha|dentin[- ]pulp|irreversible pulpitis|root dentin\w*)\b'),
('防龋与再矿化',r'\b(?:dental caries|anti[- ]?caries|carie\w*|cariogen\w*|carious|reminerali[zs]\w*|deminerali[zs]\w*|enamel|hypersensitiv\w*|dentifrice\w*|toothpastes?|dental erosion|white spot lesions?|tooth sensitivit\w*|denti\w* sensitivit\w*|dentin\w* tubul\w*|pit and fissure|fissure sealant\w*|dental plaque|streptococcus mutans|s\. mutans|tooth erosion|tooth decay)\b'),
('正畸',r'\b(?:orthodont\w*|archwire\w*|brackets?|aligners?|miniscrews?)\b'),
('修复与黏接',r'\b(?:dental (?:composite\w*|cement\w*|resin\w*|adhesives?|porcelain|ceramics?|restor\w*|amalgam)|glass[- ]ionomer\w*|ionomer cement\w*|resin[- ](?:dentin|based composite\w*)|composite resin\w*|restorative (?:materials?|dentistry|resin\w*)|nanofilled (?:dental )?composite\w*|resin composite\w*|bonding agent\w*|dentin\w*|occlusal|cervical lesions?|dentures?|prosthodont\w*|restorations?|resin cement\w*|tooth bleaching|tooth whitening|dental crowns?|dental prosthe\w*|luting|denture base|prosthetic dent\w*)\b'),
('颌面骨修复',r'\b(?:alveolar|craniofacial|mandib\w*|maxill\w*|calvar\w*|sinus floor|oral bone|jawbone|jaw bone|tooth socket|extraction socket\w*|guided bone regeneration|cleft palate)\b'),
('口腔生物膜与局部给药',r'\b(?:oral[- ](?:biofilm\w*|bacter\w*|micro\w*|cavit\w*|pathogen\w*|health|care|infections?|hygiene|mucosa\w*|wound\w*|flora|diseases?|rinse\w*|environment|tissue\w*)|orodental|mouthwash\w*|mouthrinse\w*|saliva\w*|buccal mucosa|oral candid\w*|orofacial)\b'),
('牙科材料与安全',r'\b(?:dental\w*|dentistry|dentists?|tooth|teeth|odontolog\w*|stomatolog\w*|dentition|toothbrush\w*|dentifrice\w*|orthodont\w*|dentinal|oral surgery|odontogen\w*)\b')]
topics=[(lab,rg(rx)) for lab,rx in topics]
nano=rg(r'\b(?:[a-z]*nano(?:[- ](?:hydroxy[- ]?apatite|particles?|crystalline|fibers?|fibres?|scale|structured?|sized?|silica|composites?|fil(?:led|lers?)|silver|tubes?|coating|technology|calcium|emulsions?|carriers?|diamonds?|topography|gels?|TiO2|HAp|apatite|hybrid|zirconia|spheres?|ceramic|rods?|capsules?|powder|chitosan|materials?)|[a-z0-9]+)|nano|[a-z0-9]{0,8}NPs|nHAp?|n-HA[p]?|NSF|NACP|MSNs?|AgNPs?|Ag-NPs?|dendrimers?|liposom\w*|quantum dots?|graphene oxide|carbon dots?|MXene\w*|PAMAM|electrospun (?:polymer |composite )?fibers?|\d{1,3}(?:\.\d+)?\s*nm)\b')
matmesh=rg(r'\b(?:Nano(?:materials?|technology|particles?|composites?|structures?|fibers?|tubes?|medicine|crystals?)|Metal Nanoparticles|Liposomes)\b')
outcomes=[
('组织修复',r'\b(?:new bone\w*|bone formation|bone regeneration|bone (?:gain|loss|volume|density|fill)|osteogenesis|osteogeni\w*|mineralized tissues?|BV/TV|bone[- ]to[- ]implant\w*|osteointegrat\w*|osseointegrat\w*|histomorphometr\w*|bone healing|pulp healing|tissue regeneration|revasculari[sz]\w*|osteoblast\w*|bone remodeling|wound healing)\b'),
('临床结局',r'\b(?:implant stability|survival rate\w*|tooth loss|retention rate\w*|caries arrest|arrested lesions?|caries increment\w*|caries prevention|sensitivity scores?|visual analog\w*|pain (?:score|intensity)|postoperative pain|hypersensitivity|probing depth\w*|clinical attachment\w*|bleeding on probing|plaque index|success rate\w*|restoration survival|clinical performance|quality of life|adverse events?)\b'),
('暴露与相容性',r'\b(?:cytotoxi\w*|genotoxi\w*|neurotoxi\w*|toxicit\w*|exposure|biocompatib\w*|cell viability|cellular uptake|cell death|oxidative stress|reactive oxygen species|proinflammatory|inflammatory response\w*|inhalation|particle release|biodistribution|biosa\w*|wear (?:debris|particles?)|apoptosis|hemolysis)\b'),
('脱矿或再矿化',r'\b(?:reminerali[zs]\w*|deminerali[zs]\w*|mineral loss|mineral (?:content|gain|density)|microhardness|micro-hardness|surface hardness|tubule occlusion|occluding|lesion depth|color change|roughness|enamel hardness)\b'),
('抗菌与生物膜',r'\b(?:anti[- ]?(?:bacter\w*|fungal|biofilm\w*|microb\w*|cariogeni\w*)|bactericidal|inhibition zone\w*|MIC|CFUs?|colony[- ]forming|eradication|biofilm formation|biofilm inhibition|bacterial adhesion|bacterial (?:viability|load|counts?)|disinfection|decontamination|microbial growth|microbial reduction|bacterial growth|bacterial leakage)\b'),
('材料与界面',r'\b(?:bond strength\w*|hardness|fracture\w*|strength\w*|wear|elastic modulus|degree of conversion|water sorption|leakage|microleakage|durability|adhesion|surface propert\w*|mechanical (?:propert\w*|performance)|dispersion|solubility|polymerization|permeability|corrosion|hydrophil\w*|wettability|size distribution|shrinkage|tensile|viscosity|particle size|contact angle|surface morphology|marginal integrity|polishability|surface characteri\w*|fatigue|stability|physicochemical|microtensile|optical properties|setting time|sealing ability|gloss)\b'),
('细胞与递送',r'\b(?:controlled release|release (?:profile\w*|rate\w*|kinetics)|drug release|ion release|release of|differentiation|proliferation|cell growth|gene expression|cell attachment|enzyme activity|biological activity|cell migration|angiogenesis|cell response\w*|drug delivery|expression of|inflammatory markers?|mineralization|cell adhesion)\b')]
outcomes=[(lab,rg(rx)) for lab,rx in outcomes]
trial=rg(r'\b(?:clinical trial|randomi[zs]ed (?:controlled |double.blind |clinical )*trial|split[- ]mouth|randomi[sz]ed clinical|in situ (?:study|trial)|clinical (?:evaluation|performance|efficacy|study)|placebo[- ]controlled|double[- ]blind\w*|clinical investigation)\b')
human=rg(r'\b(?:patients?|volunteers?|participants?|subjects|individuals|children|adolescents?|adults?|schoolchildren)\b')
patient=rg(r'\b(?:enrolled|recruited|received|randomi[sz]ed|follow[- ]?up|randomly (?:divided|assigned|allocated)|were treated|assigned|included in (?:this|the) study)\b')
comparison=rg(r'\b(?:compared|comparing|comparison|comparative|control(?:s| group)?|versus|vs\.?|randomi[sz]ed|placebo|split[- ]mouth|assigned to|reference group|positive controls?|negative controls?)\b')
animals=rg(r'\b(?:rats?|mice|mouse|beagles?|rabbits?|dogs|canine model|porcine model|swine|guinea pigs?|animal model\w*|minipigs?|sheep|monkeys?|in vivo)\b')
bench=rg(r'\b(?:in vitro|ex vivo|extracted (?:human )?\w+|bovine (?:enamel|teeth|dentin)|specimens?|cell lines?|cultured|microtensile|disk diffusion|discs?|samples?|SEM|TEM|XRD|cell cultures?|finite element|microcosm)\b')
synth=rg(r'\b(?:(?:systematic|narrative|comprehensive|scoping|critical|literature|state.of.the.art|mini|integrative) review|meta.analysis|this review|the present review|this article reviews|review article|bibliometric|overview of|in this review)\b')
policy=rg(r'\b(?:position statement|consensus statement|policy statement|guideline|adopted by the FDI)\b')
outside=[
('抗肿瘤或肿瘤诊断',rg(r'\b(?:cancer|carcinoma|tumou?rs?|antitumou?r|anticancer|OSCC|sarcoma|chemotherapy)\b')),
('环境处理',rg(r'\b(?:wastewater|environmental remediation|water purification|pollutant removal|photodegradation of dyes?|water treatment|contaminated water)\b')),
('口腔外的给药途径',rg(r'\b(?:oral (?:insulin|bioavailability|administration|route|delivery of|drug delivery|absorption|dosing)|gastrointestinal|intestinal absorption|intestinal delivery|transdermal|intranasal)\b')),
('其他器官或疾病',rg(r'\b(?:retina\w*|ophthalm\w*|osteoarthritis|Alzheimer\w*|articular cartilage|colon cancer|corneal|psoriasis|Parkinson\w*|brain targeting|spinal cord|knee replacement|hip replacement|femoral fracture|renal carcinoma|diabetic wounds?|cutaneous wound\w*)\b')),
('天然结构或非医疗材料',rg(r'\b(?:archaeolog\w*|fossil\w*|evolutionary|solar cells?|lithium.ion batteries|paleontolog\w*|dietary shifts|plant.surface mimics|palaeontolog\w*)\b'))]
def collect(rs,t):
 return [(n,s) for n,rx in rs if (s:=match(rx,t))]
def first(l):return l[0] if l else ('','')
def classify(x):
 title=normal(x['title']);ab=normal(x['ab']);text=title+' '+ab;pub=x['pub'];mesh=' | '.join(x['mesh']);terms=' | '.join(x['kw'])
 ar=collect(topics,title) or collect(topics,ab)
 ml=match(nano,text);meta=match(matmesh,mesh) or match(nano,terms)
 hit=ml or meta
 area,dent=first(ar)
 if not area and (v:=match(rg(r'\b(?:dental\w*|Dentistry|Dentures?|tooth|teeth|dentin|periodont\w*|enamel|endodont\w*|gingiv\w*|maxill\w*|mandib\w*|osteointegration|osseointegration|oral health|oral biofilms?)\b'),mesh+' '+terms)):
  area='仅索引提示牙科';dent=v
 ends=collect(outcomes,title) or collect(outcomes,ab)
 end,readout=first(ends)
 hum=match(human,text);tp=match(trial,text);cb=match(comparison,text);an=match(animals,text);lab=match(bench,text)
 indextrial=bool(re.search('Clinical Trial|Controlled Trial',pub))
 rev=bool(re.search('Review|Meta-Analysis',pub) or match(synth,text) or re.search(r'\breview\b',title,re.I))
 if rev:design='综述或证据综合'
 elif 'Case Reports' in pub:design='病例报告'
 elif indextrial:design='试验索引'
 elif tp and (hum or re.search('split.mouth|clinical trial|in situ (study|trial)',tp,re.I)):design='临床或原位线索'
 elif hum and match(patient,text) and not an and not re.search('extracted|in vitro|tooth specimens|ex vivo',text,re.I):design='人体研究线索'
 elif an:design='动物或体内模型线索'
 elif lab:design='实验或离体线索'
 else:design='设计待识别'
 details='、'.join(dict.fromkeys(k for k in [dent,hit,readout] if k))
 flags='；'.join(x['notices'])
 def ret(code,reason):
  return dict(code=code,design=design,area=area or '范围待核',material=hit,material_basis='题摘' if ml else '索引或关键词' if meta else '',dental=dent,endpoint=readout,endtype=end,comp=cb,reason=reason,flags=flags)
 if 'RetractionIn' in x['notices'] or 'Retracted Publication' in pub or x.get('orp'):return ret('X1','撤稿标记，撤下原研究的证据资格。')
 if 'ExpressionOfConcernIn' in x['notices']:return ret('H1','已有关注声明，查清后续处理前暂停使用。')
 if re.search(r'Published Erratum|Retraction Notice|Expression of Concern',pub) or re.match('erratum|correction[: ]|corrigendum',title,re.I):return ret('X2','更正、撤稿或关注通知，随原文核对，不独立计为实验。')
 if re.search('Editorial|News|Comment',pub) or re.search(r'^(?:International Symposium|Proceedings of|Audience response results)',title,re.I):return ret('X3','社论、会议汇编、新闻或评论不提供可独立提取的研究比较。')
 if re.search(r'\b(?:study protocol|protocol for a|protocol of a)\b',title,re.I):return ret('X4','方案性报告，不能作为已观察到的实验结果。')
 if re.search(r'^(?:\w+ )?(?:dental |oral )?(?:cancer|carcinoma)|squamous cell carcinoma|oral cancer|tumou?r (?:therapy|treatment)|anticancer|oral malignan',title,re.I) and not re.search('bone regeneration|dental implant|osteonecrosis|oral mucositis|reconstruct|dental material|dental adhesive',title,re.I):
  return ret('X5','主要问题为肿瘤检测或治疗，超出本稿口腔材料、修复和暴露比较。')
 if not ab:return ret('H2','PubMed 无摘要。仅凭题名无法判断受试体系、干预或可提取结果。')
 if re.search('Letter',pub) and not (readout and cb):return ret('X3','来信，未识别可独立提取的对照及结局。')
 if x['rank']==1045:return ret('X6','原稿复核已记录分组与样本数疑点。继续排除，见原决定。')
 used=bool(area and area!='仅索引提示牙科')
 for lab0,r in outside:
  if (m:=match(r,title)) and (not used or lab0=='天然结构或非医疗材料' or (lab0=='环境处理' and not re.search('dental exposure|dentist|dental clinic',title,re.I))):
   return ret('X5','题名侧重'+lab0+'（'+m+'），未确认与本稿牙科结局相连。')
 if not used:
  if hit and end and (area or re.search('hydroxyapatite|titanium|polymerization|osteoblast|salivary|oral|tissue engineering|bone regeneration|bone defect|particle release|wear debris|biofilm|genotoxicity|inhalation',text,re.I)):
   return ret('H3','有材料或测量线索（'+details+'），牙科用途或向口腔暴露外推的依据待查。')
  return ret('X7','未识别牙科试验体系或直接可转用的界面与暴露问题。'+('题摘线索为 '+details+'。' if details else '需警惕词表漏检。'))
 if not hit:
  return ret('H4','可识别 '+dent+'，不能由题摘要点确认纳米成分、尺度或常规对照价值。')
 if rev or match(policy,title):
  return ret('B1','汇总或指导性材料（'+details+'）。用于背景和追索原始研究，不能独立计数试验。')
 if not readout:
  return ret('H5','已识别 '+dent+' 与 '+hit+'，尚需确认可提取的牙科或安全性结局。')
 if not ml or re.fullmatch(r'\d+(?:\.\d+)?\s*nm',ml,re.I):
  return ret('H6','纳米线索仅为索引、关键词或尺寸数值（'+hit+'），需区分波长、天然结构与实际材料。')
 if design=='病例报告':
  return ret('B2','病例可提示适用性或风险（'+details+'），缺乏可重复的组间效应估计。')
 suffix='对照线索 '+cb+'，需核对具体组别及分析单位。' if cb else '核对实验单位、参照条件与可提取数值。'
 if design in ['试验索引','临床或原位线索','人体研究线索']:code='I1'
 elif an:code='I2'
 elif lab:code='I3'
 else:code='I4'
 return ret(code,area+'涉及 '+hit+'，可追查'+end+'（'+readout+'）。'+suffix)

# Second pass over ambiguous eligibility and methods terms.
revised={
 805:('I1','纳米羟基磷灰石涂层与喷砂酸蚀种植体比较。核对后牙区初期及继发稳定性、随访分母和几何差异，不能借用该试验补图 9 的人数。'),
 1914:('I1','含铜纳米颗粒及不含铜的通用黏接剂随访六年，核查修复体留存和患者内配对。与 PMID 31629030 的队列可能重叠。'),
 5105:('I1','铜纳米颗粒黏接剂的 18 个月研究。受试者数、修复体数和分组与 PMID 39675690 相近，需比对注册号、中心和基线。'),
 1735:('I1','银纳米颗粒与常规树脂窝沟封闭剂比较。核查一年留存、同一儿童多牙配对和失访。留存不能直接替代防龋效果。'),
 7908:('I1','牙周骨内缺损配对手术，有无纳米晶羟基磷灰石糊剂。核对骨探诊与临床附着，不能作为屏障膜的直接证据。'),
 7259:('I1','双酸蚀种植体加与不加纳米磷酸钙。核对同一患者内对照、骨微结构及取材单位，组织学不能代替患者结局。'),
 6134:('I1','即刻负载、钙改性表面与机加工表面的早期组织学比较。核对同一患者内植体和切片层次。'),
 6694:('I1','含纳米三偏磷酸钠牙膏的交叉原位试验。需按志愿者与试验期核对，牛釉质块不能视为独立患者。'),
 7806:('I1','含碳酸盐羟基磷灰石纳米晶牙膏与活性对照。核对气流刺激主要结局，区分整配方效果与颗粒效应。'),
 6955:('I1','儿童龋损的纳米氟化银对照试验，核对龋损停止的终点和分母。'),
 2481:('I1','高浓度纳米氟化银干预儿童龋损，追踪龋损失活和儿童内聚集。'),
 930:('I1','益生菌纳米纤维牙线交叉试验。关注龈下病原体、干预期及残留效应。'),
 4125:('I1','羟基磷灰石溶液原位试验可提供抗黏附比较，材料尺度需核对。'),
 227:('I3','矿物三氧化物凝聚体加入金纳米颗粒，评价物理性质及抗菌效果。'),
 293:('H4','主题为放射相关龋。须判断是否有具体纳米干预或适当常规对照。'),
 3347:('I3','硅烷化银纳米颗粒加入 PMMA 树脂，核对化学表征与修复材料用途。'),
 5249:('H4','树脂复合材料的硬度与断裂韧性研究，需核对纳米填料及纤维是否同时变化。'),
 5315:('I3','纳米金刚石或壳聚糖改性树脂，材料色稳及表面粗糙度可支持界面评价。'),
 6705:('I3','含纳米结构磷酸钙的修复材料，核对机械性能及离子释放。'),
 6931:('I3','纳米复合材料与陶瓷黏接界面显微观察，用于解释界面结构。'),
 7656:('H3','修复树脂皮下植入后的局部组织反应，须核对材料和口腔暴露的可比性。'),
 7702:('I3','树脂纳米复合材料热膨胀实验，涉及固化方式与尺寸稳定性。'),
 4328:('H3','数据库将其列为社论，但摘要提示黏接强度比较，先核文体和原始数据。'),
 5392:('B1','FDI 牙科纳米颗粒立场文件，核对正式文本及有效版本后才可用于背景。'),
 7578:('X5','纳米过滤为 C1 抑制剂制备方法，主要疾病为遗传性血管性水肿，未见牙科材料比较。'),
 7621:('X5','题名明确为仿植物表面微纤维结构，不能仅凭牙体来源视为口腔材料效果。'),
 7661:('H3','无摘要，题名所示光敏材料的牙科适用性待核。'),
}
baseclass=classify
def final_rules(x):
 r=baseclass(x)
 k=x['rank'];t=x['title'];a=x['ab']
 def adjust(code,reason):
  r.update(code=code,reason=reason)
 if k in revised:
  adjust(*revised[k])
  if k in [227,3347,5315,6705,6931,7702,7656,5249]:
   r.update(area='牙髓与根管' if k==227 else '修复与黏接')
  if k==7908:r.update(endpoint='Probing bone levels',endtype='临床结局')
  if k==293:r.update(area='防龋与再矿化')
  return r
 if r['code'] in ('X1','X2','H1','X6','X3','X4'):return r
 if k in [145,999,3146,3999,4526,4797,5891,6345,6430,6673,7152,7473,7809,1917,6630]:
  adjust('H3','材料性能、释放或生物反应可能支持机制讨论。须核对基质、颗粒及牙科用途，不因缺少牙科主题词排除。')
 elif r['code']=='X5' and k in [1678,1896,1993,2011,2031,2100,2223,2325,2675,3309,3962,6260,1292,1881,4289]:
  adjust('H3','存在其他应用与口腔线索并存的情况（'+r['dental']+'）。需核对是否有独立的牙科细胞、口腔菌或材料暴露比较。')
 elif r['code'][0]=='I' and re.match(r'nano(indent|leak|filtrat|tomogr|met(?:er|re)s?$)',r['material'],re.I):
  adjust('H6','“'+r['material']+'”可能只指试验方法、渗漏指标或长度单位，需确认纳米干预本身。')
 elif r['code'][0]=='I' and re.search(r'biosensor|early detection|electrochemical sensor|nanoprobe|immunosensor|diagnos(?:is|tic) of|diagnostic potential',t,re.I):
  adjust('H3','识别出测量或诊断用途，需核对是否直接支持材料暴露或治疗结局的解释。')
 elif r['code']=='H5' and r['design']=='试验索引' and k in [2543,4148,5463,5860,6590,6778,7039,7381,7402,7731]:
  adjust('I1','试验涉及'+(r['dental'] or '牙科场景')+' 和 '+r['material']+'，核对具体评价指标、比较对象及纳米成分的可归因性。')
 if r['code']=='I1' and re.search(r'in vitro|animal study|rabbit|in dogs|in rats|ex vivo|an animal model',t,re.I) and not re.search('in situ|clinical trial',t,re.I):
  adjust('I3','题名明确提示实验模型。核对 '+r['material']+' 及 '+r['endpoint']+'，不能按人体疗效解释。')
 if r['code']=='I1' and k in [6026,7637]:
  adjust('I3','有试验线索，但材料及实验样本为主要评价对象。核实 '+r['endpoint']+'，不能视为人体疗效。')
 return r

