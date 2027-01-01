"""Food and requirement guides built from tools/ifct_foods.json (ICMR-NIN Indian Food Composition Tables 2017)."""
import json, os

DATA = json.load(open(os.path.join(os.path.dirname(__file__), "ifct_foods.json"), encoding="utf-8"))
BY = {d["code"]: d for d in DATA}
SCI = "/science/"
CR = [("Science", SCI)]
ODS = "https://ods.od.nih.gov/factsheets/"
S_IFCT = ("ICMR-National Institute of Nutrition: Indian Food Composition Tables 2017", "https://nin.res.in/ebooks/IFCT2017.pdf")
S_RDA = ("ICMR-NIN (2020): Nutrient Requirements for Indians, short report", "https://drklbcollege.ac.in/wp-content/uploads/2020/03/DOC-20220614-WA0002_-1.pdf")
S_BRIEF = ("ICMR-NIN (2020): A brief note on nutrient requirements for Indians", "https://www.nin.res.in/rdabook/brief_note.pdf")
S_MG = ("NIH Office of Dietary Supplements: Magnesium fact sheet", ODS + "Magnesium-HealthProfessional/")
S_ZN = ("NIH Office of Dietary Supplements: Zinc fact sheet", ODS + "Zinc-HealthProfessional/")
S_B12 = ("NIH Office of Dietary Supplements: Vitamin B12 fact sheet", ODS + "VitaminB12-HealthProfessional/")
S_OM = ("NIH Office of Dietary Supplements: Omega-3 fact sheet for consumers", "https://ods.od.nih.gov/pdf/factsheets/omega3fattyacids-consumer.pdf")
D0 = dict(crumbs=CR, schema_type="Article", published="2026-12-28", modified="2026-12-28", reviewed="2026-12-28")

STYLE = '''<style>.rk td:nth-child(2){min-width:150px}.bar{display:block;height:8px;border-radius:99px;background:#dfe9f5;margin-top:6px;overflow:hidden}.bar i{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#2F5BD6,#6FA0F2)}.rk b{color:#061A44}</style>'''


def num(v):
    return f"{v:,.0f}" if v >= 20 else (f"{v:.1f}" if v >= 1 else f"{v:.2f}")


def rank(codes, key, unit, needs, head):
    """Table ranked by the amount in a usual portion. needs = [(label, amount)]"""
    rows = sorted((BY[c] for c in codes), key=lambda d: -d[key] * d["portion"])
    top = rows[0][key] * rows[0]["portion"]
    out = [f'<div class="tw"><table class="rk"><thead><tr><th>Food</th><th>In one portion</th><th>In 100 g</th>' + "".join(f"<th>{h}</th>" for h, _ in needs) + "</tr></thead><tbody>"]
    for d in rows:
        amt = d[key] * d["portion"] / 100
        out.append(f'<tr><td>{d["name"]}</td><td><b>{num(amt)} {unit}</b> in {d["portion"]} g<span class="bar"><i style="width:{100*d[key]*d["portion"]/top:.0f}%"></i></span></td><td>{num(d[key])} {unit}</td>'
                   + "".join(f"<td>{100*amt/n:.0f}%</td>" for _, n in needs) + "</tr>")
    return "\n".join(out) + "\n</tbody></table></div>"


def day(items, key):
    tot = sum(BY[c][key] * g / 100 for c, g, _ in items)
    rows = "".join(f"<tr><td>{t}</td><td>{num(BY[c][key]*g/100)} mg</td></tr>" for c, g, t in items)
    return tot, rows


MG = ["A003","A019","A010","A005","A002","A011","A013","A015","B006","B011","B016","B020","B003","B002","B010","B012","B001","B021","B013","C002","C033","C019","C020","H001","H005","H012","H020","H011","H014","H021","L001","L003"]
ZN = ["A003","A019","A010","A005","A015","A018","A009","B001","B013","B006","B002","B003","B020","B011","B021","B025","H005","H011","H020","H012","H001","H014","H021","L003","L004","L002","M004","C033","C002","N003"]
mg_day, mg_rows = day([("A003",60,"2 bajra rotis (60 g flour)"),("A019",60,"2 wheat rotis (60 g atta)"),("B020",30,"1 katori rajma (30 g dry)"),("B010",30,"1 katori moong dal (30 g dry)"),("C033",100,"Palak sabzi (100 g raw)"),("H001",20,"A small handful of almonds (20 g)"),("H011",10,"1 tablespoon til (10 g)")], "mg")
zn_day, zn_rows = day([("A003",60,"2 bajra rotis (60 g flour)"),("A019",60,"2 wheat rotis (60 g atta)"),("B001",30,"1 katori chana dal (30 g dry)"),("B020",30,"1 katori rajma (30 g dry)"),("L003",50,"Paneer (50 g)"),("H005",20,"A small handful of cashews (20 g)"),("H011",10,"1 tablespoon til (10 g)"),("L002",200,"1 glass of milk (200 ml)")], "zn")
RAW = '<p><small>Weights are raw or dry, as you would weigh food before cooking. Portions are our estimate of a normal home serving. Values are averages from samples across India, so your food will vary.</small></p>'

ALA = ["H014","H021","H013","H008","B025","B003","B020","B016","C019","C020","C002"]
def ala_rows():
    rows = [(d["name"], d["ala"]*d["portion"]/100, f'{d["portion"]} g', d["ala"]) for d in (BY[c] for c in ALA)]
    rows += [("Mustard oil", 11.64*0.13, "1 tablespoon (13 g)", 11.64), ("Soyabean oil", 5.2*0.13, "1 tablespoon (13 g)", 5.2)]
    rows.sort(key=lambda r: -r[1]); top = rows[0][1]
    return "\n".join(f'<tr><td>{n}</td><td><b>{a:.2f} g</b> in {p}<span class="bar"><i style="width:{100*a/top:.0f}%"></i></span></td><td>{h:.2f} g</td></tr>' for n, a, p, h in rows)
FISH = [("Salmon (Atlantic)",0.406,1.192),("Hilsa (ilish)",0.925,0.232),("Seer fish (surmai, vanjaram)",0.422,0.626),("Black pomfret (halwa)",0.244,0.565),("Indian oil sardine (mathi, tarli)",0.297,0.317),("White pomfret (paplet)",0.167,0.423),("Kawakawa tuna (choora)",0.09061,0.345),("Catla",0.123,0.242),("Indian mackerel (bangda, ayala)",0.07272,0.259),("Bombay duck (bombil)",0.06127,0.137),("Rohu",0.02361,0.04672)]
fish_rows = "\n".join(f'<tr><td>{n}</td><td><b>{1000*(e+d):,.0f} mg</b><span class="bar"><i style="width:{100*(e+d)/1.598:.0f}%"></i></span></td><td>{1000*e:.0f} mg</td><td>{1000*d:,.0f} mg</td><td>{"more than 200 g" if 25/(e+d)>200 else f"{round(25/(e+d)/5)*5} g"}</td></tr>' for n,e,d in FISH)

calc = [[d["name"], d["group"], d["portion"], d["protein"], d["fibre"], d["mg"], d["zn"], d["fe"], d["ca"], d["fol"], d["vc"]] for d in DATA]

