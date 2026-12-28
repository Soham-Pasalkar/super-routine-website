"""One-off: builds tools/ifct_foods.json from the Indian Food Composition Tables 2017 (ICMR-NIN).
Usage: python3 -B tools/make_foods.py <path to @ifct2017/compositions/index.csv>   (npm i @ifct2017/compositions)"""
import csv, json, os, sys
F = [  # code, name shown, group, usual portion in g (raw / as sold)
("A019","Whole wheat flour (atta)","Grains",60),("A003","Bajra (pearl millet)","Grains",60),("A005","Jowar (sorghum)","Grains",60),("A010","Ragi (nachni, finger millet)","Grains",60),
("A015","White rice","Grains",60),("A013","Brown rice","Grains",60),("A011","Poha (rice flakes)","Grains",50),("A022","Rava (suji, semolina)","Grains",50),("A018","Maida (refined flour)","Grains",60),("A002","Rajgira (amaranth seed)","Grains",40),("A009","Quinoa","Grains",50),("A017","Kodo millet (varagu)","Grains",60),
("B001","Chana dal","Dals and beans",30),("B002","Kala chana (whole Bengal gram)","Dals and beans",30),("B021","Toor dal","Dals and beans",30),("B010","Moong dal","Dals and beans",30),("B011","Whole moong","Dals and beans",30),("B013","Masoor dal","Dals and beans",30),("B003","Urad dal","Dals and beans",30),("B020","Rajma, red","Dals and beans",30),("B006","Lobia (chawli, cowpea)","Dals and beans",30),("B016","Matki (moth bean)","Dals and beans",30),("B012","Kulith (horse gram)","Dals and beans",30),("B025","Soya bean","Dals and beans",30),("B017","Dry peas","Dals and beans",30),
("C033","Spinach (palak)","Leafy vegetables",100),("C020","Methi leaves","Leafy vegetables",100),("C002","Amaranth leaves (chaulai, math)","Leafy vegetables",100),("C019","Drumstick leaves","Leafy vegetables",50),("C026","Mustard leaves (sarson)","Leafy vegetables",100),("C015","Cabbage","Leafy vegetables",100),
("H001","Almonds","Nuts and seeds",20),("H005","Cashews","Nuts and seeds",20),("H012","Peanuts","Nuts and seeds",30),("H021","Walnuts","Nuts and seeds",20),("H018","Pistachios","Nuts and seeds",20),("H011","Sesame (til), white","Nuts and seeds",10),("H014","Flaxseed (alsi)","Nuts and seeds",10),("H020","Sunflower seeds","Nuts and seeds",15),("H008","Garden cress seeds (halim)","Nuts and seeds",5),("H013","Mustard seeds","Nuts and seeds",5),("H006","Dry coconut","Nuts and seeds",10),
("L002","Cow milk","Dairy and eggs",200),("L001","Buffalo milk","Dairy and eggs",200),("L003","Paneer","Dairy and eggs",50),("L004","Khoa (mawa)","Dairy and eggs",30),("M004","Egg, boiled","Dairy and eggs",50),
("N003","Chicken breast","Fish and meat",100),("P071","Indian sardine (mathi, tarli)","Fish and meat",100),("P034","Indian mackerel (bangda)","Fish and meat",100),("S006","Rohu","Fish and meat",100),("P017","Hilsa","Fish and meat",100),
]
N = [("protein","protcnt",1,"g"),("mg","mg",1e3,"mg"),("zn","zn",1e3,"mg"),("fe","fe",1e3,"mg"),("ca","ca",1e3,"mg"),("fol","folsum",1e6,"mcg"),("vc","vitc",1e3,"mg"),("fibre","fibtg",1,"g"),("ala","f18d3n3",1,"g"),("epa","f20d5n3",1e3,"mg"),("dha","f22d6n3",1e3,"mg")]
R = list(csv.reader(open(sys.argv[1], encoding="utf-8")))
H = [h.split(";")[-1].strip() for h in R[0]]
D = {r[0]: dict(zip(H, r)) for r in R[1:]}
EXTRA = [["E012", "Banana", "Fruit and vegetables", 100], ["E028", "Guava", "Fruit and vegetables", 100], ["E047", "Orange", "Fruit and vegetables", 100], ["E049", "Papaya", "Fruit and vegetables", 150], ["E039", "Mango, kesar", "Fruit and vegetables", 150], ["E018", "Dates, dry", "Fruit and vegetables", 30], ["F006", "Potato", "Fruit and vegetables", 100], ["F013", "Sweet potato", "Fruit and vegetables", 100], ["D076", "Tomato", "Fruit and vegetables", 50], ["F003", "Carrot, red", "Fruit and vegetables", 50], ["D036", "Cauliflower", "Fruit and vegetables", 100], ["D056", "Bhindi (okra)", "Fruit and vegetables", 100], ["D061", "Green peas, fresh", "Fruit and vegetables", 50], ["D033", "Capsicum, green", "Fruit and vegetables", 50], ["F001", "Beetroot", "Fruit and vegetables", 50]]
def fl(x):
    try: return float(x)
    except ValueError: return 0.0
out = []
for c, name, g, por in F + EXTRA:
    d = D[c]
    out.append({"code": c, "name": name, "ifct": d["name"], "group": g, "portion": por, **{k: float("%.3g" % (fl(d[col]) * m)) for k, col, m, _ in N}})
json.dump(out, open(os.path.join(os.path.dirname(__file__), "ifct_foods.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(out))