CALC_JS = '''<script>(function(){var F=__DATA__,L=[["Protein","g",54,46],["Fibre","g",30,25],["Magnesium","mg",440,370],["Zinc","mg",17,13.2],["Iron","mg",19,29],["Calcium","mg",1000,1000],["Folate","mcg",300,220],["Vitamin C","mg",80,65]],
$=function(i){return document.getElementById(i)},M=[],EX=[["Whole wheat flour (atta)",120],["White rice",60],["Toor dal",30],["Spinach (palak)",100],["Buffalo milk",200],["Banana",100]];
var S=$("fsel"),gs={};F.forEach(function(f,i){var g=gs[f[1]];if(!g){g=gs[f[1]]=document.createElement("optgroup");g.label=f[1];S.appendChild(g)}var o=document.createElement("option");o.value=i;o.textContent=f[0];g.appendChild(o)});
function p(){$("fg").value=F[S.value][2]}S.onchange=p;p();
function n(x){return x>=20?Math.round(x).toLocaleString("en-IN"):x.toFixed(1)}
function draw(){var u=$("flist");u.textContent="";M.forEach(function(m,k){var li=document.createElement("li"),b=document.createElement("button");li.appendChild(document.createTextNode(F[m[0]][0]+", "+m[1]+" g "));b.type="button";b.textContent="Remove";b.setAttribute("aria-label","Remove "+F[m[0]][0]);b.onclick=function(){M.splice(k,1);draw()};li.appendChild(b);u.appendChild(li)});
if(!M.length){var e=document.createElement("li");e.textContent="Nothing added yet. Pick a food above.";u.appendChild(e)}
var w=$("fw").checked,h=$("fout"),low=[];h.textContent="";L.forEach(function(q,i){var t=M.reduce(function(a,m){return a+F[m[0]][3+i]*m[1]/100},0),r=q[w?3:2],c=Math.round(100*t/r),d=document.createElement("div");d.className="nr";d.innerHTML='<div><span></span><b></b></div><span class="bar"><i></i></span>';d.querySelector("span").textContent=q[0];d.querySelector("b").textContent=n(t)+" of "+r+" "+q[1]+" ("+c+"%)";d.querySelector("i").style.width=Math.min(100,c)+"%";if(c<70)low.push(i==7?q[0]:q[0].toLowerCase());h.appendChild(d)});
$("fnote").textContent=M.length?(low.length?"Below 70% of the daily need: "+low.join(", ")+".":"Every nutrient here is at 70% or more of the daily need."):""}
$("fadd").onclick=function(){var g=parseFloat($("fg").value);if(!(g>0))return;M.push([+S.value,Math.min(g,2000)]);draw()};$("fw").onchange=$("fm").onchange=draw;$("fclr").onclick=function(){M=[];draw()};
EX.forEach(function(e){F.some(function(f,i){if(f[0]===e[0]){M.push([i,e[1]]);return true}})});draw()})();</script>'''.replace("__DATA__", json.dumps(calc, ensure_ascii=False, separators=(",", ":")))

FE = ["C020","C002","A003","A009","A002","C033","C026","A010","B012","B025","A019","A005","B016","C019","A011","B013","B002","B020","B001","B006","H011","B011","E018","H005","B021","H012","H008","M004","P034","N003","L003","F001","A015"]
fe_day, fe_rows = day([("A011",50,"Poha for breakfast (50 g)"),("A003",60,"2 bajra rotis (60 g flour)"),("A019",60,"2 wheat rotis (60 g atta)"),("B013",30,"1 katori masoor dal (30 g dry)"),("B002",30,"1 katori kala chana (30 g dry)"),("C020",100,"Methi sabzi (100 g raw leaves)"),("H011",10,"1 tablespoon til (10 g)")], "fe")
VC = ["E028","D033","C019","C002","C020","C026","D036","E049","E047","D061"]
vc_rows = "".join(f'<tr><td>{BY[c]["name"]}</td><td>{num(BY[c]["vc"]*BY[c]["portion"]/100)} mg in {BY[c]["portion"]} g</td></tr>' for c in sorted(VC, key=lambda c: -BY[c]["vc"]*BY[c]["portion"]))
S_FE = ("NIH Office of Dietary Supplements: Iron fact sheet for health professionals", ODS + "Iron-HealthProfessional/")

CA = ["L003","L002","L001","A010","C020","C019","C002","C026","L004","H011","A009","A002","B012","B025","C033","B016","H001","B002","D056","B020","P071","S006","H014","B011","M004","B006","H020","A019"]
CA_ITEMS = [("L002",200,"1 glass of cow milk (200 ml)"),("L003",50,"Paneer (50 g)"),("A010",60,"Ragi roti or porridge (60 g ragi flour)"),("C020",100,"Methi sabzi (100 g raw leaves)"),("B020",30,"1 katori rajma (30 g dry)"),("H011",10,"1 tablespoon til (10 g)"),("H001",20,"A small handful of almonds (20 g)"),("A019",60,"2 wheat rotis (60 g atta)")]
ca_day, ca_rows = day(CA_ITEMS, "ca")
ca_dairy = BY["L002"]["ca"]*2 + BY["L003"]["ca"]*.5
S_CA = ("NIH Office of Dietary Supplements: Calcium fact sheet for health professionals", ODS + "Calcium-HealthProfessional/")
S_CA_C = ("NIH Office of Dietary Supplements: Calcium fact sheet for consumers", ODS + "Calcium-Consumer/")

FOOD_PAGES = [
{**D0, "path": SCI + "indian-food-nutrient-calculator/", "crumb": "Indian Food Nutrient Calculator", "schema_type": "WebPage",
 "about": "Nutrients in Indian foods",
 "title": "Indian Food Nutrient Calculator: Protein, Iron, Magnesium",
 "description": "Free Indian food calculator. Add dal, roti, rice, sabzi or milk and see protein, iron, magnesium, zinc, calcium and folate against your daily need.",
 "h1": "Indian food nutrient calculator: does your thali cover your day?",
 "blurb": "Add your dal, roti, rice and sabzi and see how much protein, iron, magnesium, zinc and calcium your day really gives you.",
 "answer": f"Pick the foods you ate, enter the raw weight, and see how close you are to the <strong>Indian daily requirement for 8 nutrients</strong>. The calculator holds {len(DATA)} everyday Indian foods, with values from the ICMR-NIN Indian Food Composition Tables. It is free, and nothing you enter leaves your phone.",
 "body": STYLE + '''
<style>.calc{background:#fff;border:1px solid #c7d9ee;border-radius:16px;padding:18px;margin:14px 0 22px}.calc label{font-weight:600;font-size:15px;color:#0B2654}.calc .g{display:grid;grid-template-columns:2fr 1fr;gap:12px}.calc select,.calc input[type=number]{width:100%;margin-top:6px;padding:12px;font:500 16px Inter,sans-serif;border:1px solid #8aa6cc;border-radius:10px;background:#fff;color:#0B2654}.calc .btn{font:700 16px/1 Manrope,Inter,sans-serif;background:#0B2654;color:#fff;border:0;border-radius:999px;padding:15px 22px;cursor:pointer;margin:14px 8px 0 0}.calc .btn.alt{background:#e3eef9;color:#0B2654}.calc fieldset{border:0;padding:0;margin:0 0 14px;display:flex;gap:18px}.calc fieldset label{padding:8px 0}.calc ul{padding:0;list-style:none;margin:16px 0}.calc li{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:4px 0;border-bottom:1px solid #e3eef9}.calc li button{background:none;border:0;color:#2F5BD6;font:600 15px Inter,sans-serif;padding:10px 4px;cursor:pointer}.nr{margin:12px 0}.nr div{display:flex;justify-content:space-between;gap:10px;color:#33415E}</style>
<div class="calc"><fieldset><label><input type="radio" name="who" id="fm" checked> Man</label><label><input type="radio" name="who" id="fw"> Woman</label></fieldset>
<div class="g"><label>Food<select id="fsel"></select></label><label>Grams, raw<input id="fg" type="number" inputmode="decimal" min="1" max="2000"></label></div>
<button type="button" class="btn" id="fadd">Add food</button><button type="button" class="btn alt" id="fclr">Clear all</button>
<ul id="flist"></ul><div id="fout" aria-live="polite"></div><p id="fnote"><strong></strong></p></div>
<noscript><p>The calculator needs JavaScript. You can still use the charts linked below.</p></noscript>
''' + CALC_JS + '''
<p>It opens with a simple example day. Clear it and add your own meals.</p>
<h2>How to weigh your food</h2>
<ul>
<li><strong>Use raw or dry weight.</strong> Weigh dal, rice and flour before cooking. Cooked food holds water, so its weight misleads.</li>
<li><strong>Quick guide:</strong> one roti uses about 30 g of flour. One katori of cooked dal starts as about 30 g of dry dal. One glass of milk is 200 ml, or about 200 g.</li>
<li><strong>Oil, ghee, salt and spices</strong> are not included.</li>
</ul>
<h2>What the result can and cannot tell you</h2>
<ul>
<li><strong>Cooking lowers some values.</strong> Vitamin C and folate fall most with heat and water, so treat those two as a best case.</li>
<li><strong>Your body absorbs only part of it.</strong> Iron and zinc from plants are absorbed less well than from meat or fish. The Indian requirements already allow for typical Indian diets.</li>
<li><strong>Look at a week, not a day.</strong> One low day does not matter.</li>
<li><strong>Vitamin B12 and vitamin D are missing</strong> because the national tables do not give B12, and most vitamin D comes from sunlight (see <a href="/science/vitamin-d-sunlight-and-food-india/">vitamin D from sunlight and food in India</a>). See <a href="/science/vitamin-b12-foods-vegetarian-india/">vitamin B12 foods for vegetarians</a>.</li>
</ul>
<p>If your result shows a gap week after week, our guide to the <a href="/science/best-daily-supplements-india/">best daily supplements in India</a> explains which ones are worth it.</p>
<h2>Charts made from the same data</h2>
<div class="cards"><a class="card" href="/science/magnesium-rich-foods-india/"><strong>Magnesium rich Indian foods</strong><span>Ranked by a normal portion</span></a><a class="card" href="/science/zinc-rich-foods-india/"><strong>Zinc rich Indian foods</strong><span>Vegetarian sources first</span></a><a class="card" href="/science/iron-rich-foods-india/"><strong>Iron rich Indian foods</strong><span>Methi, bajra, dals and til by portion</span></a><a class="card" href="/science/calcium-rich-foods-india/"><strong>Calcium rich Indian foods</strong><span>Paneer, ragi, methi and til by portion</span></a><a class="card" href="/science/omega-3-foods-india/"><strong>Omega-3 foods in India</strong><span>Seeds, oils and Indian fish</span></a><a class="card" href="/science/indian-rda-chart/"><strong>Indian RDA chart</strong><span>What men and women need each day</span></a></div>
''',
 "faq": [
  ("Where does the nutrition data come from?", "From the Indian Food Composition Tables 2017 by ICMR-National Institute of Nutrition, which measured Indian foods collected from across the country. Daily needs come from the ICMR-NIN 2020 requirements for a sedentary adult."),
  ("Should I enter cooked or raw weight?", "Raw or dry weight. About 30 g of dry dal makes one katori, and about 30 g of flour makes one roti."),
  ("Is my data saved?", "No. The calculator runs in your browser and sends us nothing. The list clears when you close the page."),
 ],
 "sources": [S_IFCT, S_RDA],
},
{**D0, "path": SCI + "indian-rda-chart/", "crumb": "Indian RDA Chart",
 "about": "Recommended dietary allowances for Indian adults",
 "title": "Indian RDA Chart 2020: Vitamins and Minerals per Day",
 "description": "Indian RDA chart (ICMR-NIN 2020): how much of each vitamin and mineral men, women and pregnant women need per day, with upper limits. Free to print.",
 "h1": "Indian RDA chart: vitamins and minerals you need each day",
 "blurb": "The ICMR-NIN 2020 daily requirement for every vitamin and mineral, for men and women, with safe upper limits. Prints on one page.",
 "answer": "In India, the daily requirement (RDA) is set by ICMR-NIN. Most adults need <strong>600 IU of vitamin D, 2.2 mcg of vitamin B12 and 1,000 mg of calcium</strong>. Men need <strong>440 mg of magnesium and 17 mg of zinc</strong>. Women need <strong>370 mg of magnesium, about 13 mg of zinc and 29 mg of iron</strong>.",
 "facts": [("Vitamin D", "600 IU"), ("Vitamin B12", "2.2 mcg"), ("Magnesium", "440 mg men, 370 mg women"), ("Iron", "19 mg men, 29 mg women")],
 "body": '''
<style>.pbtn{font:700 16px/1 Manrope,Inter,sans-serif;background:#0B2654;color:#fff;border:0;border-radius:999px;padding:14px 22px;cursor:pointer;margin:4px 0 12px}@media print{.printme .noprint{display:none!important}header.top,footer,.join,.crumbs,.pbtn,.noprint,.byline,.answer,.facts,article>h1~*:not(.printme){display:none!important}.printme{display:block!important}h1{display:none}.printme h2{margin:0 0 8px}main,article{padding:0!important;margin:0!important;max-width:none!important}body{background:#fff}.tw{overflow:visible;margin:0}.printme table{font-size:12px;min-width:0;width:100%}.printme td,.printme th{padding:5px 7px!important}.printme p{margin:8px 0 0}@page{size:A4;margin:12mm}}</style>
<div class="printme"><h2>Indian RDA chart for adults (ICMR-NIN 2020)</h2>
<p class="noprint"><small>On a phone, swipe the table sideways to see every column.</small></p>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>Men</th><th>Women</th><th>Pregnant women</th><th>Adult upper limit</th></tr></thead><tbody>
<tr><td>Vitamin A</td><td>1,000 mcg</td><td>840 mcg</td><td>900 mcg</td><td>3,000 mcg</td></tr>
<tr><td>Vitamin B1 (thiamine)</td><td>1.4 mg</td><td>1.4 mg</td><td>2.0 mg</td><td>Not set</td></tr>
<tr><td>Vitamin B2 (riboflavin)</td><td>2.0 mg</td><td>1.9 mg</td><td>2.7 mg</td><td>Not set</td></tr>
<tr><td>Vitamin B3 (niacin)</td><td>14 mg</td><td>11 mg</td><td>13 mg</td><td>35 mg</td></tr>
<tr><td>Vitamin B6</td><td>1.9 mg</td><td>1.9 mg</td><td>2.3 mg</td><td>100 mg</td></tr>
<tr><td><a href="/science/folate-vs-folic-acid/">Folate (B9)</a></td><td>300 mcg</td><td>220 mcg</td><td>570 mcg</td><td>1,000 mcg</td></tr>
<tr><td>Vitamin B12</td><td>2.2 mcg</td><td>2.2 mcg</td><td>2.45 mcg</td><td>Not set</td></tr>
<tr><td>Vitamin C</td><td>80 mg</td><td>65 mg</td><td>80 mg</td><td>2,000 mg</td></tr>
<tr><td>Vitamin D</td><td>600 IU (15 mcg)</td><td>600 IU (15 mcg)</td><td>600 IU (15 mcg)</td><td>4,000 IU (100 mcg)</td></tr>
<tr><td>Vitamin K</td><td>55 mcg</td><td>55 mcg</td><td>Ask your doctor</td><td>Not set</td></tr>
<tr><td>Calcium</td><td>1,000 mg</td><td>1,000 mg</td><td>1,000 mg</td><td>2,500 mg</td></tr>
<tr><td>Magnesium</td><td>440 mg</td><td>370 mg</td><td>440 mg</td><td>350 mg from supplements only</td></tr>
<tr><td>Iron</td><td>19 mg</td><td>29 mg</td><td>27 mg</td><td>45 mg</td></tr>
<tr><td>Zinc</td><td>17 mg</td><td>13.2 mg</td><td>14.5 mg</td><td>40 mg</td></tr>
<tr><td>Iodine</td><td>140 mcg*</td><td>140 mcg*</td><td>220 mcg</td><td>1,100 mcg</td></tr>
<tr><td>Selenium</td><td>40 mcg</td><td>40 mcg</td><td>Ask your doctor</td><td>Not in this report</td></tr>
<tr><td>Copper</td><td>1.7 mg</td><td>1.7 mg</td><td>Ask your doctor</td><td>Not in this report</td></tr>
<tr><td>Manganese</td><td>4 mg</td><td>4 mg</td><td>Ask your doctor</td><td>Not in this report</td></tr>
<tr><td>Chromium</td><td>50 mcg</td><td>50 mcg</td><td>Ask your doctor</td><td>Not in this report</td></tr>
</tbody></table></div>
<p><small>*ICMR-NIN's short report gives 140 mcg of iodine. Its brief note gives 150 mcg. B vitamin figures are for a sedentary adult. superroutine.in/science/indian-rda-chart</small></p></div>
<p class="noprint"><button type="button" class="pbtn" onclick="window.print()">Print or save the chart as PDF</button></p>
<h2>B vitamins if you are more active</h2>
<p>Your need for vitamins B1, B2, B3 and B6 rises with the energy you burn. This is why two correct charts can show different numbers.</p>
<div class="tw"><table><thead><tr><th>Vitamin</th><th>Men: sedentary / moderate / heavy</th><th>Women: sedentary / moderate / heavy</th></tr></thead><tbody>
<tr><td>B1</td><td>1.4 / 1.8 / 2.3 mg</td><td>1.4 / 1.7 / 2.2 mg</td></tr>
<tr><td>B2</td><td>2.0 / 2.5 / 3.2 mg</td><td>1.9 / 2.4 / 3.1 mg</td></tr>
<tr><td>B3</td><td>14 / 18 / 23 mg</td><td>11 / 14 / 18 mg</td></tr>
<tr><td>B6</td><td>1.9 / 2.4 / 3.1 mg</td><td>1.9 / 1.9 / 2.4 mg</td></tr>
</tbody></table></div>
<h2>What RDA, EAR and upper limit mean</h2>
<ul>
<li><strong>RDA</strong> is the daily amount that covers almost every healthy person in a group. Use it to plan your own day.</li>
<li><strong>EAR</strong> is the average need. Half the group needs less and half needs more. It is lower than the RDA: 370 mg of magnesium for men, against an RDA of 440 mg.</li>
<li><strong>Upper limit</strong> is the most you should take every day without medical advice. It is not a target.</li>
</ul>
<h2>How to use this chart with a multivitamin label</h2>
<ol>
<li>Find the amount per serving, and check how many tablets make one serving.</li>
<li>Compare it with your column. Around 100% is a sensible daily dose.</li>
<li>Add up every product you take, then check the upper limit column.</li>
<li>For vitamin D in IU or magnesium "salt weight", use our <a href="/science/supplement-label-calculator/">supplement label calculator</a>.</li>
</ol>
<p>Our guide to <a href="/science/best-multivitamin-in-india/">choosing a multivitamin in India</a> covers the rest of the label. For your group, see <a href="/science/daily-vitamins-for-women-india/">daily vitamins for women</a> or <a href="/science/supplements-for-men-india/">supplements for men</a>. The <a href="/day-pack/">Super Routine Day Pack</a> gives 13 vitamins and <a href="/ingredients/trace-minerals/">7 trace minerals</a> at about 100% of the RDA for a sedentary man.</p>
<h2>Can food alone cover the RDA?</h2>
<p>For many nutrients, yes. Try your own meals in the <a href="/science/indian-food-nutrient-calculator/">Indian food nutrient calculator</a>. The common gaps are vitamin D, which comes mostly from <a href="/science/vitamin-d-sunlight-and-food-india/">sunlight</a>, vitamin B12 for vegetarians, and <a href="/science/iron-rich-foods-india/">iron</a> for women. Charts for <a href="/science/magnesium-rich-foods-india/">magnesium</a>, <a href="/science/zinc-rich-foods-india/">zinc</a> and <a href="/science/vitamin-b12-foods-vegetarian-india/">vitamin B12</a> show the best Indian foods for each.</p>
''',
 "faq": [
  ("What is the RDA of vitamin D in India?", "600 IU (15 mcg) a day for adult men and women, according to ICMR-NIN 2020. The adult upper limit is 4,000 IU a day."),
  ("What is the RDA of vitamin B12 in India?", "2.2 mcg a day for adults. Pregnant women need an extra 0.25 mcg."),
  ("What is the RDA of zinc in India?", "17 mg a day for men and about 13 mg for women. The upper limit is 40 mg a day."),
  ("What is the RDA of magnesium in India?", "440 mg a day for men and 370 mg for women, counting food and supplements. Supplements alone should stay under 350 mg a day."),
  ("Does a multivitamin with 100% RDA mean I need no other food source?", "No. A multivitamin does not replace protein, fibre and the many other compounds in food. It fills gaps."),
 ],
 "sources": [S_RDA, S_BRIEF],
},
{**D0, "path": SCI + "magnesium-rich-foods-india/", "crumb": "Magnesium Rich Foods in India",
 "about": "Magnesium in Indian foods",
 "title": "Magnesium Rich Foods in India: Vegetarian Chart by Portion",
 "description": "Magnesium rich Indian foods ranked by a normal portion: bajra, atta, rajma, spinach, almonds and til. Official ICMR-NIN data, plus a full-day example.",
 "h1": "Magnesium rich foods in India: a vegetarian chart",
 "blurb": "Bajra, atta, dals, leafy vegetables, nuts and seeds ranked by the magnesium in a normal portion, with a day that reaches the RDA.",
 "answer": f"The best everyday Indian sources of magnesium are <strong>amaranth leaves ({num(BY['C002']['mg'])} mg per 100 g), rajgira, whole grain rotis, whole dals, almonds, cashews and seeds</strong>. Men need 440 mg a day and women 370 mg. Two bajra rotis, two wheat rotis, rajma, moong dal, palak, almonds and til give about <strong>{mg_day:.0f} mg</strong>.",
 "facts": [("Men need", "440 mg/day"), ("Women need", "370 mg/day"), ("2 bajra rotis", f"{num(BY['A003']['mg']*.6)} mg"), ("White rice, 60 g", f"{num(BY['A015']['mg']*.6)} mg")],
 "body": STYLE + '''
<h2>Magnesium in Indian foods, ranked by portion</h2>
''' + rank(MG, "mg", "mg", [("Men's need", 440), ("Women's need", 370)], "") + RAW + f'''
<h2>A vegetarian day that reaches the magnesium RDA</h2>
<div class="tw"><table><thead><tr><th>Food</th><th>Magnesium</th></tr></thead><tbody>{mg_rows}<tr><td><strong>Total</strong></td><td><strong>{mg_day:.0f} mg</strong></td></tr></tbody></table></div>
<p>That is {100*mg_day/440:.0f}% of a man's requirement and {100*mg_day/370:.0f}% of a woman's, before counting rice, other vegetables and fruit.</p>
<h2>Four easy swaps</h2>
<ul>
<li><strong>White rice to bajra or jowar.</strong> 60 g of white rice has {num(BY['A015']['mg']*.6)} mg. The same weight of bajra has {num(BY['A003']['mg']*.6)} mg.</li>
<li><strong>Maida to atta.</strong> Atta has {num(BY['A019']['mg'])} mg per 100 g and maida has {num(BY['A018']['mg'])} mg. Refining removes the bran and germ, where most of the magnesium sits.</li>
<li><strong>Split dal to whole dal.</strong> Whole moong has {num(BY['B011']['mg'])} mg per 100 g and moong dal has {num(BY['B010']['mg'])} mg.</li>
<li><strong>Biscuits to nuts.</strong> 20 g of almonds adds {num(BY['H001']['mg']*.2)} mg.</li>
</ul>
<h2>How much of it do you absorb?</h2>
<p>The NIH says about 30% to 40% of the magnesium in food is absorbed. The requirement already allows for this, so you do not need to adjust the numbers. Magnesium from food is not a safety concern for healthy people. The 350 mg upper limit covers supplements only.</p>
<h2>When a supplement makes sense</h2>
<p>Start with food. If you mostly eat white rice, maida and few nuts or leafy vegetables, a modest supplement can fill the gap. Compare products by <a href="/science/elemental-magnesium-explained/">elemental magnesium</a>, and read our guides to <a href="/ingredients/magnesium-glycinate/">magnesium glycinate benefits and dosage</a> and <a href="/science/magnesium-glycinate-vs-citrate/">glycinate vs citrate</a>. People with kidney disease should not take magnesium supplements without a doctor's advice.</p>
<p>Check your own meals with the <a href="/science/indian-food-nutrient-calculator/">Indian food nutrient calculator</a>.</p>
''',
 "faq": [
  ("Which Indian food is highest in magnesium?", f"By weight, seeds lead: sunflower seeds have about {num(BY['H020']['mg'])} mg and white sesame about {num(BY['H011']['mg'])} mg per 100 g. By normal portion, amaranth leaves give the most, about {num(BY['C002']['mg'])} mg in 100 g."),
  ("Which dal has the most magnesium?", f"Lobia (cowpea) is the highest in this chart at about {num(BY['B006']['mg'])} mg per 100 g dry, followed by matki and whole moong. Masoor dal is lowest, at about {num(BY['B013']['mg'])} mg."),
  ("Is ragi rich in magnesium?", f"Yes. Ragi has about {num(BY['A010']['mg'])} mg per 100 g, more than wheat, bajra or jowar. Two ragi rotis (60 g flour) give about {num(BY['A010']['mg']*.6)} mg."),
  ("Is banana a good source of magnesium?", f"It is modest. A 100 g banana has about {num(BY['E012']['mg'])} mg, or about {100*BY['E012']['mg']/440:.0f}% of a man's need."),
 ],
 "sources": [S_IFCT, S_RDA, S_MG],
},
{**D0, "path": SCI + "zinc-rich-foods-india/", "crumb": "Zinc Rich Foods in India",
 "about": "Zinc in Indian foods",
 "title": "Zinc Rich Foods in India: Vegetarian Sources Ranked",
 "description": "Zinc rich Indian foods ranked by portion: atta, bajra, dals, paneer, cashews and til. See how close a vegetarian day gets, and how soaking dal helps.",
 "h1": "Zinc rich foods in India, with vegetarian sources ranked",
 "blurb": "Which Indian foods have the most zinc, why vegetarians absorb less of it, and simple kitchen steps that help.",
 "answer": f"Good Indian sources of zinc are <strong>whole wheat, bajra, dals, paneer, cashews, sunflower seeds and til</strong>. Men need 17 mg a day and women about 13 mg. A strong vegetarian day gives about <strong>{zn_day:.0f} mg</strong>, so zinc is harder to cover than magnesium. Soaking, sprouting and fermenting help you absorb more.",
 "facts": [("Men need", "17 mg/day"), ("Women need", "13.2 mg/day"), ("Upper limit", "40 mg/day"), ("Paneer, 50 g", f"{num(BY['L003']['zn']*.5)} mg")],
 "body": STYLE + '''
<h2>Zinc in Indian foods, ranked by portion</h2>
''' + rank(ZN, "zn", "mg", [("Men's need", 17), ("Women's need", 13.2)], "") + RAW + f'''
<h2>How close does a vegetarian day get?</h2>
<div class="tw"><table><thead><tr><th>Food</th><th>Zinc</th></tr></thead><tbody>{zn_rows}<tr><td><strong>Total</strong></td><td><strong>{zn_day:.1f} mg</strong></td></tr></tbody></table></div>
<p>This is a good day of eating, yet it gives {100*zn_day/17:.0f}% of a man's requirement and {100*zn_day/13.2:.0f}% of a woman's. Rice, vegetables and larger portions add more. A diet of mostly white rice and maida gives much less.</p>
<h2>Why plant zinc is harder to absorb</h2>
<p>Whole grains, dals, nuts and seeds contain phytate, which binds zinc in the gut. A review in the Medical Journal of Australia found two reassuring things. Vegetarians appear to adapt by absorbing and holding on to more zinc, and well-planned vegetarian diets can provide enough.</p>
<h2>Kitchen steps that help</h2>
<ul>
<li><strong>Soak</strong> dal, rajma and chana before cooking, and throw away the water.</li>
<li><strong>Sprout</strong> moong, matki and chana.</li>
<li><strong>Ferment:</strong> idli, dosa and dhokla batters.</li>
<li><strong>Choose raised breads</strong> made with yeast or sourdough when you eat bread.</li>
<li><strong>Add onion and garlic.</strong> Tufts University notes that they can make zinc from grains and dals easier to absorb.</li>
</ul>
<p>The size of the effect varies. In a 2025 human study, sprouted wheat did not significantly raise zinc absorption, so use these steps along with zinc rich foods, not in place of them.</p>
<h2>Do you need a zinc supplement?</h2>
<p>If your diet is low in the foods above, 10 to 17 mg a day is a sensible range. Do not take 50 mg or more daily without a doctor, because it can lower copper over time. See <a href="/ingredients/zinc-picolinate/">zinc picolinate: dose and timing</a>, <a href="/science/zinc-and-magnesium-together/">zinc and magnesium together</a> and the <a href="/ingredients/trace-minerals/">7 trace minerals</a> in our Day Pack.</p>
<p>Check your own meals with the <a href="/science/indian-food-nutrient-calculator/">Indian food nutrient calculator</a>.</p>
''',
 "faq": [
  ("Which vegetarian food has the most zinc in India?", f"By weight, sesame (til): white til has about {num(BY['H011']['zn'])} mg per 100 g, followed by sunflower seeds at {num(BY['H020']['zn'])} mg and cashews at {num(BY['H005']['zn'])} mg. By normal portion, rotis made from atta or bajra contribute the most, because you eat more of them."),
  ("Which fruits are rich in zinc?", f"None, really. Fruit is a poor source of zinc: a 100 g banana has about {num(BY['E012']['zn'])} mg. Rely on whole grains, dals, nuts, seeds and paneer."),
  ("Is paneer a good source of zinc?", f"Yes. 50 g of paneer has about {num(BY['L003']['zn']*.5)} mg, and it contains no phytate."),
  ("How much zinc is too much?", "The adult upper limit is 40 mg a day from food and supplements together."),
 ],
 "sources": [S_IFCT, S_RDA, S_ZN,
  ("Saunders et al. (2013), Medical Journal of Australia: Zinc and vegetarian diets", "https://www.mja.com.au/journal/2013/199/4/zinc-and-vegetarian-diets"),
  ("Tufts University Health & Nutrition Letter: increasing zinc availability from plant foods", "https://www.nutritionletter.tufts.edu/?p=1347"),
  ("Food & Function (2025): zinc absorption from sprouted and hydrothermally processed wheat in humans", "https://pubs.rsc.org/en/content/articlehtml/2025/fo/d5fo03650j")],
},
{**D0, "path": SCI + "omega-3-foods-india/", "crumb": "Omega-3 Foods in India",
 "about": "Omega-3 in Indian foods",
 "title": "Omega-3 Foods in India: Veg Sources and Indian Fish Chart",
 "description": "Omega-3 rich foods in India with real numbers: flaxseed, walnuts, mustard oil and EPA + DHA in surmai, bangda, hilsa, rohu and pomfret per 100 g.",
 "h1": "Omega-3 rich foods in India: seeds, oils and Indian fish",
 "blurb": "ALA in flaxseed, walnuts and mustard oil, plus EPA and DHA in 11 fish sold in India, from hilsa and surmai to rohu.",
 "answer": f"Vegetarian omega-3 (ALA) comes from <strong>flaxseed, walnuts and mustard oil</strong>. One tablespoon of flaxseed (10 g) has about {BY['H014']['ala']/10:.1f} g. The long-chain omega-3s, <strong>EPA and DHA</strong>, come from fish. Hilsa and surmai have over 1,000 mg per 100 g, while <strong>rohu has only about 70 mg</strong>.",
 "facts": [("ALA need", "1.6 g men, 1.1 g women"), ("EPA + DHA (EFSA)", "250 mg/day"), ("Hilsa, 100 g", "1,157 mg"), ("Rohu, 100 g", "70 mg")],
 "body": STYLE + '''
<h2>EPA and DHA in Indian fish</h2>
<p>The last column shows how much raw fish gives 250 mg of EPA + DHA, the daily intake the European Food Safety Authority considers adequate for adults.</p>
<div class="tw"><table class="rk"><thead><tr><th>Fish (100 g raw)</th><th>EPA + DHA</th><th>EPA</th><th>DHA</th><th>For 250 mg</th></tr></thead><tbody>
''' + fish_rows + '''
</tbody></table></div>
<p><small>Omega-3 in wild fish changes with season, size and place, so treat these as averages. The national tables tested each fish from a small number of Indian cities.</small></p>
<p><strong>What stands out:</strong> the popular river fish are not equal. Catla has about five times the EPA + DHA of rohu. Hilsa has the most EPA of any fish here.</p>
<h2>Vegetarian omega-3 foods, ranked by portion</h2>
<div class="tw"><table class="rk"><thead><tr><th>Food</th><th>ALA in one portion</th><th>ALA in 100 g</th></tr></thead><tbody>
''' + ala_rows() + '''
</tbody></table></div>
<p>Chia seeds are also rich in ALA, at about 5 g per 28 g according to the NIH. They are not in the Indian tables.</p>
<h2>Is flaxseed as good as fish?</h2>
<p>They do different jobs. ALA is an essential fat, and one tablespoon of flaxseed covers most of a day's need. Your body turns only a small part of ALA into EPA and DHA, so the NIH says eating EPA and DHA directly is the only practical way to raise their levels. Vegetarians can get DHA from algal oil. Our guide to <a href="/science/omega-3-for-vegetarians-india/">omega-3 for vegetarians</a> compares the options.</p>
<h2>How to eat more omega-3</h2>
<ul>
<li><strong>Grind flaxseed.</strong> Whole seeds often pass through undigested. Mix the powder into curd, atta or chutney.</li>
<li><strong>Use mustard oil for some of your cooking,</strong> within your normal oil limit.</li>
<li><strong>Curry or steam fish</strong> more often than you deep-fry it.</li>
<li><strong>Pregnant or feeding a young child?</strong> Ask your doctor which fish to choose. Large predatory fish can carry more mercury. The NIH lists salmon and sardines among the fish that are higher in omega-3 and lower in mercury.</li>
</ul>
<h2>If you rarely eat fish</h2>
<p>A fish oil or algal oil supplement is the other route. Compare the EPA + DHA line, not the "1000 mg fish oil" on the front. Our <a href="/science/supplement-label-calculator/">label calculator</a> does the maths, and <a href="/ingredients/omega-3-rtg/">rTG fish oil: EPA, DHA and dose</a> explains the forms. The <a href="/night-pack/">Super Routine Night Pack</a> has 580 mg of EPA + DHA from fish oil. Ask your doctor first if you take a blood thinner, and see <a href="/science/fish-oil-side-effects/">fish oil side effects</a> for what is common and why the dose matters.</p>
''',
 "faq": [
  ("Which Indian fish is highest in omega-3?", "Among common fish caught in India, hilsa (about 1,160 mg of EPA + DHA per 100 g) and seer fish or surmai (about 1,050 mg) lead in the Indian tables. Atlantic salmon has about 1,600 mg."),
  ("Is rohu fish rich in omega-3?", "No. Rohu has about 70 mg of EPA + DHA per 100 g. Catla has about 365 mg and sardine about 615 mg."),
  ("Which vegetarian food is richest in omega-3?", f"Flaxseed, with about {BY['H014']['ala']:.0f} g of ALA per 100 g, then walnuts with about {BY['H021']['ala']:.1f} g. Neither contains EPA or DHA."),
  ("Does ghee have omega-3?", "Very little. The Indian tables list about 0.55 g of ALA per 100 g of ghee, so a teaspoon gives almost none."),
 ],
 "sources": [S_IFCT, S_OM, ("European Food Safety Authority (2012): safety of long-chain omega-3 fatty acids", "https://www.efsa.europa.eu/en/press/news/120727")],
},
{**D0, "path": SCI + "vitamin-b12-foods-vegetarian-india/", "crumb": "Vitamin B12 Foods for Vegetarians",
 "about": "Vitamin B12 food sources for Indian vegetarians",
 "title": "Vitamin B12 Foods for Vegetarians in India: What Works",
 "description": "Vitamin B12 rich foods for vegetarians in India: how many glasses of milk you need, curd, paneer, eggs, fortified atta, and which fruits have B12 (none).",
 "h1": "Vitamin B12 foods for vegetarians in India",
 "blurb": "How much B12 is in Indian milk, curd, cheese, eggs and fortified atta, how many glasses you need, and the foods that do not work.",
 "answer": "Vegetarian foods with vitamin B12 are <strong>milk, curd, paneer, cheese, eggs and foods with B12 added</strong>. Fruits, vegetables, dals, nuts and seeds have none. Adults need 2.2 mcg a day. A 200 ml glass of milk from Pune dairies has about <strong>0.5 to 0.8 mcg</strong>, so milk alone means three or more glasses a day.",
 "facts": [("Adults need", "2.2 mcg/day"), ("Milk, 200 ml", "0.5 to 0.8 mcg"), ("Egg, 1 large", "0.5 mcg"), ("Fruits and dals", "0 mcg")],
 "body": '''
<h2>Vegetarian foods that contain vitamin B12</h2>
<div class="tw"><table><thead><tr><th>Food</th><th>Vitamin B12</th><th>Share of 2.2 mcg</th><th>Data from</th></tr></thead><tbody>
<tr><td>Milk, Pune dairies, 200 ml glass</td><td>0.5 to 0.8 mcg</td><td>23% to 35%</td><td>Pune studies, 2013 and 2019</td></tr>
<tr><td>Milk, 1 US cup (about 240 ml)</td><td>1.3 mcg</td><td>59%</td><td>NIH</td></tr>
<tr><td>Plain curd or yoghurt, 170 g</td><td>1.0 mcg</td><td>45%</td><td>NIH</td></tr>
<tr><td>Cheddar cheese, 42 g</td><td>0.5 mcg</td><td>23%</td><td>NIH</td></tr>
<tr><td>Egg, 1 large</td><td>0.5 mcg</td><td>23%</td><td>NIH</td></tr>
<tr><td>Fortified breakfast cereal, 1 serving</td><td>0.6 mcg</td><td>27%</td><td>NIH; varies by brand</td></tr>
<tr><td>Atta or rice with the +F logo</td><td>Read the label</td><td>Varies</td><td>FSSAI rules</td></tr>
</tbody></table></div>
<p><strong>Notice the milk gap.</strong> Charts that use US data show more B12 per glass. When researchers in Pune measured milk from 12 local sources, they found 2.5 to 3.85 mcg per litre, which is well under the US value.</p>
<h2>How many glasses of milk cover your B12?</h2>
<p>At the levels measured in Pune, about <strong>three to four and a half glasses</strong> of 200 ml give 2.2 mcg. Few adults drink that much. A more realistic mix is one glass of milk, one bowl of curd and an egg or some cheese.</p>
<h2>Does milk raise B12 levels in Indian vegetarians?</h2>
<p>Yes, but slowly. Two trials from Pune tested it:</p>
<ul>
<li><strong>2013:</strong> 29 vegetarians with low B12 drank 400 ml of buffalo milk a day for 14 days. Their average blood level rose from 92.5 to 122 pmol/L.</li>
<li><strong>2019:</strong> 68 adults who eat dairy but no meat or eggs had either 400 ml of milk a day or a small B12 capsule with the same dose, for four weeks. Both improved B12 status by similar amounts. Neither brought it back to normal.</li>
</ul>
<p>So milk is a good way to maintain B12. If a blood test already shows you are low, food alone is slow. Ask your doctor about a proper treatment dose.</p>
<h2>Foods that do not work, whatever you have read</h2>
<ul>
<li><strong>Fruits, including banana and apple:</strong> no B12. The NIH lists banana at zero.</li>
<li><strong>Spinach, beetroot, mushrooms, dals, nuts and seeds:</strong> not a dependable source. The NIH says plant foods have no vitamin B12 unless it is added.</li>
<li><strong>Sprouts, idli and other fermented foods:</strong> healthy, but do not rely on them for B12.</li>
</ul>
<h2>Look for the +F logo</h2>
<p>FSSAI lets makers add vitamin B12, iron and folic acid to atta and rice. These packs carry a <strong>+F</strong> mark. Fortified milk and oil carry the same mark, but their added vitamins are A and D, not B12.</p>
<h2>Do vegans and light dairy eaters need a supplement?</h2>
<p>If you eat no dairy or eggs, yes: a fortified food or supplement is the only dependable source. If you have dairy most days, a small daily dose near 2.2 mcg is a simple safety net. Read about <a href="/ingredients/vitamin-b12-methylcobalamin/">methylcobalamin vs cyanocobalamin</a>, <a href="/science/low-b12-signs-in-vegetarians/">signs of low B12 and which tests to ask for</a>, <a href="/science/vitamin-b12-tablets-vs-injections/">whether B12 tablets work as well as injections</a>, and <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take B12</a>. The <a href="/day-pack/">Super Routine Day Pack</a> has 2.2 mcg of vitamin B12.</p>
''',
 "faq": [
  ("Which fruit is rich in vitamin B12?", "None. Fruits do not contain vitamin B12. Vegetarian sources are milk, curd, paneer, cheese, eggs and foods with B12 added."),
  ("Which vegetarian food has the highest vitamin B12?", "Per normal serving, dairy: a bowl of curd (170 g) has about 1.0 mcg and a glass of milk about 0.5 to 1.3 mcg, depending on the milk. Some fortified foods have more, so check the label."),
  ("Is paneer rich in vitamin B12?", "Paneer is made from milk, so it contains some. We did not find a reliable measurement for Indian paneer, so we do not give a number."),
  ("How can I increase vitamin B12 quickly as a vegetarian?", "Get a blood test first. If you are low, a doctor can prescribe tablets or injections, which act faster than food. Milk, curd and fortified foods then help you stay there."),
 ],
 "sources": [
  S_B12,
  ("Naik et al. (2013), Nutrition Journal: daily milk intake improves vitamin B12 status in young vegetarian Indians", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3851996/"),
  ("Mahalle et al. (2019), Nutrients: bioavailability of synthetic B12 and B12 in cow and buffalo milk in lactovegetarian Indians", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6412291"),
  ("FSSAI: fortified food and the +F logo", "https://fssai.gov.in/cms/fortified-food.php"), S_RDA],
},
{**D0, "path": SCI + "iron-rich-foods-india/", "crumb": "Iron Rich Foods in India",
 "published": "2026-12-29", "modified": "2026-12-29", "reviewed": "2026-12-29",
 "about": "Iron in Indian foods",
 "title": "Iron Rich Foods in India: Vegetarian Chart by Portion",
 "description": "Iron rich Indian foods ranked by a normal portion: methi, chaulai, bajra, rajgira, dals and til. ICMR-NIN data, a vegetarian day and how to absorb more.",
 "h1": "Iron rich foods in India: a vegetarian chart by portion",
 "blurb": "Methi, chaulai, bajra, rajgira, dals and til ranked by the iron in a normal portion, plus the tea habit that cuts absorption.",
 "answer": f"The best everyday Indian sources of iron are <strong>green leafy vegetables such as methi and chaulai, bajra, rajgira, ragi, kulith, soya and other whole dals, and til</strong>. 100 g of methi leaves has about {num(BY['C020']['fe'])} mg. Women need <strong>29 mg a day</strong> and men 19 mg (ICMR-NIN). A well-chosen vegetarian day gives about <strong>{fe_day:.0f} mg</strong>, so for women the gap is real. Eat these foods with vitamin C, and keep tea away from meals.",
 "facts": [("Women need", "29 mg/day"), ("Men need", "19 mg/day"), ("Upper limit", "45 mg/day"), ("Methi, 100 g", f"{num(BY['C020']['fe'])} mg")],
 "body": STYLE + '''
<p>Most iron food lists give values per 100 g, which makes til and garden cress seeds look like the answer. Nobody eats 100 g of til. This chart ranks foods by a <strong>normal home portion</strong>, using the official Indian Food Composition Tables from ICMR-National Institute of Nutrition.</p>
<h2>Iron in Indian foods, ranked by portion</h2>
''' + rank(FE, "fe", "mg", [("Women's need", 29), ("Men's need", 19)], "") + RAW + f'''
<h2>Three foods that are weaker than their reputation</h2>
<ul>
<li><strong>Beetroot.</strong> 50 g has about {num(BY['F001']['fe']*.5)} mg, less than one tenth of a bowl of methi. Its red colour has nothing to do with iron.</li>
<li><strong>Spinach (palak).</strong> A fair source at {num(BY['C033']['fe'])} mg per 100 g, but methi ({num(BY['C020']['fe'])} mg), chaulai ({num(BY['C002']['fe'])} mg) and sarson ({num(BY['C026']['fe'])} mg) give the same or more.</li>
<li><strong>Dates.</strong> 30 g of dry dates has about {num(BY['E018']['fe']*.3)} mg. Helpful, but a katori of kala chana gives more with far less sugar.</li>
</ul>
<h2>A vegetarian day: how close does it get?</h2>
<div class="tw"><table><thead><tr><th>Food</th><th>Iron</th></tr></thead><tbody>{fe_rows}<tr><td><strong>Total</strong></td><td><strong>{fe_day:.1f} mg</strong></td></tr></tbody></table></div>
<p>This is a well-chosen day, yet it gives {100*fe_day/19:.0f}% of a man's requirement and only {100*fe_day/29:.0f}% of a woman's. Swap the bajra rotis for 60 g of white rice and the methi for 100 g of potato, and the total falls by about {BY['A003']['fe']*.6 + BY['C020']['fe'] - BY['A015']['fe']*.6 - BY['F006']['fe']:.0f} mg. Check your own meals in the <a href="/science/indian-food-nutrient-calculator/">Indian food nutrient calculator</a>.</p>
<h2>Why the iron on your plate is not the iron you absorb</h2>
<p>Plant foods contain only non-haem iron. Meat, fish and poultry also contain haem iron, which the body absorbs more easily. The NIH says people absorb about 14% to 18% of the iron in mixed diets and only <strong>5% to 12% from vegetarian diets</strong>. For this reason it estimates that vegetarians need about 1.8 times as much iron as people who eat meat.</p>
<p>Phytate in whole grains and dals, and polyphenols in many plant foods, reduce absorption. Vitamin C, and meat or fish in the same meal, increase it.</p>
<h2>Tea and coffee with meals: the habit that matters most</h2>
<p>In a study using radio-labelled iron, drinking black tea with a bread meal cut iron absorption by <strong>79% to 94%</strong> compared with water. Coffee, cocoa and herbal teas also reduced it, and adding milk to tea or coffee made little or no difference. A review of the evidence advises people at risk of low iron to drink tea <strong>between meals</strong> rather than with them, and to add vitamin C to meals.</p>
<p>In practice: have your chai an hour before or after breakfast and lunch, not with them.</p>
<h2>Vitamin C foods to pair with iron</h2>
<div class="tw"><table><thead><tr><th>Food</th><th>Vitamin C in one portion</th></tr></thead><tbody>{vc_rows}</tbody></table></div>
<p>A squeeze of lemon on dal or sabzi also adds vitamin C; lemon is not in our data table, so we give no number. Heat destroys some vitamin C, so raw guava, orange or a fresh salad at the same meal works best.</p>
<h2>Kitchen steps that help</h2>
<ul>
<li><strong>Combine</strong> an iron food and a vitamin C food at the same meal: rajma with salad, methi paratha with a guava, poha with lemon and green peas.</li>
<li><strong>Soak, sprout or ferment</strong> dals and grains. Our <a href="/science/zinc-rich-foods-india/">zinc rich foods guide</a> explains how this helps with phytate.</li>
<li><strong>Space calcium.</strong> Calcium may reduce iron absorption, so do not take a calcium tablet with your most iron-rich meal. Our chart of <a href="/science/calcium-rich-foods-india/">calcium rich Indian foods</a> shows where else to get it.</li>
<li><strong>If you eat fish or eggs</strong>, adding them to a meal of dal and grains helps the plant iron too.</li>
</ul>
<h2>When food is not enough, and who should be careful</h2>
<p>Women with heavy periods, pregnant women, frequent blood donors and vegetarians are the groups most likely to run short. If you feel unusually tired or breathless, ask your doctor for a haemoglobin and ferritin test before you buy iron tablets. Iron is not a just-in-case supplement:</p>
<ul>
<li>The adult upper limit is <strong>45 mg a day</strong>. Supplement doses at that level often cause nausea and constipation.</li>
<li>People with haemochromatosis (iron overload) should not take iron or vitamin C supplements.</li>
<li>Iron lowers the absorption of thyroid medicine (levothyroxine), so keep them at least 4 hours apart. Acid-reducing medicines (PPIs) lower iron absorption.</li>
<li><strong>Keep iron tablets away from children.</strong> Accidental iron overdose is a leading cause of fatal poisoning in children under 6.</li>
</ul>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> deliberately contains <strong>no iron</strong>, because many people, including most men, do not need extra. Our guide to <a href="/science/daily-vitamins-for-women-india/">daily vitamins for women in India</a> covers iron, folate and calcium together, and <a href="/science/best-multivitamin-in-india/">how to choose a multivitamin</a> explains when one with iron makes sense. Every daily need is in the <a href="/science/indian-rda-chart/">Indian RDA chart</a>.</p>
''',
 "faq": [
  ("Which Indian food has the most iron?", f"By normal portion, green leafy vegetables lead: 100 g of methi leaves has about {num(BY['C020']['fe'])} mg and chaulai about {num(BY['C002']['fe'])} mg. By weight, garden cress seeds (about {num(BY['H008']['fe'])} mg per 100 g) and til (about {num(BY['H011']['fe'])} mg) are highest, but we eat them in small amounts."),
  ("Which dal has the most iron?", f"Kulith (horse gram) is highest in this chart at about {num(BY['B012']['fe'])} mg per 100 g dry, followed by soya bean, matki and masoor dal. Toor dal and moong dal have about {num(BY['B021']['fe'])} mg."),
  ("Is beetroot good for iron?", f"Not really. Beetroot has about {num(BY['F001']['fe'])} mg per 100 g, far less than methi, bajra or dals."),
  ("Should I stop drinking tea to get more iron?", "You do not have to stop. Drink it between meals instead of with them. In a study, black tea taken with a meal cut iron absorption by 79% to 94%, and milk in the tea did not prevent this."),
 ],
 "sources": [S_IFCT, S_BRIEF, S_FE,
  ("Hurrell, Reddy and Cook (1999), British Journal of Nutrition: inhibition of non-haem iron absorption by polyphenol-containing beverages", "https://doi.org/10.1017/S0007114599000537"),
  ("Zijp, Korver and Tijburg (2000), Critical Reviews in Food Science and Nutrition: effect of tea and other dietary factors on iron absorption", "https://doi.org/10.1080/10408690091189194")],
},
{**D0, "path": SCI + "calcium-rich-foods-india/", "crumb": "Calcium Rich Foods in India",
 "published": "2026-12-30", "modified": "2026-12-30", "reviewed": "2026-12-30",
 "about": "Calcium in Indian foods",
 "title": "Calcium Rich Foods in India: Vegetarian Chart by Portion",
 "description": "Calcium rich Indian foods ranked by a normal portion: milk, paneer, ragi, methi, drumstick leaves and til, and why palak calcium is poorly absorbed.",
 "h1": "Calcium rich foods in India: a vegetarian chart by portion",
 "blurb": "Paneer, milk, ragi, methi, drumstick leaves and til ranked by the calcium in a normal portion, and why palak is a poor source.",
 "answer": f"The best everyday Indian sources of calcium are <strong>milk, curd and paneer, ragi, low-oxalate greens such as methi and drumstick leaves, and til</strong>. 50 g of paneer has about {num(BY['L003']['ca']*.5)} mg and 60 g of ragi about {num(BY['A010']['ca']*.6)} mg. Adults need <strong>1,000 mg a day</strong> (ICMR-NIN). Palak and chaulai look rich on paper, but most of their calcium is locked up by oxalate and poorly absorbed.",
 "facts": [("Adults need", "1,000 mg/day"), ("Upper limit", "2,500 mg/day (2,000 mg over 50)"), ("Paneer, 50 g", f"{num(BY['L003']['ca']*.5)} mg"), ("Ragi, 60 g", f"{num(BY['A010']['ca']*.6)} mg")],
 "body": STYLE + '''
<p>Most calcium lists rank foods per 100 g, which puts til and khoa at the top. Nobody eats 100 g of til. This chart ranks foods by a <strong>normal home portion</strong>, using the official Indian Food Composition Tables from ICMR-National Institute of Nutrition, and then asks the question most lists skip: how much of that calcium does your body actually absorb?</p>
<h2>Calcium in Indian foods, ranked by portion</h2>
''' + rank(CA, "ca", "mg", [("Daily need", 1000)], "") + RAW + f'''
<h2>Why palak is a poor calcium source (and methi is a good one)</h2>
<p>Some leafy vegetables contain a lot of oxalate, which binds calcium into a form the gut cannot absorb. In a controlled study, people absorbed <strong>27.6% of the calcium from milk but only 5.1% from spinach</strong>, with the same amount of calcium in each meal. Kale, a low-oxalate green, was absorbed at least as well as milk in a later study by the same team.</p>
<p>A study of 11 leafy vegetables grown in India found that <strong>spinach, green and purple amaranth (chaulai, math) and colocasia leaves were high in oxalate</strong>, while <strong>methi, drumstick leaves, curry leaves, shepu, coriander, radish leaves and onion stalks</strong> contained only the insoluble form, at lower levels. So:</p>
<div class="tw"><table><thead><tr><th>Leafy vegetable</th><th>Calcium per 100 g (IFCT)</th><th>Oxalate</th><th>As a calcium source</th></tr></thead><tbody>
<tr><td>Methi leaves</td><td>{num(BY['C020']['ca'])} mg</td><td>Lower, insoluble only</td><td>Good</td></tr>
<tr><td>Drumstick leaves (moringa)</td><td>{num(BY['C019']['ca'])} mg</td><td>Lower, insoluble only</td><td>Good</td></tr>
<tr><td>Amaranth leaves (chaulai)</td><td>{num(BY['C002']['ca'])} mg</td><td>High</td><td>Poor despite the high number</td></tr>
<tr><td>Spinach (palak)</td><td>{num(BY['C033']['ca'])} mg</td><td>High</td><td>Poor: about 5% absorbed</td></tr>
</tbody></table></div>
<p>Palak and chaulai are still worth eating for folate, iron and fibre. Just do not count on their calcium. The Indian study also found that adding milk or another calcium source to the mix reduced the oxalate available for absorption, so palak paneer is a better pairing than it looks.</p>
<h2>A vegetarian day: how close does it get?</h2>
<div class="tw"><table><thead><tr><th>Food</th><th>Calcium</th></tr></thead><tbody>{ca_rows}<tr><td><strong>Total</strong></td><td><strong>{ca_day:,.0f} mg</strong></td></tr></tbody></table></div>
<p>This day reaches about {100*ca_day/1000:.0f}% of the 1,000 mg requirement. Take away the glass of milk and the paneer and it falls to about <strong>{ca_day-ca_dairy:,.0f} mg</strong>. That is why people who skip dairy are the ones most likely to fall short. Without dairy, the strongest swaps are ragi, methi or drumstick leaves, til, kulith and soya. Try your own meals in the <a href="/science/indian-food-nutrient-calculator/">Indian food nutrient calculator</a>.</p>
<h2>How to absorb more of the calcium you eat</h2>
<ul>
<li><strong>Spread it across the day.</strong> The NIH says the body absorbs a smaller share as the amount rises: about 36% of a 300 mg dose but 28% of a 1,000 mg dose. Milk at breakfast and paneer at dinner beats both at one meal.</li>
<li><strong>Get your vitamin D.</strong> Your body needs vitamin D to absorb calcium well. Many Indians are low; our guide to <a href="/science/vitamin-d-sunlight-and-food-india/">vitamin D from sunlight and food in India</a> explains why.</li>
<li><strong>Choose low-oxalate greens</strong> for calcium, as in the table above.</li>
<li><strong>Keep calcium and iron tablets apart.</strong> Calcium might reduce iron absorption, so some experts suggest taking them at different times of day. See <a href="/science/iron-rich-foods-india/">iron rich foods in India</a>.</li>
</ul>
<h2>Calcium tablets: when food is not enough</h2>
<p>If you eat little dairy, or your doctor has found low bone density, a supplement may help. Points from the NIH fact sheets:</p>
<ul>
<li><strong>Calcium carbonate</strong> is 40% calcium and is best taken with a meal. <strong>Calcium citrate</strong> is 21% calcium and can be taken with or without food; it suits people with low stomach acid.</li>
<li>Take <strong>500 mg or less at a time</strong>. If you need 1,000 mg from tablets, split it into two doses.</li>
<li>Gas, bloating and constipation are the common side effects, more often with carbonate.</li>
<li>Count food and tablets together. The NIH upper limit is <strong>2,500 mg a day for adults up to 50 and 2,000 mg after 50</strong>. Higher supplement intakes may raise the risk of kidney stones.</li>
</ul>
<h2>Who should be careful with calcium supplements</h2>
<ul>
<li><strong>Thyroid medicine (levothyroxine):</strong> keep it at least 4 hours away from calcium carbonate.</li>
<li><strong>Quinolone antibiotics</strong> such as ciprofloxacin: take them 2 hours before or 2 hours after calcium.</li>
<li><strong>Lithium</strong> and the HIV medicine <strong>dolutegravir</strong> also interact with calcium; ask your doctor.</li>
<li>If you have had kidney stones or high blood calcium, ask a doctor before taking calcium tablets.</li>
</ul>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> contains <strong>no calcium</strong>: 1,000 mg will not fit in a sachet with 20 other nutrients, and food does it better for most people. Read <a href="/science/daily-vitamins-for-women-india/">daily vitamins for women in India</a> for calcium, iron and folate together, or check every daily need in the <a href="/science/indian-rda-chart/">Indian RDA chart</a>. For other minerals, see <a href="/science/magnesium-rich-foods-india/">magnesium rich foods</a> and <a href="/science/zinc-rich-foods-india/">zinc rich foods</a>.</p>
''',
 "faq": [
  ("Which Indian food has the most calcium?", f"By normal portion, paneer and milk lead: 50 g of paneer has about {num(BY['L003']['ca']*.5)} mg and a 200 ml glass of cow milk about {num(BY['L002']['ca']*2)} mg. Among plant foods, ragi, methi, drumstick leaves and til are the strongest."),
  ("Is ragi a good source of calcium?", f"Yes. Ragi has about {num(BY['A010']['ca'])} mg per 100 g, far more than wheat atta (about {num(BY['A019']['ca'])} mg). Ragi rotis or porridge made with 60 g of flour give about {num(BY['A010']['ca']*.6)} mg."),
  ("Is palak rich in calcium?", "On paper, yes, but little of it is absorbed. Spinach is high in oxalate, and in a controlled study people absorbed about 5% of its calcium against about 28% from milk. Methi and drumstick leaves are better choices."),
  ("How can I get 1,000 mg of calcium without milk?", f"Combine ragi, methi or drumstick leaves, til, kulith and soya through the day. Our sample day without milk and paneer gives about {ca_day-ca_dairy:,.0f} mg, so many people who avoid dairy need a calcium-fortified food or a supplement. Ask your doctor which suits you."),
 ],
 "sources": [S_IFCT, S_BRIEF, S_CA, S_CA_C,
  ("Heaney, Weaver and Recker (1988), American Journal of Clinical Nutrition: calcium absorbability from spinach", "https://doi.org/10.1093/ajcn/47.4.707"),
  ("Heaney and Weaver (1990), American Journal of Clinical Nutrition: calcium absorption from kale", "https://doi.org/10.1093/ajcn/51.4.656"),
  ("Radek and Savage (2008), International Journal of Food Sciences and Nutrition: oxalates in some Indian green leafy vegetables", "https://doi.org/10.1080/09637480701791176"),
  S_FE],
},
]
