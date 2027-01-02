# Content for the Super Routine content pages. Edit here, then run: python3 tools/build_pages.py
# Rules: structure/function wording only ("supports", "contributes to"), never disease claims
# ("treats", "cures", "prevents"). Every dose/safety fact needs a source in the page's sources list.

SITE = "https://www.superroutine.in"

AUTHOR = {
    "name": "Shubham Pasalkar",
    "title": "Founder",
    "knows": ["Dietary supplements", "Nutrition", "Supplement formulation"],
}

ODS = "https://ods.od.nih.gov/factsheets/"
S_MG = ("NIH Office of Dietary Supplements: Magnesium fact sheet", ODS + "Magnesium-HealthProfessional/")
S_ZN = ("NIH Office of Dietary Supplements: Zinc fact sheet", ODS + "Zinc-HealthProfessional/")
S_D = ("NIH Office of Dietary Supplements: Vitamin D fact sheet", ODS + "VitaminD-HealthProfessional/")
S_K = ("NIH Office of Dietary Supplements: Vitamin K fact sheet", ODS + "VitaminK-HealthProfessional/")
S_B12 = ("NIH Office of Dietary Supplements: Vitamin B12 fact sheet", ODS + "VitaminB12-HealthProfessional/")
S_OM = ("NIH Office of Dietary Supplements: Omega-3 fatty acids fact sheet", ODS + "Omega3FattyAcids-HealthProfessional/")
S_ASH = ("NIH Office of Dietary Supplements: Ashwagandha fact sheet", ODS + "Ashwagandha-HealthProfessional/")
S_MEL = ("NCCIH (NIH): Melatonin, what you need to know", "https://www.nccih.nih.gov/health/melatonin-what-you-need-to-know")
S_SHIL_T = ("Keller et al. (2019), Journal of the International Society of Sports Nutrition: shilajit and muscle strength",
            "https://link.springer.com/article/10.1186/s12970-019-0270-2")
S_FE = ("NIH Office of Dietary Supplements: Iron fact sheet", ODS + "Iron-HealthProfessional/")
S_CA = ("NIH Office of Dietary Supplements: Calcium fact sheet", ODS + "Calcium-HealthProfessional/")
S_HAM = ("Hamedifard et al. (2020), Lipids in Health and Disease: combined magnesium and zinc supplementation, randomised controlled trial",
         "https://link.springer.com/article/10.1186/s12944-020-01298-4")
S_NIN = ("ICMR-NIN (2020): A brief note on nutrient requirements for Indians, RDA and EAR", "https://www.nin.res.in/rdabook/brief_note.pdf")
S_MAYO_MEL = ("Mayo Clinic: Is melatonin a helpful sleep aid? What to know about side effects", "https://www.mayoclinic.org/healthy-lifestyle/adult-health/expert-answers/melatonin-side-effects/faq-20057874")
S_SHIL_W = ("WebMD: Shilajit uses, side effects and interactions", "https://www.webmd.com/vitamins-supplements/shilajit")
S_MVMS = ("NIH Office of Dietary Supplements: Multivitamin/mineral supplements fact sheet", ODS + "MVMS-HealthProfessional/")
S_CDC_FA = ("CDC: Folic acid, facts for clinicians", "https://www.cdc.gov/folic-acid/hcp/clinical-overview/index.html")
S_MULLIGAN = ("Mulligan & Licata (2010), Journal of Bone and Mineral Research: taking vitamin D with the largest meal improves absorption", "https://doi.org/10.1002/jbmr.67")
S_RONDANELLI = ("Rondanelli et al. (2011), Journal of the American Geriatrics Society: melatonin, magnesium and zinc in primary insomnia, randomised controlled trial", "https://doi.org/10.1111/j.1532-5415.2010.03232.x")
S_LOPRESTI = ("Lopresti et al. (2026), Journal of Dietary Supplements: magnesium supplementation for sleep in adults, systematic review", "https://doi.org/10.1080/19390211.2026.2719670")
S_ACS_MG = ("American Cancer Society: Magnesium for sleep, what you need to know", "https://www.cancer.org/cancer/latest-news/magnesium-for-sleep-what-you-need-to-know.html")

ING = "/ingredients/"
LINKS = {
    "d3": (ING + "vitamin-d3-k2/", "Vitamin D3 + K2", "600 IU · after breakfast"),
    "b12": (ING + "vitamin-b12-methylcobalamin/", "Vitamin B12 (methylcobalamin)", "1 mg · after breakfast"),
    "zn": (ING + "zinc-picolinate/", "Zinc Picolinate", "12 mg · after breakfast"),
    "shil": (ING + "himalayan-shilajit/", "Himalayan Shilajit", "250 mg · after breakfast"),
    "mg": (ING + "magnesium-glycinate/", "Magnesium Glycinate", "1000 mg (140 mg elemental) · night"),
    "ash": (ING + "ashwagandha-ksm-66/", "Ashwagandha KSM-66", "300 mg · night"),
    "om": (ING + "omega-3-rtg/", "Omega-3 (rTG)", "750 mg · night"),
    "mel": (ING + "melatonin/", "Melatonin", "3 mg · before bed"),
}


def cards(keys):
    return '<div class="cards">' + "".join(
        f'<a class="card" href="{LINKS[k][0]}"><strong>{LINKS[k][1]}</strong><span>{LINKS[k][2]}</span></a>'
        for k in keys) + "</div>"


def link(k, text=None):
    return f'<a href="{LINKS[k][0]}">{text or LINKS[k][1]}</a>'


DAY = ["d3", "b12", "zn", "shil"]
NIGHT = ["mg", "ash", "om", "mel"]
ING_CRUMB = [("Ingredients", "/ingredients/")]

PAGES = [
# ---------------------------------------------------------------- DAY PACK
{
 "path": "/day-pack/", "crumb": "Day Pack", "priority": "0.9", "about": "Super Routine Day Pack",
 "title": "Super Routine Day Pack: Morning Supplements D3+K2, B12, Zinc",
 "description": "The Super Routine Day Pack: vitamin D3 + K2, B12, zinc picolinate and purified shilajit in one morning sachet. Doses, forms and why they go in the morning.",
 "h1": "Super Routine Day Pack: your morning daily vitamins in one sachet",
 "answer": "The Day Pack holds four nutrients that suit the morning: <strong>vitamin D3 + K2</strong> (600 IU), <strong>vitamin B12</strong> as methylcobalamin (1 mg), <strong>zinc picolinate</strong> (12 mg) and <strong>purified Himalayan shilajit</strong> (250 mg). Take one sachet after breakfast, ideally with a meal that contains some fat.",
 "facts": [("When", "After breakfast"), ("Sachets", "30 per month"), ("Focus", "Energy · Focus · Immunity · Bone")],
 "body": f'''
<h2>What is in the Day Pack</h2>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>Form</th><th>Dose</th><th>Why it is here</th></tr></thead><tbody>
<tr><td>{link("d3","Vitamin D3 + K2")}</td><td>Cholecalciferol + K2</td><td>600 IU (15 mcg)</td><td>Contributes to normal bones, muscle function and immune function. K2 is paired with it.</td></tr>
<tr><td>{link("b12","Vitamin B12")}</td><td>Methylcobalamin</td><td>1 mg</td><td>Contributes to normal energy metabolism, red blood cell formation and nerve function.</td></tr>
<tr><td>{link("zn","Zinc")}</td><td>Zinc picolinate</td><td>12 mg</td><td>Contributes to normal immune function, skin and protein synthesis.</td></tr>
<tr><td>{link("shil","Shilajit")}</td><td>Purified resin</td><td>250 mg</td><td>Traditional Ayurvedic ingredient. Early studies look at energy and muscle fatigue.</td></tr>
</tbody></table></div>
<h2>Why these four go in the morning</h2>
<p><strong>Vitamin D and K2 are fat-soluble</strong>, so they are best taken with a meal. Breakfast is the most consistent meal for most people, which makes it easy to remember.</p>
<p><strong>Zinc is kept apart from the Night Pack's magnesium.</strong> At normal doses most people can take the two together, but very high zinc intakes can reduce magnesium absorption, and minerals compete for absorption in the gut. Splitting them across morning and night removes the question entirely. Read more in {link("zn","our zinc guide")}.</p>
<p><strong>B12 and shilajit</strong> support the day's energy metabolism, so they sit with the morning routine. Neither is a stimulant and neither contains caffeine.</p>
<h2>How to take it</h2>
<ul><li>Take one Day sachet after breakfast with water.</li><li>Take one {'<a href="/night-pack/">Night sachet</a>'} after dinner or 30–60 minutes before bed.</li><li>Do not take more than one Day sachet a day.</li><li>If you take iron tablets, antibiotics or thyroid medicine, ask your doctor or pharmacist about spacing them from the Day Pack.</li></ul>
<h2>Read the full guide for each nutrient</h2>
{cards(DAY)}
<p>Comparing options? Read our honest guide to the <a href="/science/best-supplements-to-take-in-the-morning/">best supplements to take in the morning</a>, learn <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take vitamin D3 and B12</a>, and see <a href="/science/super-routine-day-and-night-supplements/">how the Super Routine day and night sachets work</a>.</p>
''',
 "faq": [
  ("Can I take the Day Pack on an empty stomach?", "It is better after breakfast. Vitamin D and K2 absorb best with food that contains fat, and zinc can cause nausea in some people on an empty stomach."),
  ("Does the Day Pack contain caffeine?", "No. There are no stimulants in the Day Pack."),
  ("Can I take the Day Pack and Night Pack together?", "They are designed to be taken apart: Day after breakfast, Night in the evening. This keeps zinc and magnesium apart and puts melatonin at bedtime, where it belongs."),
 ],
 "sources": [S_D, S_K, S_B12, S_ZN, S_MG, S_SHIL_T],
},
# ---------------------------------------------------------------- NIGHT PACK
{
 "path": "/night-pack/", "crumb": "Night Pack", "priority": "0.9", "about": "Super Routine Night Pack",
 "title": "Super Routine Night Pack: Sleep & Recovery Supplement Sachet",
 "description": "The Super Routine Night Pack: magnesium glycinate, ashwagandha KSM-66, omega-3 rTG and 3 mg melatonin in one evening sachet. Doses, forms, timing and safety.",
 "h1": "Super Routine Night Pack: your evening supplements in one sachet",
 "answer": "The Night Pack holds four nutrients for the evening: <strong>magnesium glycinate</strong> (1000 mg, giving 140 mg elemental magnesium), <strong>ashwagandha KSM-66</strong> (300 mg), <strong>omega-3 in rTG form</strong> (750 mg) and <strong>melatonin</strong> (3 mg). Take one sachet after dinner or 30–60 minutes before bed.",
 "facts": [("When", "After dinner / before bed"), ("Sachets", "30 per month"), ("Focus", "Recovery · Sleep · Muscle · Wellness")],
 "body": f'''
<h2>What is in the Night Pack</h2>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>Form</th><th>Dose</th><th>Why it is here</th></tr></thead><tbody>
<tr><td>{link("mg","Magnesium")}</td><td>Glycinate (chelated)</td><td>1000 mg = 140 mg elemental</td><td>Contributes to normal muscle and nervous system function and to reduced tiredness.</td></tr>
<tr><td>{link("ash","Ashwagandha")}</td><td>KSM-66 root extract</td><td>300 mg</td><td>Studied for perceived stress and sleep quality, at 250–600 mg a day.</td></tr>
<tr><td>{link("om","Omega-3")}</td><td>Re-esterified triglyceride (rTG)</td><td>750 mg</td><td>EPA and DHA contribute to normal heart and brain function.</td></tr>
<tr><td>{link("mel","Melatonin")}</td><td>Melatonin</td><td>3 mg</td><td>Helps shorten the time it takes to fall asleep and eases jet lag.</td></tr>
</tbody></table></div>
<h2>Why these four go at night</h2>
<p><strong>Melatonin only makes sense before bed.</strong> It signals to the body clock that it is night, so it has to be taken in the evening. Taken in the morning it can cause daytime drowsiness.</p>
<p><strong>Magnesium glycinate</strong> pairs magnesium with glycine, an amino acid, and is gentle on the stomach. Many people take magnesium as part of a wind-down routine, and the glycinate form is less likely to have a laxative effect than oxide or citrate. See {link("mg","our magnesium glycinate guide")}.</p>
<p><strong>Omega-3 with dinner.</strong> Omega-3 can be taken at any time of day. Taking it with the evening meal fits the routine and reduces fishy aftertaste for many people.</p>
<p><strong>Ashwagandha</strong> has been studied for stress and sleep, and the evening suits a calmer routine. Trials mostly lasted 8–12 weeks.</p>
<h2>How to take it</h2>
<ul><li>Take one Night sachet after dinner or 30–60 minutes before bed, with water.</li><li>Do not drive or operate machinery after taking it, because melatonin can make you drowsy.</li><li>Do not combine with other sleep aids or sedatives without asking your doctor.</li><li>Not for children, or for anyone pregnant or breastfeeding.</li></ul>
<h2>Read the full guide for each nutrient</h2>
{cards(NIGHT)}
<p>Comparing options? Read our honest guide to the <a href="/science/best-supplements-for-night/">best supplements to take at night</a>, whether you can take <a href="/science/melatonin-and-magnesium-together/">melatonin and magnesium together</a>, and the evidence on <a href="/science/magnesium-glycinate-and-ashwagandha-together/">magnesium glycinate and ashwagandha together</a>.</p>
''',
 "faq": [
  ("Can I take magnesium and melatonin together?", "Yes. They work differently: melatonin signals night to the body clock and magnesium supports normal muscle and nerve function. Both are commonly taken in the evening. Check with your doctor if you take sedatives or blood thinners."),
  ("Will the Night Pack make me groggy in the morning?", "3 mg of melatonin is a common adult dose. Some people, especially older adults, feel drowsy the next morning. If that happens, take the sachet earlier in the evening and speak to a pharmacist."),
  ("Is it safe to take every night?", "The doses are within commonly studied ranges, but long-term safety data for melatonin and ashwagandha are limited. Most ashwagandha trials lasted up to 3 months. Review your routine with your doctor if you plan to use it for longer."),
 ],
 "sources": [S_MG, S_ASH, S_OM, S_MEL],
},
# ---------------------------------------------------------------- HUB
{
 "path": "/ingredients/", "crumb": "Ingredients", "priority": "0.9", "schema_type": "CollectionPage",
 "title": "Super Routine Ingredients: 8 Daily Vitamins & Supplements",
 "description": "Exact dose, form and timing for all 8 Super Routine ingredients: D3+K2, B12, zinc, shilajit, magnesium, ashwagandha, omega-3 and melatonin.",
 "h1": "Super Routine ingredients: 8 daily vitamins and supplements, with forms, doses and timing",
 "answer": "Super Routine has eight ingredients. Four go in the <a href=\"/day-pack/\">Day Pack</a>, taken after breakfast, and four in the <a href=\"/night-pack/\">Night Pack</a>, taken in the evening. Each was chosen for a well-absorbed form and a dose within the range used in published studies.",
 "body": f'''
<div class="tw"><table><thead><tr><th>Ingredient</th><th>Form</th><th>Dose</th><th>Pack</th></tr></thead><tbody>
<tr><td>{link("d3","Vitamin D3 + K2")}</td><td>Cholecalciferol + K2</td><td>600 IU</td><td>Day</td></tr>
<tr><td>{link("b12","Vitamin B12")}</td><td>Methylcobalamin</td><td>1 mg</td><td>Day</td></tr>
<tr><td>{link("zn","Zinc")}</td><td>Picolinate</td><td>12 mg</td><td>Day</td></tr>
<tr><td>{link("shil","Shilajit")}</td><td>Purified Himalayan resin</td><td>250 mg</td><td>Day</td></tr>
<tr><td>{link("mg","Magnesium")}</td><td>Glycinate</td><td>1000 mg (140 mg elemental)</td><td>Night</td></tr>
<tr><td>{link("ash","Ashwagandha")}</td><td>KSM-66 root extract</td><td>300 mg</td><td>Night</td></tr>
<tr><td>{link("om","Omega-3")}</td><td>rTG fish oil</td><td>750 mg</td><td>Night</td></tr>
<tr><td>{link("mel","Melatonin")}</td><td>Melatonin</td><td>3 mg</td><td>Night</td></tr>
</tbody></table></div>
<h2>Day Pack ingredients</h2>
{cards(DAY)}
<h2>Night Pack ingredients</h2>
{cards(NIGHT)}
<h2>Which supplements go together</h2>
<p>For combinations to avoid, read <a href="/science/supplements-not-to-take-together/">7 supplements you should not take together</a>. More guides are in our <a href="/science/">science library</a>.</p>
<h2>How our doses are set</h2>
<p>We start from the daily intake levels set by health authorities, and from the doses used in human studies. We choose forms that absorb well, such as chelated minerals, methylcobalamin and rTG omega-3. Every dose stays below the tolerable upper intake level where one exists. Every amount is printed on the pack, with no proprietary blends.</p>
''',
 "faq": [
  ("Which supplements should not be taken together?", "Some combinations compete or interact. High-dose zinc and magnesium compete for absorption, iron reduces zinc absorption, vitamin K affects warfarin, and minerals bind some antibiotics. That is why Super Routine splits zinc (Day) and magnesium (Night) and lists every interaction on each ingredient page."),
  ("Why a day and night split instead of one multivitamin?", "Timing matters for some nutrients. Melatonin belongs at bedtime, fat-soluble vitamins absorb best with a meal, and keeping zinc and magnesium apart avoids competition between them."),
 ],
 "sources": [S_MG, S_ZN, S_D, S_K, S_B12, S_OM, S_ASH, S_MEL],
},
# ---------------------------------------------------------------- MAGNESIUM
{
 "path": ING + "magnesium-glycinate/", "crumb": "Magnesium Glycinate", "crumbs": ING_CRUMB, "about": "Magnesium glycinate",
 "title": "Magnesium Glycinate: Benefits, Dose & When to Take It",
 "description": "Magnesium glycinate explained: elemental magnesium per dose, benefits, morning vs night, interactions, and how it compares with oxide and citrate.",
 "h1": "Magnesium glycinate: benefits, dose and when to take it",
 "answer": "Magnesium glycinate is magnesium bound to the amino acid glycine. It is gentle on the stomach and well absorbed. Most people take it <strong>in the evening</strong>. A 1000 mg dose gives about <strong>140 mg of elemental magnesium</strong>, well within the 350 mg daily upper limit for supplements. That is the amount in the Super Routine Night Pack.",
 "facts": [("Our dose", "1000 mg (140 mg elemental)"), ("Pack", "Night"), ("Adult RDA", "310–420 mg/day"), ("Supplement UL", "350 mg/day")],
 "body": f'''
<h2>Elemental magnesium: read this before comparing labels</h2>
<p>Labels can be confusing. "1000 mg magnesium glycinate" is the weight of the whole compound, magnesium plus glycine. Only about 14% of that weight is magnesium itself. The figure that matters is <strong>elemental magnesium</strong>: 1000 mg of glycinate gives roughly 140 mg. See <a href="/science/elemental-magnesium-explained/">elemental magnesium explained</a> for every common form.</p>
<p>The adult Recommended Dietary Allowance is 400–420 mg a day for men and 310–320 mg for women, from food and supplements combined. The upper limit for magnesium <em>from supplements</em> is 350 mg a day. 140 mg tops up a diet that falls short without going near that limit.</p>
<h2>What magnesium does</h2>
<p>Magnesium is a co-factor in more than 300 enzyme systems. It contributes to normal muscle function, normal nervous system function, energy-yielding metabolism and the reduction of tiredness and fatigue. It also helps regulate calcium movement in nerve and muscle cells.</p>
<h2>Glycinate vs oxide vs citrate</h2>
<div class="tw"><table><thead><tr><th>Form</th><th>Stomach tolerance</th><th>Typical use</th></tr></thead><tbody>
<tr><td>Glycinate (bisglycinate)</td><td>Gentle; low laxative effect</td><td>Daily top-up, evening routine</td></tr>
<tr><td>Citrate</td><td>Can loosen stools</td><td>Also used for occasional constipation</td></tr>
<tr><td>Oxide</td><td>More likely to cause loose stools; absorbed less well</td><td>Cheap tablets and antacids</td></tr>
</tbody></table></div>
<h2>When to take magnesium glycinate</h2>
<p>You can take it at any time, but most people take it <strong>in the evening</strong> with dinner or before bed. It fits a wind-down routine, and evening is when the Super Routine Night Pack is taken. Evidence that magnesium improves sleep is limited and mixed, and is strongest in people whose intake is low. We do not claim it is a sleep aid.</p>
<p>Many people pair it with melatonin; see <a href="/science/melatonin-and-magnesium-together/">melatonin and magnesium together</a> for the evidence and safety rules.</p>
<p>We keep magnesium in the Night Pack and {link("zn","zinc")} in the Day Pack. Very high zinc intakes (around 142 mg a day) have been shown to reduce magnesium absorption. Our doses are far lower, but splitting the two removes any competition. See <a href="/science/zinc-and-magnesium-together/">taking zinc and magnesium together</a>.</p>
<h2>Who should be careful</h2>
<ul>
<li><strong>Antibiotics</strong> (tetracyclines such as doxycycline; quinolones such as ciprofloxacin): take the antibiotic at least 2 hours before, or 4–6 hours after, magnesium.</li>
<li><strong>Bisphosphonates</strong> for bone health (such as alendronate): separate by at least 2 hours.</li>
<li><strong>Diuretics and long-term proton pump inhibitors</strong> (such as omeprazole) can change magnesium levels. Ask your doctor.</li>
<li><strong>Kidney disease:</strong> do not take magnesium supplements without medical advice.</li>
</ul>
<p>Magnesium sits in the Night Pack with {link("ash","ashwagandha")}, {link("om","omega-3")} and {link("mel","melatonin")}. <a href="/night-pack/">See the full Night Pack</a>.</p>
''',
 "faq": [
  ("Is magnesium glycinate better taken in the morning or at night?", "Either works, because absorption does not depend on time of day. Most people prefer the evening because it fits a wind-down routine, and that is when the Super Routine Night Pack is taken."),
  ("How much elemental magnesium is in 1000 mg of magnesium glycinate?", "About 140 mg. Glycinate is roughly 14% magnesium by weight."),
  ("Can I take magnesium glycinate every day?", "Yes, for most healthy adults, if total magnesium from supplements stays below 350 mg a day. People with kidney disease should ask their doctor first."),
  ("Is magnesium glycinate the same as bisglycinate?", "Yes. Bisglycinate means one magnesium bound to two glycine molecules, which is what most labels mean by glycinate."),
 ],
 "sources": [S_MG],
},
# ---------------------------------------------------------------- ASHWAGANDHA
{
 "path": ING + "ashwagandha-ksm-66/", "crumb": "Ashwagandha KSM-66", "crumbs": ING_CRUMB, "about": "Ashwagandha (Withania somnifera) root extract",
 "title": "Ashwagandha KSM-66: Dose (300 vs 600 mg), Timing & Safety",
 "description": "KSM-66 ashwagandha explained: doses studied (250–600 mg), when to take it, trial length, and who should avoid it (thyroid, pregnancy, liver).",
 "h1": "Ashwagandha KSM-66: dose, timing and safety",
 "answer": "KSM-66 is a full-spectrum ashwagandha extract made from the root only. Human trials have used <strong>250–600 mg a day</strong> for stress and sleep, mostly for 8–12 weeks. The Super Routine Night Pack contains <strong>300 mg</strong>, taken in the evening. Avoid it if you are pregnant or breastfeeding, or have thyroid or liver problems, unless your doctor agrees.",
 "facts": [("Our dose", "300 mg KSM-66"), ("Pack", "Night"), ("Studied range", "250–600 mg/day"), ("Typical trial length", "8–12 weeks")],
 "body": f'''
<h2>What KSM-66 is</h2>
<p>Ashwagandha (<em>Withania somnifera</em>) is an Ayurvedic herb. KSM-66 is a branded extract made from the root only and standardised to its withanolide content. Generic ashwagandha powders vary, and some include leaf. A standardised extract means each dose is consistent.</p>
<h2>What the research says</h2>
<p>Several randomised trials found that ashwagandha root extract lowered perceived stress and cortisol compared with placebo. A 2021 meta-analysis found a small but significant improvement in sleep, larger in people with insomnia. The NIH Office of Dietary Supplements notes the limits: trials are small and short, most were run in India, and the extracts differ. We describe ashwagandha as <em>studied for</em> stress and sleep, not as a treatment.</p>
<h2>300 mg vs 600 mg</h2>
<p>KSM-66 trials on sleep used 250–600 mg a day, and some found larger effects at 600 mg. We chose 300 mg so the Night Pack works alongside {link("mel","melatonin")} and {link("mg","magnesium")}, rather than relying on a single high dose. 300 mg is also the lower end of the range an international psychiatry taskforce suggested for anxiety (300–600 mg of root extract).</p>
<h2>When to take ashwagandha</h2>
<p>Trials gave it once or twice a day, morning or evening, so timing is flexible. We put it in the evening because the sleep studies are a key reason it is in the formula, and it fits a wind-down routine.</p>
<h2>Who should avoid it</h2>
<ul>
<li><strong>Pregnancy and breastfeeding:</strong> avoid. Several authorities advise against use.</li>
<li><strong>Thyroid conditions or thyroid medicine:</strong> ashwagandha can change thyroid hormone levels. Speak to your doctor.</li>
<li><strong>Liver disease:</strong> rare cases of liver injury have been reported. Stop and see a doctor if you notice yellowing skin, dark urine or abdominal pain.</li>
<li><strong>Medicines</strong> for diabetes, blood pressure, immune suppression or sedation: ashwagandha may interact with them. Ask your doctor.</li>
<li><strong>Hormone-sensitive prostate cancer:</strong> avoid unless your specialist agrees.</li>
</ul>
<p>Safety beyond about 3 months has not been well studied. If you plan to use it for longer, review it with your doctor.</p>
''',
 "faq": [
  ("Is it better to take ashwagandha in the morning or at night?", "Trials used both. Night suits a wind-down routine and the sleep studies, so it is in the Super Routine Night Pack."),
  ("What is the difference between KSM-66 and normal ashwagandha?", "KSM-66 is a root-only extract standardised to withanolides, so each dose is consistent. Generic powders vary in strength and may include leaf."),
  ("How long does ashwagandha take to work?", "Most trials measured results after 8–12 weeks of daily use."),
 ],
 "sources": [S_ASH],
},
# ---------------------------------------------------------------- OMEGA-3
{
 "path": ING + "omega-3-rtg/", "crumb": "Omega-3 (rTG)", "crumbs": ING_CRUMB, "about": "Omega-3 fatty acids (EPA and DHA)",
 "title": "Omega-3 rTG vs EE Fish Oil: Best Time to Take Omega-3",
 "description": "What rTG omega-3 is, how it compares with ethyl ester fish oil, the best time to take omega-3 (morning or night), and interactions with blood thinners.",
 "h1": "Omega-3 (rTG): form, dose and the best time to take it",
 "answer": "Omega-3 can be taken <strong>at any time of day</strong>. What matters is taking it consistently, and with a meal. The rTG (re-esterified triglyceride) form is absorbed somewhat better than the cheaper ethyl ester (EE) form. The Super Routine Night Pack contains <strong>750 mg of rTG omega-3</strong>, taken after dinner.",
 "facts": [("Our dose", "750 mg rTG"), ("Pack", "Night"), ("Form", "Re-esterified triglyceride"), ("Take with", "A meal")],
 "body": f'''
<h2>What EPA and DHA do</h2>
<p>EPA and DHA are long-chain omega-3 fats from oily fish and algae. They are built into cell membranes, especially in the brain and eyes. EPA and DHA contribute to normal heart function, and DHA contributes to normal brain function and vision. Many Indian diets, especially vegetarian ones, contain little EPA or DHA.</p>
<h2>rTG vs EE vs natural TG</h2>
<div class="tw"><table><thead><tr><th>Form</th><th>What it is</th><th>Absorption</th></tr></thead><tbody>
<tr><td>Natural triglyceride (TG)</td><td>Fish oil as it occurs in fish</td><td>Good</td></tr>
<tr><td>Ethyl ester (EE)</td><td>Concentrated by bonding fatty acids to ethanol</td><td>Somewhat lower</td></tr>
<tr><td>Re-esterified triglyceride (rTG)</td><td>Concentrated, then converted back to the triglyceride form</td><td>Somewhat higher than EE</td></tr>
</tbody></table></div>
<p>All three forms raise blood EPA and DHA. rTG gives a concentrated oil in a form closer to natural fish oil.</p>
<h2>Best time to take omega-3: morning or night?</h2>
<p>No study shows that one time of day is clearly better. Two things do matter:</p>
<ul><li><strong>Take it with a meal.</strong> Omega-3 is a fat and is handled like dietary fat, and taking it with food reduces fishy aftertaste and burps for many people.</li><li><strong>Be consistent.</strong> Blood levels build over weeks of daily use, not hours.</li></ul>
<p>We put omega-3 in the Night Pack so it is taken with dinner, usually the largest meal of the day in India. It also keeps the morning sachet small.</p>
<h2>Who should be careful</h2>
<ul>
<li><strong>Blood thinners</strong> such as warfarin: fish oil may slightly affect clotting. Tell your doctor, who may monitor your INR.</li>
<li><strong>Fish or shellfish allergy:</strong> check with your doctor before taking fish oil.</li>
<li>Common mild side effects are an unpleasant taste, heartburn, nausea and loose stools.</li>
</ul>
<p>See the rest of the <a href="/night-pack/">Night Pack</a>: {link("mg","magnesium glycinate")}, {link("ash","ashwagandha")} and {link("mel","melatonin")}.</p>
''',
 "faq": [
  ("Should I take omega-3 in the morning or at night?", "Either is fine. Take it with a meal and at the same time each day. We use dinner because it is usually the largest meal of the day."),
  ("Is rTG omega-3 better than regular fish oil?", "rTG is absorbed somewhat better than ethyl ester (EE) concentrates, and is similar to natural fish oil. All forms raise EPA and DHA levels."),
  ("Can vegetarians get EPA and DHA?", "Plant foods such as flax provide ALA, which the body converts to EPA and DHA only in small amounts. Algae oil is a vegetarian source of DHA and EPA. The Super Routine Night Pack uses fish oil."),
 ],
 "sources": [S_OM],
},
# ---------------------------------------------------------------- MELATONIN
{
 "path": ING + "melatonin/", "crumb": "Melatonin", "crumbs": ING_CRUMB, "about": "Melatonin",
 "title": "Melatonin 3 mg: When to Take It, How It Works & Safety",
 "description": "Melatonin explained: how it works, when to take 3 mg, what the evidence shows for sleep onset and jet lag, and who should not take it.",
 "h1": "Melatonin 3 mg: when to take it and how it works",
 "answer": "Melatonin is the hormone that tells the body clock it is night. Take it <strong>30–60 minutes before your usual bedtime</strong>. In studies it shortened the time to fall asleep in people with delayed sleep timing, and eased jet lag. The Super Routine Night Pack contains <strong>3 mg</strong>, a common adult dose. It is not for children or for anyone pregnant or breastfeeding.",
 "facts": [("Our dose", "3 mg"), ("Pack", "Night"), ("When", "30–60 min before bed"), ("Not for", "Children, pregnancy")],
 "body": f'''
<h2>How melatonin works</h2>
<p>The brain releases melatonin when it gets dark. It acts on MT1 and MT2 receptors in the body's master clock, which lowers alertness and shifts the body towards sleep. Bright screens late at night, irregular schedules and travel across time zones can all delay this signal.</p>
<h2>What the research shows</h2>
<ul>
<li><strong>Falling asleep:</strong> in people with delayed sleep timing, melatonin helped them fall asleep about 20–35 minutes sooner in reviewed studies, especially when combined with a fixed bedtime.</li>
<li><strong>Jet lag:</strong> studies suggest it reduces jet lag symptoms after flights both east and west.</li>
<li><strong>Chronic insomnia:</strong> evidence is weaker. Behavioural therapy (CBT-I) is the first-line approach.</li>
</ul>
<h2>When and how to take it</h2>
<p>Take the Night sachet <strong>30–60 minutes before your target bedtime</strong>, at about the same time every night, and dim screens and lights after taking it. Do not take melatonin in the morning or during the day.</p>
<h2>Why 3 mg</h2>
<p>3 mg is a widely used adult dose. Higher doses do not reliably work better and are more likely to cause next-day grogginess. Some people do well on less. If you feel drowsy the next morning, take it earlier in the evening and speak to a pharmacist.</p>
<h2>Who should not take it</h2>
<ul>
<li>Children and teenagers, unless a doctor advises it.</li>
<li>Pregnant or breastfeeding women.</li>
<li>People with epilepsy, or taking blood thinners, sedatives or immunosuppressants: ask your doctor first.</li>
<li>People with dementia: guidelines advise against it.</li>
<li>Do not drive or operate machinery after taking melatonin.</li>
</ul>
<p>Common side effects are mild: headache, dizziness, nausea and sleepiness. Long-term safety data are limited.</p>
<p>Melatonin works alongside {link("mg","magnesium glycinate")} and {link("ash","ashwagandha")} in the <a href="/night-pack/">Night Pack</a>.</p>
''',
 "faq": [
  ("How long before bed should I take melatonin?", "30–60 minutes before your usual bedtime, at the same time each night."),
  ("Can I take melatonin and magnesium together?", "Yes. They work in different ways and are commonly taken together in the evening. Check with your doctor if you take sedatives."),
  ("Is 3 mg of melatonin too much?", "3 mg is a common adult dose. Higher doses are not reliably better and can cause morning grogginess. Some people need less."),
  ("Is melatonin habit-forming?", "Melatonin is not considered habit-forming, but long-term safety has not been well studied. Use it as part of a consistent sleep routine."),
 ],
 "sources": [S_MEL],
},
# ---------------------------------------------------------------- VITAMIN D3 + K2
{
 "path": ING + "vitamin-d3-k2/", "crumb": "Vitamin D3 + K2", "crumbs": ING_CRUMB, "about": "Vitamin D3 (cholecalciferol) and vitamin K2",
 "title": "Vitamin D3 + K2 Benefits, Dosage & Best Time to Take",
 "description": "Vitamin D3 + K2 benefits explained: why 600 IU, the best time to take vitamin D3, why it pairs with K2, and the warfarin interaction to know.",
 "h1": "Vitamin D3 + K2: benefits, dose, best time to take it and why they pair",
 "answer": "Take vitamin D3 <strong>with a meal that contains some fat</strong>, ideally at the same time each day. Breakfast works well for most people. D3 is fat-soluble and absorbs best with food. The Super Routine Day Pack contains <strong>600 IU (15 mcg)</strong> of D3, which matches the adult daily recommendation, paired with vitamin K2.",
 "facts": [("Our dose", "600 IU (15 mcg) D3 + K2"), ("Pack", "Day"), ("Adult RDA", "600 IU (800 IU 70+)"), ("UL", "4,000 IU/day")],
 "body": f'''
<h2>Vitamin D3 + K2 benefits: why they matter in India</h2>
<p>The skin makes vitamin D from sunlight, but indoor work, pollution, clothing, sunscreen and darker skin all reduce it. Low vitamin D status is common in India despite the sunshine. Vitamin D contributes to the normal absorption of calcium, normal bones and teeth, normal muscle function and normal immune function.</p>
<h2>Why D3 and not D2</h2>
<p>Both forms raise blood vitamin D, but D3 (cholecalciferol) raises and maintains levels more effectively than D2 (ergocalciferol) in most studies. D3 is also the form the skin makes.</p>
<h2>Why D3 is paired with K2</h2>
<p>Vitamin D raises calcium absorption from the gut. Vitamin K is needed to activate proteins such as osteocalcin, which bind calcium into bone. Pairing the two is a common approach, though trials have not shown that the combination prevents fractures. We include K2 because both nutrients contribute to normal bones.</p>
<h2>Why 600 IU and not 60,000 IU</h2>
<p>600 IU a day is the adult Recommended Dietary Allowance (800 IU over age 70), and it is used daily to <strong>maintain</strong> levels. High-dose sachets such as 60,000 IU are given weekly by doctors to <strong>correct</strong> a diagnosed deficiency. That is treatment, not daily nutrition (see <a href="/science/vitamin-d-60000-iu-vs-daily-600-iu/">vitamin D 60,000 IU vs daily 600 IU</a>). The upper limit for adults is 4,000 IU a day. If you have been told you are deficient, follow your doctor's plan.</p>
<h2>Best time to take vitamin D3</h2>
<p>With a meal that contains some fat, at a consistent time. Breakfast is easiest to remember, which is why D3 + K2 is in the <a href="/day-pack/">Day Pack</a>.</p>
<h2>Who should be careful</h2>
<ul>
<li><strong>Warfarin or other vitamin K antagonists:</strong> vitamin K can reduce the effect of warfarin. Do not take a product with K2 without your doctor's approval.</li>
<li>Steroids, orlistat, some statins and thiazide diuretics can interact with vitamin D. Ask your doctor.</li>
<li>High calcium levels, kidney stones or sarcoidosis: ask your doctor first.</li>
</ul>
''',
 "faq": [
  ("What is the best time to take vitamin D3?", "With a meal that contains some fat, at the same time every day. Breakfast or lunch both work."),
  ("Should vitamin D3 be taken with K2?", "Many people take them together because vitamin D raises calcium absorption and vitamin K helps activate the proteins that use calcium in bone. Anyone on warfarin must speak to their doctor first."),
  ("Is 600 IU of vitamin D enough?", "600 IU is the daily recommendation for adults up to 70 and is meant to maintain normal levels. People with a diagnosed deficiency usually need a doctor-prescribed higher dose for a period."),
 ],
 "sources": [S_D, S_K],
},
# ---------------------------------------------------------------- B12
{
 "path": ING + "vitamin-b12-methylcobalamin/", "crumb": "Vitamin B12", "crumbs": ING_CRUMB, "about": "Vitamin B12 (methylcobalamin)",
 "title": "Methylcobalamin vs Cyanocobalamin: Vitamin B12 Form & Timing",
 "description": "Methylcobalamin vs cyanocobalamin explained, plus the best time to take vitamin B12, why 1 mg, and who is most at risk of low B12 in India.",
 "h1": "Vitamin B12: methylcobalamin vs cyanocobalamin, dose and timing",
 "answer": "Both <strong>methylcobalamin</strong> and <strong>cyanocobalamin</strong> raise vitamin B12 levels. Cyanocobalamin is converted in the body, while methylcobalamin is already an active form. B12 can be taken at any time, though many people take it in the morning. The Super Routine Day Pack contains <strong>1 mg (1,000 mcg) of methylcobalamin</strong>.",
 "facts": [("Our dose", "1 mg methylcobalamin"), ("Pack", "Day"), ("Adult RDA", "2.4 mcg/day"), ("UL", "None set")],
 "body": f'''
<h2>Who is most at risk of low B12</h2>
<p>B12 is found almost only in animal foods, so <strong>vegetarians and vegans</strong> are at higher risk, and that covers a large share of India. Absorption also falls with age, and with long-term use of <strong>metformin</strong> or acid-reducing medicines (proton pump inhibitors and H2 blockers). Low B12 can cause tiredness, poor concentration, and tingling in the hands and feet.</p>
<h2>What B12 does</h2>
<p>Vitamin B12 contributes to normal energy-yielding metabolism, the formation of red blood cells, normal nerve function and the reduction of tiredness and fatigue.</p>
<h2>Methylcobalamin vs cyanocobalamin</h2>
<div class="tw"><table><thead><tr><th></th><th>Methylcobalamin</th><th>Cyanocobalamin</th></tr></thead><tbody>
<tr><td>What it is</td><td>One of the two active coenzyme forms</td><td>Synthetic, stable form</td></tr>
<tr><td>In the body</td><td>Used directly</td><td>Converted to the active forms</td></tr>
<tr><td>Raises B12 levels</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Common in India</td><td>Very common in pharmacy B12 tablets</td><td>Common in multivitamins</td></tr>
</tbody></table></div>
<p>Honest summary: both work for most healthy people, and there is limited evidence that one is clearly superior. We chose methylcobalamin because it is already active and is widely used in Indian pharmacy B12 products.</p>
<h2>Why 1 mg when the RDA is only 2.4 mcg</h2>
<p>The body absorbs only a small share of a large oral dose, because the intrinsic factor pathway saturates at a few micrograms. Above that, roughly 1% is absorbed by passive diffusion. A 1 mg dose therefore delivers a useful amount even if absorption is weak. No upper limit has been set for B12, because excess is excreted.</p>
<h2>Best time to take vitamin B12</h2>
<p>B12 can be taken at any time, with or without food. We put it in the <a href="/day-pack/">Day Pack</a> because it supports energy metabolism and fits the morning routine with {link("d3","vitamin D3")} and {link("zn","zinc")}.</p>
''',
 "faq": [
  ("Is methylcobalamin better than cyanocobalamin?", "Both raise B12 levels. Methylcobalamin is an active form and cyanocobalamin is converted in the body. Evidence that one is clearly better for healthy people is limited."),
  ("What is the best time to take vitamin B12?", "Any time, with or without food. Many people take it in the morning, which is when it is in the Super Routine Day Pack."),
  ("Can I take B12 if I am on metformin?", "Metformin can lower B12 levels over time, so B12 is often recommended alongside it. Ask your doctor to check your levels."),
 ],
 "sources": [S_B12],
},
# ---------------------------------------------------------------- ZINC
{
 "path": ING + "zinc-picolinate/", "crumb": "Zinc Picolinate", "crumbs": ING_CRUMB, "about": "Zinc picolinate",
 "title": "Zinc Picolinate: Dose & Taking Zinc With Magnesium",
 "description": "Zinc picolinate explained: benefits, why 12 mg, the best time to take zinc, and whether you can take zinc and magnesium together.",
 "h1": "Zinc picolinate: dose, timing and taking it with magnesium",
 "answer": "Yes, <strong>most people can take zinc and magnesium together</strong> at normal doses. Very high zinc intakes (around 142 mg a day) can reduce magnesium absorption, so Super Routine keeps them apart anyway: <strong>12 mg of zinc picolinate</strong> in the Day Pack and magnesium in the Night Pack. Take zinc with food if it upsets your stomach.",
 "facts": [("Our dose", "12 mg"), ("Pack", "Day"), ("Adult RDA", "8–11 mg/day"), ("UL", "40 mg/day")],
 "body": f'''
<h2>What zinc does</h2>
<p>Zinc is a co-factor for hundreds of enzymes. It contributes to normal immune function, normal protein and DNA synthesis, normal skin, hair and nails, and normal fertility and reproduction. Diets heavy in cereals and legumes, which are common in India, contain phytates that reduce zinc absorption.</p>
<h2>Why picolinate</h2>
<p>Zinc picolinate is zinc bound to picolinic acid. A small early study found it raised zinc levels more than gluconate or citrate. The evidence is limited, but picolinate is a well-tolerated chelated form, and much better than poorly absorbed zinc oxide.</p>
<h2>Why 12 mg</h2>
<p>The adult RDA is 11 mg for men and 8 mg for women. 12 mg covers that need while staying far below the 40 mg upper limit. Doses of 50 mg or more a day over weeks can lower copper levels, which is why we avoid high-dose zinc.</p>
<h2>Can I take zinc and magnesium together?</h2>
<p>At normal supplement doses, yes. The interaction that has been measured involves very high zinc intake (around 142 mg a day), which reduced magnesium absorption. Super Routine still separates them, with zinc in the morning and {link("mg","magnesium glycinate")} at night, so the two minerals never compete.</p>
<p>Read the full guide: <a href="/science/zinc-and-magnesium-together/">Can you take zinc and magnesium together?</a></p>
<h2>Best time to take zinc</h2>
<ul><li>Zinc absorbs well on an empty stomach, but it can cause nausea. Taking it after breakfast, as in the <a href="/day-pack/">Day Pack</a>, is easier on the stomach.</li><li>Keep it away from <strong>iron supplements</strong> of 25 mg or more, which reduce zinc absorption.</li></ul>
<h2>Who should be careful</h2>
<ul><li><strong>Antibiotics</strong> (quinolones, tetracyclines): take the antibiotic 2 hours before, or 4–6 hours after, zinc.</li><li><strong>Penicillamine:</strong> separate by at least 1 hour.</li><li><strong>Thiazide diuretics</strong> increase zinc loss. Ask your doctor.</li></ul>
''',
 "faq": [
  ("Can you take zinc and magnesium together?", "Yes, at normal doses. Only very high zinc intakes (about 142 mg a day) have been shown to reduce magnesium absorption. Super Routine separates them anyway: zinc in the Day Pack, magnesium in the Night Pack."),
  ("What is the best time to take zinc?", "After a meal if it upsets your stomach, and away from iron supplements. In Super Routine it is taken after breakfast."),
  ("Is zinc picolinate better than zinc gluconate?", "A small study found picolinate raised zinc levels more. Evidence is limited, but both are well absorbed compared with zinc oxide."),
 ],
 "sources": [S_ZN, S_MG],
},
# ---------------------------------------------------------------- SHILAJIT
{
 "path": ING + "himalayan-shilajit/", "crumb": "Himalayan Shilajit", "crumbs": ING_CRUMB, "about": "Purified shilajit",
 "title": "Shilajit: Best Time to Take It, Dose & Heavy Metal Testing",
 "description": "Shilajit explained: best time to take it (morning or night), the 250 mg dose, what studies show, and why heavy-metal-tested resin matters.",
 "h1": "Himalayan shilajit: best time to take it, dose and purity",
 "answer": "Shilajit is traditionally taken <strong>in the morning</strong>, which is how it is used in the Super Routine Day Pack: <strong>250 mg of purified resin</strong> after breakfast. Human research is early and small. The most important thing is purity: raw shilajit can contain heavy metals, so only purified, third-party-tested shilajit should be used.",
 "facts": [("Our dose", "250 mg purified"), ("Pack", "Day"), ("Studied range", "250–500 mg/day"), ("Must have", "Heavy-metal testing")],
 "body": f'''
<h2>What shilajit is</h2>
<p>Shilajit is a sticky, tar-like resin that seeps from rocks in the Himalayas. It forms over centuries from decomposed plant matter and has been used in Ayurveda for vitality for a very long time. It is rich in fulvic acid, along with compounds called dibenzo-alpha-pyrones and trace minerals.</p>
<h2>What the research shows</h2>
<p>Human research is limited. In a 2019 trial, recreationally active men took 250 mg or 500 mg of purified shilajit a day for 8 weeks. The higher dose was linked to better retention of muscle strength after a fatiguing exercise test. Other small studies have looked at energy and male hormone levels. These are early findings in small groups, so we describe shilajit as a traditional ingredient that is being studied for energy and stamina, not as a proven treatment.</p>
<h2>Shilajit: morning or night?</h2>
<p>Traditional use and most brands favour the <strong>morning</strong>, because shilajit is used for energy and vitality. There is no clinical evidence that one time is better, so consistency matters more. In Super Routine it is taken after breakfast in the <a href="/day-pack/">Day Pack</a>, with {link("d3","vitamin D3 + K2")}, {link("b12","B12")} and {link("zn","zinc")}.</p>
<h2>Purity: the part that matters most</h2>
<p>Raw or poorly processed shilajit can contain <strong>lead, arsenic, mercury and cadmium</strong>, along with fungal contamination. Our specification for shilajit is no detectable lead, arsenic, mercury, cadmium or thallium. Each batch will be tested by an independent laboratory before release, and the results will be published on this site. To check any brand's report, see <a href="/science/shilajit-lab-report-heavy-metals/">how to read a shilajit lab report for heavy metals</a>.</p>
<h2>Who should avoid it</h2>
<ul><li>Pregnant or breastfeeding women, and children.</li><li>Anyone with a medical condition, or taking any medicine: ask your doctor first.</li><li>Stop taking it and see a doctor if you notice any unusual symptoms.</li></ul>
''',
 "faq": [
  ("Should shilajit be taken in the morning or at night?", "Traditionally in the morning, because it is used for energy and vitality. No study shows one time is better. In Super Routine it is in the morning Day Pack."),
  ("How much shilajit should I take?", "Human studies have used 250–500 mg a day of purified shilajit. Super Routine contains 250 mg."),
  ("Is shilajit safe?", "Only purified, lab-tested shilajit should be used, because raw resin can contain heavy metals. Avoid it if you are pregnant or breastfeeding, and speak to your doctor if you have a medical condition or take medicines."),
 ],
 "sources": [S_SHIL_T, S_SHIL_W],
},
# ---------------------------------------------------------------- ABOUT
{
 "path": "/about/", "crumb": "About", "priority": "0.7", "schema_type": "AboutPage", "person": True, "byline": False,
 "title": "About Super Routine Supplements | Founder Shubham Pasalkar",
 "description": "Super Routine day and night supplement sachets, founded by Shubham Pasalkar: our standards, how we choose doses and forms, and our testing plan.",
 "h1": "About Super Routine supplements",
 "answer": "Super Routine is a day and night supplement system being built in India by founder <strong>Shubham Pasalkar</strong>. Eight essentials, two sachets, every dose on the pack, and no proprietary blends.",
 "body": '''
<h2 id="founder">The founder</h2>
<p>Shubham Pasalkar started Super Routine to solve a simple problem: people trying to look after their health were buying eight separate jars, guessing at doses and timing, and paying around ₹3,000 a month to do it. Super Routine puts the same essentials into one Day sachet and one Night sachet, at clear, studied doses.</p>
<p>Shubham writes and reviews every ingredient page on this site.</p>
<h2>Our standards</h2>
<ul>
<li><strong>Clean:</strong> only what is necessary, with no fillers or extras.</li>
<li><strong>Transparent:</strong> every ingredient, form and amount is on the pack. No proprietary blends.</li>
<li><strong>Evidence-led:</strong> doses and forms come from published human studies and from intake levels set by health authorities.</li>
<li><strong>Honest:</strong> we say what each nutrient does and what it does not. We do not claim to treat, cure or prevent any disease.</li>
</ul>
<h2>How we write and review content</h2>
<p>Every ingredient page is based on primary sources such as the NIH Office of Dietary Supplements and peer-reviewed studies, which are linked at the bottom of each page. Each page states the dose, form and timing, who should not take the ingredient, and its known interactions with medicines. Pages are reviewed whenever the science or our formula changes.</p>
<h2>Testing</h2>
<p>Before the first drop, each batch will be tested by an independent laboratory for identity, content and contaminants, including heavy metals in shilajit. Results will be published for founding members.</p>
<h2>Where we are now</h2>
<p>We are building in public. The research and formulation are in progress, and testing and the Founding Drop come next. <a href="/#join">Join the founding list</a> to follow along and vote on what we make next.</p>
''',
 "sources": [],
},
]

# ================================================================ SCIENCE ARTICLES
# Each article: "blurb" is shown on the /science/ hub. Newest first.
SCI = "/science/"
SCI_CRUMB = [("Science", SCI)]

S_MASTROFINI = ("Mastrofini et al. (2026), Journal of the International Society of Sports Nutrition: morning ashwagandha and evening magnesium-based sleep supplement, randomised controlled trial", "https://doi.org/10.1080/15502783.2026.2740227")
S_MG_REVIEW = ("Magnesium: the forgotten electrolyte, a review on hypomagnesemia (2019), Medical Sciences (Basel): elemental magnesium in each salt (Table 5)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6524065/")
S_CL_MG = ("ConsumerLab: How much actual magnesium is in a magnesium supplement?", "https://www.consumerlab.com/answers/how-much-actual-magnesium-does-a-supplement-with-500-mg-of-magnesium-citrate-contain/how-much-magnesium-in-my-supplement/")

S_FOL = ("NIH Office of Dietary Supplements: Folate fact sheet", ODS + "Folate-HealthProfessional/")
S_ASH_C = ("NIH Office of Dietary Supplements: Ashwagandha, is it helpful for stress, anxiety, or sleep? (consumer fact sheet)", ODS + "Ashwagandha-Consumer/")
S_RIZZO = ("Rizzo et al. (2016), Nutrients: vitamin B12 among vegetarians, status, assessment and supplementation", "https://doi.org/10.3390/nu8120767")
S_HUSSAIN = ("Hussain & Saeed (2024), Biological Trace Element Research: heavy metals and humic substances in shilajit, review", "https://doi.org/10.1007/s12011-024-04109-4")
S_ALDAKHEEL = ("Aldakheel et al. (2021), Biological Trace Element Research: nutritional and poisonous metals in Indian and Pakistani shilajit", "https://doi.org/10.1007/s12011-021-03014-4")
S_SAPER = ("Saper et al. (2008), JAMA: lead, mercury and arsenic in US- and Indian-manufactured Ayurvedic medicines sold online", "https://doi.org/10.1001/jama.300.8.915")
S_OPSS = ("Operation Supplement Safety (US Department of Defense, 2024): Shilajit as a dietary supplement ingredient", "https://www.opss.org/article/shilajit-dietary-supplement-ingredient")
S_NABL = ("NABL (National Accreditation Board for Testing and Calibration Laboratories): Introduction", "https://nabl-india.org/introduction/")
S_SANDERS = ("Sanders et al. (2010), JAMA: annual high-dose oral vitamin D and falls and fractures in older women, randomised controlled trial", "https://doi.org/10.1001/jama.2010.594")
S_JOLLIFFE = ("Jolliffe et al. (2021), Lancet Diabetes & Endocrinology: vitamin D supplementation and acute respiratory infections, meta-analysis", "https://doi.org/10.1016/S2213-8587(21)00051-6")
S_SELVARAJ = ("Selvaraj et al. (2026), Journal of Orthopaedic Case Reports: daily 1,000 IU vs weekly 60,000 IU vitamin D3, randomised study", "https://doi.org/10.13107/jocr.2026.v16.i05.7314")
S_SRIVASTAVA = ("Srivastava et al. (2026), Indian Journal of Pediatrics: 60,000 IU weekly vitamin D and maintenance of sufficiency", "https://doi.org/10.1007/s12098-026-06492-3")
S_JINDAL = ("Jindal et al. (2023), Transplant Immunology: 60,000 IU weekly for 8 weeks then 800 IU/day maintenance", "https://doi.org/10.1016/j.trim.2023.101925")
S_LAL = ("Lal et al. (2025), Indian Journal of Endocrinology and Metabolism: response to weekly 60,000 IU vitamin D by body weight", "https://doi.org/10.4103/ijem.ijem_162_25")
S_SULAIMAN = ("Sulaiman et al. (2022), Indian Journal of Endocrinology and Metabolism: causes of hypercalcaemia in hospitalised adults, PGIMER Chandigarh", "https://doi.org/10.4103/ijem.ijem_223_21")

S_A = ("NIH Office of Dietary Supplements: Vitamin A and carotenoids fact sheet", ODS + "VitaminA-HealthProfessional/")
S_GINSENG = ("NCCIH (NIH): Asian ginseng", "https://www.nccih.nih.gov/health/asian-ginseng")
S_NCCIH_WISE = ("NCCIH (NIH): Using dietary supplements wisely", "https://www.nccih.nih.gov/health/using-dietary-supplements-wisely")
S_SINGH_B12 = ("Singh et al. (2022), Journal of Family Medicine and Primary Care: vitamin B12 deficiency in northern India tertiary care, 220 cases", "https://doi.org/10.4103/jfmpc.jfmpc_650_21")
S_NAIK = ("Naik et al. (2018), British Journal of Nutrition: identification of vitamin B12 deficiency in vegetarian Indians", "https://doi.org/10.1017/S0007114518000090")
S_BARNEY = ("Barney et al. (2020), Indian Journal of Community Medicine: vitamin B12 deficiency among pregnant women in rural South India", "https://doi.org/10.4103/ijcm.IJCM_403_19")
S_BISWAS = ("Biswas et al. (2024), Maedica: vitamin D and B12 deficiency among older patients in North India (AIIMS Raebareli)", "https://doi.org/10.26574/maedica.2024.19.3.580")
S_HARRIS_O3 = ("Harris et al. (2025), Prostaglandins, Leukotrienes and Essential Fatty Acids: omega-3 index in vegan, vegetarian and non-vegetarian participants (Adventist Health Study-2)", "https://doi.org/10.1016/j.plefa.2025.102709")
S_LANE_O3 = ("Lane et al. (2021), Critical Reviews in Food Science and Nutrition: plant-based omega-3 sources for vegetarians and vegans, scoping review", "https://doi.org/10.1080/10408398.2021.1880364")
S_GEPPERT = ("Geppert et al. (2005), Lipids: microalgae DHA supplementation in vegetarians, randomised trial", "https://doi.org/10.1007/s11745-005-1442-9")


S_NIAC = ("NIH Office of Dietary Supplements: Niacin fact sheet for consumers", ODS + "Niacin-Consumer/")
S_RIBO = ("NIH Office of Dietary Supplements: Riboflavin fact sheet", ODS + "Riboflavin-HealthProfessional/")
S_NCCIH_SLEEP = ("NCCIH (NIH): Sleep disorders and complementary health approaches", "https://www.nccih.nih.gov/health/sleep-disorders-in-depth")

S_OM_C = ("NIH Office of Dietary Supplements: Omega-3 fatty acids fact sheet for consumers", ODS + "Omega3FattyAcids-Consumer/")
S_NCCIH_OM = ("NCCIH (NIH): Omega-3 supplements, what you need to know", "https://www.nccih.nih.gov/health/omega3-supplements-what-you-need-to-know")
S_GENCER = ("Gencer et al. (2021), Circulation: long-term marine omega-3 supplementation and atrial fibrillation, meta-analysis of 7 trials", "https://doi.org/10.1161/CIRCULATIONAHA.121.055654")
S_JAVAID = ("Javaid et al. (2024), Journal of the American Heart Association: bleeding risk with omega-3 fatty acids, meta-analysis of 11 trials", "https://doi.org/10.1161/JAHA.123.032390")
S_CHANG_O3 = ("Chang et al. (2018), Prostaglandins, Leukotrienes and Essential Fatty Acids: safety and tolerability of prescription omega-3, meta-analysis of 21 trials", "https://doi.org/10.1016/j.plefa.2018.01.001")
S_LAWSON = ("Lawson & Hughes (1988), Biochemical and Biophysical Research Communications: EPA and DHA absorption from fish oil with a high-fat meal", "https://doi.org/10.1016/s0006-291x(88)80937-9")
S_FOL = ("NIH Office of Dietary Supplements: Folate fact sheet", ODS + "Folate-HealthProfessional/")
S_FSSAI_FORT = ("FSSAI: Compendium of Food Safety and Standards (Fortification of Foods) Regulations, 2022", "https://fssai.gov.in/upload/uploadfiles/files/Compendium_Food_Fortification_Regulations_05_06_2022.pdf")
S_IFCT = ("ICMR-NIN: Indian Food Composition Tables 2017", "https://nin.res.in/ebooks/IFCT2017.pdf")
S_NCCIH_ASH = ("NCCIH (NIH): Ashwagandha", "https://www.nccih.nih.gov/health/ashwagandha")
S_AYUSH_ROOT = ("Ministry of Ayush (15 April 2026): mandatory use of ashwagandha roots in Ayush products, letter published in FSSAI advisories", "https://fssai.gov.in/upload/advisories/2026/04/69e0d84fcac2fAdvisory%20on%20non%20use%20of%20ashwagandha%20leaves%20in%20crude%20or%20extract%20or%20any%20other%20form%20in%20food%20products-%20reg.pdf")
S_AVULA = ("Avula et al. (2026), Phytotherapy Research: British and US Pharmacopoeia standards and the quality of ashwagandha supplements", "https://doi.org/10.1002/ptr.70148")
S_ANKAD = ("Ankad et al. (2020), Journal of Chromatographic Science: withaferin A and withanolides in ashwagandha leaves and roots (ICMR-NITM)", "https://doi.org/10.1093/chromsci/bmaa057")
S_SABIR = ("Sabir et al. (2013), Protoplasma: withanolide profiles in different tissues of ashwagandha (CSIR-CIMAP)", "https://doi.org/10.1007/s00709-012-0438-y")
S_AKHGARJAND = ("Akhgarjand et al. (2022), Phytotherapy Research: ashwagandha for anxiety and stress, meta-analysis of 12 randomised trials", "https://doi.org/10.1002/ptr.7598")
S_CHEAH = ("Cheah et al. (2021), PLoS One: effect of ashwagandha extract on sleep, systematic review and meta-analysis", "https://doi.org/10.1371/journal.pone.0257843")
S_LPI_B12 = ("Linus Pauling Institute, Oregon State University: Vitamin B12", "https://lpi.oregonstate.edu/mic/vitamins/vitamin-b12")
S_COCHRANE_B12 = ("Wang et al. (2018), Cochrane Database of Systematic Reviews: oral vs intramuscular vitamin B12 for vitamin B12 deficiency", "https://doi.org/10.1002/14651858.CD004655.pub3")
S_MAZUR = ("Mazur et al. (2025), Frontiers in Pharmacology: sublingual and oral vs intramuscular vitamin B12, systematic review and meta-analysis of 16 studies", "https://doi.org/10.3389/fphar.2025.1602976")
S_OWEN = ("Owen et al. (2008), Nutritional Neuroscience: the combined effects of L-theanine and caffeine on cognitive performance and mood", "https://doi.org/10.1179/147683008X301513")
S_GIESBRECHT = ("Giesbrecht et al. (2010), Nutritional Neuroscience: L-theanine and caffeine improve cognitive performance and subjective alertness", "https://doi.org/10.1179/147683010X12611460764840")
S_HASKELL = ("Haskell et al. (2008), Biological Psychology: the effects of L-theanine, caffeine and their combination on cognition and mood", "https://doi.org/10.1016/j.biopsycho.2007.09.008")
S_ROGERS = ("Rogers et al. (2008), Psychopharmacology: mood, blood pressure and cognitive effects of caffeine and theanine alone and together", "https://doi.org/10.1007/s00213-007-0938-1")
S_PAYNE = ("Payne et al. (2025), Nutrition Reviews: tea, L-theanine or L-theanine plus caffeine on cognition, sleep and mood, systematic review and meta-analysis", "https://doi.org/10.1093/nutrit/nuaf054")
S_EFSA_CAF = ("European Food Safety Authority: Caffeine", "https://www.efsa.europa.eu/en/topics/topic/caffeine")
SCIENCE = [
# ---------------------------------------------------------------- L-THEANINE AND CAFFEINE
{
 "path": SCI + "l-theanine-and-caffeine/", "crumb": "L-Theanine and Caffeine", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2027-01-02", "modified": "2027-01-02", "reviewed": "2027-01-02",
 "about": "L-theanine taken with caffeine, tea and coffee",
 "title": "L-Theanine and Caffeine: What Studies Show, Doses, Ratio",
 "description": "Can you take L-theanine with coffee or chai? What the trials found, the doses and ratios they used, safe caffeine limits, and who should be careful.",
 "h1": "L-theanine and caffeine: what the studies show, the doses used and who should be careful",
 "blurb": "What the trials on L-theanine with caffeine found, the doses and ratios they used, how much caffeine is in coffee and tea, and the safe daily limits.",
 "answer": "Yes, healthy adults can take L-theanine with coffee or tea. In small trials, <strong>L-theanine plus caffeine</strong> improved attention on demanding tasks and alertness for an hour or two more than either alone, and a 2025 meta-analysis found <strong>small-to-moderate</strong> benefits with wide uncertainty. Trials used roughly <strong>100 to 250 mg of L-theanine with 40 to 250 mg of caffeine</strong>. Keep total caffeine within <strong>400 mg a day</strong> (200 mg in pregnancy), the levels Europe's food safety authority considers safe.",
 "facts": [("Doses in trials", "97–250 mg L-theanine"), ("Caffeine in trials", "40–250 mg"), ("Safe caffeine, adults", "Up to 400 mg/day"), ("Evidence", "Small, short trials")],
 "body": '''
<p>L-theanine is an amino acid found in tea leaves, and tea is the one drink that naturally contains both it and caffeine. That is why "L-theanine with coffee" has become a popular pairing. This guide looks at what the controlled trials actually measured, the doses they used, and what it means if your morning already includes chai or filter coffee. It uses the original trials on PubMed, a 2025 meta-analysis and the European Food Safety Authority's caffeine limits.</p>
<h2>What the trials found</h2>
<p>Most studies gave a single dose of L-theanine, caffeine, both or a placebo, then tested attention, memory and mood over the next one to two hours.</p>
<div class="tw"><table><thead><tr><th>Study</th><th>People</th><th>Doses</th><th>Main finding</th></tr></thead><tbody>
<tr><td>Giesbrecht 2010</td><td>44 young adults</td><td>97 mg L-theanine + 40 mg caffeine</td><td>Better accuracy when switching between tasks, more alert, less tired. No effect on visual search, reaction time or mental rotation</td></tr>
<tr><td>Owen 2008</td><td>27 adults</td><td>100 mg L-theanine + 50 mg caffeine</td><td>Faster and more accurate task switching, less distracted on a memory task. Caffeine alone improved alertness</td></tr>
<tr><td>Haskell 2008</td><td>Healthy adults, crossover</td><td>250 mg L-theanine + 150 mg caffeine</td><td>The pair improved several speed and accuracy measures and lowered headache and tiredness ratings. L-theanine alone slightly raised headache ratings</td></tr>
<tr><td>Rogers 2008</td><td>48 adults</td><td>200 mg L-theanine + 250 mg caffeine</td><td>L-theanine blunted the rise in blood pressure from caffeine, but did not reduce the jitteriness caffeine caused</td></tr>
</tbody></table></div>
<p>A <strong>2025 systematic review and meta-analysis</strong> reviewed 50 randomised trials in healthy people, 15 of which could be pooled. In the first two hours, L-theanine plus caffeine did better than placebo on measures such as reaction time, vigilance and attention switching, with small-to-moderate effect sizes. The authors stressed that the confidence intervals were often wide, so the size and even the direction of some effects remain uncertain, and that more research with real tea and in everyday settings is needed.</p>
<h2>How strong is the evidence?</h2>
<div class="tw"><table><thead><tr><th>Claim you will see online</th><th>What the evidence supports</th></tr></thead><tbody>
<tr><td>"Better focus"</td><td>Small, short-term gains on demanding attention tasks in lab tests. Moderate at best</td></tr>
<tr><td>"No jitters"</td><td>Not shown. In the one trial that measured it, jitteriness from 250 mg caffeine was not reduced</td></tr>
<tr><td>"No caffeine crash"</td><td>Not directly tested; most trials only followed people for 1 to 2 hours</td></tr>
<tr><td>"Calmer blood pressure"</td><td>One trial found L-theanine blunted the blood pressure rise from a large caffeine dose</td></tr>
<tr><td>"Works long term"</td><td>Unknown: almost all trials were single doses</td></tr>
</tbody></table></div>
<p>Two more cautions. The trials were small: 27 to 48 people in those above that report their size. And several were carried out by researchers working at a company that sells tea, which does not make them wrong but is worth knowing. Treat L-theanine with caffeine as a modest, reasonably safe pairing, not a proven brain booster.</p>
<h2>How much caffeine is in coffee and tea?</h2>
<p>To combine L-theanine with caffeine sensibly, you first need to know your caffeine. EFSA gives these typical figures:</p>
<div class="tw"><table><thead><tr><th>Drink</th><th>Serving</th><th>Caffeine (about)</th></tr></thead><tbody>
<tr><td>Filter coffee</td><td>200 ml cup</td><td>90 mg</td></tr>
<tr><td>Espresso</td><td>60 ml</td><td>80 mg</td></tr>
<tr><td>Black tea</td><td>220 ml cup</td><td>50 mg</td></tr>
</tbody></table></div>
<p>Indian chai is usually black tea boiled with milk, often in a smaller cup, so its caffeine varies with how much tea, how long it boils and the cup size. Two or three cups of chai and one filter coffee a day is well within the safe limit for most adults.</p>
<h2>Safe caffeine limits</h2>
<div class="tw"><table><thead><tr><th>Who</th><th>Considered safe by EFSA</th></tr></thead><tbody>
<tr><td>Healthy adults, single dose</td><td>Up to 200 mg (about 3 mg per kg of body weight)</td></tr>
<tr><td>Healthy adults, per day</td><td>Up to 400 mg, spread through the day</td></tr>
<tr><td>Pregnant or breastfeeding women</td><td>Up to 200 mg a day</td></tr>
<tr><td>Children and teenagers</td><td>3 mg per kg of body weight a day</td></tr>
</tbody></table></div>
<p>L-theanine does not change these limits. It does not cancel out caffeine, so count every cup, energy drink and caffeine tablet.</p>
<h2>What dose and ratio did the studies use?</h2>
<p>There is no established "best ratio". The trials above used between about <strong>1:1 and 2.5:1</strong> L-theanine to caffeine for the attention results (97 mg with 40 mg, 100 mg with 50 mg, 250 mg with 150 mg), and 200 mg with 250 mg in the blood pressure trial. The popular "2:1" rule of thumb sits inside that range, but no trial compared ratios head to head. For L-theanine on its own, studies of stress and sleep used 200 to 400 mg a day; see <a href="/ingredients/l-theanine-panax-ginseng/">L-theanine benefits and dose</a>.</p>
<h2>Who should be careful</h2>
<ul>
<li><strong>Pregnant or breastfeeding women:</strong> keep caffeine within 200 mg a day, and ask your doctor before taking any L-theanine supplement.</li>
<li><strong>Under 18:</strong> caffeine limits are lower, and L-theanine supplements are not meant for children.</li>
<li><strong>Blood pressure medicines:</strong> in one trial L-theanine blunted the rise in blood pressure from caffeine. Ask your doctor if you take medicines for blood pressure.</li>
<li><strong>Heart rhythm problems, anxiety or poor sleep:</strong> the caffeine is the bigger issue. Cut caffeine first; L-theanine was not shown to stop jitteriness.</li>
</ul>
<p>More on spacing supplements and drinks: <a href="/science/supplements-not-to-take-together/">supplements not to take together</a>.</p>
<h2>How the Super Routine Day Pack fits</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> contains <strong>200 mg of L-theanine</strong> and <strong>no caffeine</strong>, taken after breakfast. If you drink tea or coffee in the morning, you are combining the two, within the range the trials used. The Day Pack itself has not been tested as a combination with caffeine, so we make no claim about focus. If caffeine makes you jittery, the simplest fix is less caffeine. For what else belongs in the morning, read <a href="/science/best-supplements-to-take-in-the-morning/">the best supplements to take in the morning</a>, and for timing every nutrient, see <a href="/science/when-to-take-vitamins-chart/">when to take vitamins</a>.</p>
''',
 "faq": [
  ("Can I take L-theanine with coffee?", "Yes, for most healthy adults. Trials combined 97 to 250 mg of L-theanine with 40 to 250 mg of caffeine in healthy adults. Keep total caffeine within 400 mg a day, or 200 mg in pregnancy."),
  ("What is the best ratio of L-theanine to caffeine?", "No trial has compared ratios. The attention studies used about 1:1 to 2.5:1 L-theanine to caffeine, for example 100 mg with 50 mg, so the popular 2:1 rule falls within that range."),
  ("Does L-theanine stop caffeine jitters?", "Not in the trial that tested it. L-theanine blunted the rise in blood pressure from 250 mg of caffeine, but people felt just as jittery. Less caffeine works better for jitters."),
  ("Can I take L-theanine with chai?", "Yes. Tea already contains some L-theanine and caffeine, and a cup of black tea has about 50 mg of caffeine. Count your cups toward the 400 mg daily caffeine limit."),
 ],
 "sources": [S_PAYNE, S_GIESBRECHT, S_OWEN, S_HASKELL, S_ROGERS, S_EFSA_CAF],
},
# ---------------------------------------------------------------- ASHWAGANDHA ROOT VS LEAF
{
 "path": SCI + "ashwagandha-root-vs-leaf-extract/", "crumb": "Ashwagandha Root vs Leaf", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2027-01-01", "modified": "2027-01-01", "reviewed": "2027-01-01",
 "about": "Ashwagandha (Withania somnifera) root and leaf extracts and withanolides",
 "title": "Ashwagandha Root vs Leaf Extract: Withanolides Explained",
 "description": "Why ashwagandha root and leaf extracts differ, what the withanolide % on a label means, India's 2026 root-only rule, and 5 label checks before you buy.",
 "h1": "Ashwagandha root vs leaf extract: what withanolides and the label really tell you",
 "blurb": "Root and leaf contain different withanolides, most trials used root, and India's Ministry of Ayush now requires root only in Ayush products. How to read the label.",
 "answer": "Choose a <strong>root extract</strong>. Almost all the human trials on stress and sleep used ashwagandha root, and the leaves are richer in a different compound, <strong>withaferin A</strong>. In April 2026 India's Ministry of Ayush ordered Ayush medicine makers to use <strong>only the root</strong> and prohibited leaves in any form, citing a 2024 expert safety dossier. The withanolide percentage on a label is a quality marker, not a strength ranking: in tests of 25 supplements, most contained leaves or stems, declared or not, and only 2 were confirmed as root-only.",
 "facts": [("Used in most trials", "Root extract"), ("Leaves are richer in", "Withaferin A"), ("India, April 2026", "Root only in Ayush products"), ("Studied dose", "250–600 mg extract/day")],
 "body": '''
<p>Most articles on ashwagandha stop at "take 300 to 600 mg". The question that decides what is actually in the capsule comes earlier: <strong>which part of the plant</strong> was used, and how the withanolide figure on the label was measured. This guide covers both, with the Indian rules that changed in 2026. It uses the NIH, the Ministry of Ayush and laboratory studies from Indian research institutes.</p>
<h2>Root vs leaf vs root-and-leaf at a glance</h2>
<div class="tw"><table><thead><tr><th></th><th>Root extract</th><th>Leaf extract</th><th>Root and leaf blend</th></tr></thead><tbody>
<tr><td>Main withanolides</td><td>Withanolide A and related compounds</td><td>Higher in withaferin A</td><td>A mix; the ratio depends on the blend</td></tr>
<tr><td>Human trials on stress and sleep</td><td>Most of them, including the 600 mg sleep trials</td><td>None on leaf alone among the trials the NIH reviews</td><td>Some, at lower doses</td></tr>
<tr><td>Traditional use</td><td>The root: traditional use is root only</td><td>Not the traditional part</td><td>Not traditional</td></tr>
<tr><td>India's rule for Ayush products (April 2026)</td><td>Required</td><td>Prohibited in any form</td><td>Not allowed, because leaf is prohibited</td></tr>
</tbody></table></div>
<h2>What withanolides are, and why the plant part matters</h2>
<p>Withanolides are natural steroid-like compounds (steroidal lactones) thought to be behind many of ashwagandha's effects. There are dozens of them, and the root and the leaf make different ones. A laboratory study at the ICMR National Institute of Traditional Medicine in Belagavi measured three of them and found that <strong>leaves had the most withaferin A</strong>, while <strong>roots had the most withanolide A and withanolide B</strong>. Work at CSIR-CIMAP in Lucknow linked withaferin A production to the green, leafy parts of the plant.</p>
<p>This matters because the trials you read about were mostly done with root extracts. A leaf extract with the same "withanolide %" is not the same product: it carries a different mix of compounds, with far less human research behind it.</p>
<h2>India's root-only rule for ashwagandha</h2>
<p>On 15 April 2026 the Ministry of Ayush wrote to all Ayush drug manufacturers, exporters and sellers. The letter:</p>
<ul>
<li>recalls a 2021 advisory against using ashwagandha leaves, and notes that some makers still used them;</li>
<li>cites a 2024 expert committee safety dossier that recommended the <strong>root</strong> for health use, and studies linking leaves to higher levels of withaferin A;</li>
<li>directs makers to use <strong>only ashwagandha roots</strong>, in crude, extract or any other form, and states that leaves in any form are <strong>strictly prohibited</strong>;</li>
<li>asks them to name the plant part on the label, as Rule 161 of the Drugs Rules, 1945 already requires.</li>
</ul>
<p>The letter is addressed to Ayush products and was copied to the FSSAI for information and action. For anyone buying ashwagandha as a food supplement in India, the practical lesson is the same: <strong>look for the word "root" on the label</strong>.</p>
<h2>What the withanolide percentage on a label means</h2>
<p>You will see labels claiming 1.5%, 2.5%, 5% or more withanolides. These numbers are not directly comparable, for three reasons:</p>
<ol>
<li><strong>Different test methods give different numbers.</strong> A 2026 study compared the British and US Pharmacopoeia methods on the same products. Over 44% of products failed the British standard and 60% failed the US standard, partly because a compound found mainly in leaves interfered with the measurement.</li>
<li><strong>Leaf raises some withanolides.</strong> A leaf-containing extract can reach a high percentage through withaferin A, which is not the profile studied in most root trials.</li>
<li><strong>The percentage says nothing about the dose.</strong> 5% of a 300 mg capsule is 15 mg of withanolides; 2.5% of a 600 mg dose is also 15 mg.</li>
</ol>
<p>The same 2026 study tested 25 ashwagandha supplements sold in the US. Only 10 met both pharmacopoeia standards, and <strong>only 2 were confirmed as root-derived</strong>; the rest contained varying amounts of aerial parts (leaves and stems), declared or not. The products tested were not Indian, but the lesson applies anywhere: the label is a claim, and a batch test is the proof.</p>
<h2>Extract vs powder (churna): how the doses compare</h2>
<p>Ashwagandha is sold in two main ways. A <strong>standardised extract</strong> concentrates the root, so the doses are small: the trials reviewed by the NIH used mostly 240 to 1,250 mg a day, with clearer benefits at 500 to 600 mg. A <strong>root powder (churna)</strong> is simply dried, ground root. One trial in the NIH review used 12,000 mg (12 g) a day of whole root granules. So a spoonful of churna and a 600 mg extract capsule are different amounts of the plant, and you cannot swap one for the other by weight.</p>
<h2>5 checks before you buy ashwagandha</h2>
<div class="tw"><table><thead><tr><th>Check</th><th>What to look for</th></tr></thead><tbody>
<tr><td>1. Plant part</td><td>"Root" or "root extract" stated clearly. Treat "ashwagandha extract" with no part named as unknown</td></tr>
<tr><td>2. Amount of extract</td><td>Milligrams of extract per daily dose; 250–600 mg a day is the range most trials used</td></tr>
<tr><td>3. Standardisation</td><td>A withanolide percentage, ideally with the test method named</td></tr>
<tr><td>4. Licence</td><td>An FSSAI licence number for a food supplement, or an Ayush licence for an Ayush medicine</td></tr>
<tr><td>5. Batch test</td><td>A certificate of analysis for the batch: withanolides, heavy metals, microbes</td></tr>
</tbody></table></div>
<p>Our <a href="/science/supplement-label-calculator/">supplement label calculator</a> helps with the maths for other nutrients on the same label.</p>
<h2>Who should be careful with any ashwagandha</h2>
<p>Root or leaf, the safety advice is the same. The NCCIH says ashwagandha should be avoided in pregnancy and while breastfeeding, is not recommended for people with thyroid or autoimmune disorders, and should be avoided by people with hormone-sensitive prostate cancer. Rare cases of liver injury have been reported. It may interact with medicines for diabetes, blood pressure, thyroid, immune suppression, seizures and sedation. Safety beyond about 3 months has not been well studied. The full list, with the liver and thyroid details, is on our <a href="/ingredients/ashwagandha-ksm-66/">ashwagandha KSM-66 guide</a>.</p>
<h2>How the Super Routine Night Pack fits</h2>
<p>The <a href="/night-pack/">Super Routine Night Pack</a> contains <strong>600 mg of KSM-66</strong>, a root-only ashwagandha extract, taken after dinner with <a href="/ingredients/magnesium-glycinate/">magnesium glycinate</a>. We chose a root-only extract because that is what the trials used and what India's rules now require for Ayush products. If you want to combine ashwagandha with magnesium, read <a href="/science/magnesium-glycinate-and-ashwagandha-together/">magnesium glycinate and ashwagandha together</a>.</p>
''',
 "faq": [
  ("Which is better, ashwagandha root or leaf?", "Root. Most human trials on stress and sleep used root extract, leaves contain more withaferin A, and in April 2026 India's Ministry of Ayush directed Ayush makers to use only the root and prohibited leaves in any form."),
  ("Is KSM-66 root or leaf?", "KSM-66 is made from the root only and is standardised to more than 5% withanolides, according to the NIH."),
  ("What does 5% withanolides mean?", "It means about 5% of the extract, by weight, is measured as withanolides. Different test methods give different results, so percentages from different products are not directly comparable, and the figure does not tell you the plant part or the dose."),
  ("Is ashwagandha powder the same as ashwagandha extract?", "No. Powder (churna) is dried ground root; an extract is concentrated. Trials used 250 to 600 mg of extract a day, while one trial of whole root granules used 12 g a day."),
 ],
 "sources": [S_AYUSH_ROOT, S_ASH, S_NCCIH_ASH, S_AVULA, S_ANKAD, S_SABIR, S_AKHGARJAND, S_CHEAH],
},
# ---------------------------------------------------------------- B12 TABLETS VS INJECTIONS
{
 "path": SCI + "vitamin-b12-tablets-vs-injections/", "crumb": "B12 Tablets vs Injections", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2027-01-01", "modified": "2027-01-01", "reviewed": "2027-01-01",
 "about": "Vitamin B12 tablets, sublingual B12 and B12 injections",
 "title": "Vitamin B12 Tablets vs Injections: Does Oral B12 Work?",
 "description": "Do B12 tablets work as well as injections? What Cochrane and 16 studies found, how much B12 you absorb, sublingual vs swallowed, and who needs a doctor.",
 "h1": "Vitamin B12 tablets vs injections: does oral B12 work as well?",
 "blurb": "What the trials show on high-dose tablets, sublingual B12 and injections, how much of a dose you absorb, and when injections are still the right call.",
 "answer": "For many people, yes. Reviews of the trials found that <strong>high-dose B12 tablets</strong> (1,000 to 2,000 mcg a day) raised blood B12 about as well as <strong>injections</strong>, and a 2025 review of 16 studies found no difference between swallowed, under-the-tongue (sublingual) and injected B12. The evidence is low in quality, and the choice in a real deficiency belongs to your doctor. A small daily dose near the Indian requirement of <strong>2.2 mcg</strong> is for keeping levels normal, not for correcting a deficiency.",
 "facts": [("Indian RDA (adults)", "2.2 mcg/day"), ("Absorbed from 1,000 mcg tablet", "About 10 mcg (1%)"), ("Tablets vs injections", "Similar B12 levels, low-quality evidence"), ("Upper limit", "None set")],
 "body": '''
<p>If your B12 test comes back low, the first question is usually "tablets or injections?". Many people in India are told injections are the only real fix. The research is more encouraging about tablets than that, with some important exceptions. This guide uses the Cochrane review, a 2025 meta-analysis, the Linus Pauling Institute and the ICMR-NIN requirement for Indians.</p>
<h2>How your body absorbs B12 from a tablet</h2>
<p>B12 from food or a tablet is absorbed in two ways:</p>
<ul>
<li><strong>The intrinsic factor route.</strong> A protein made in the stomach, intrinsic factor, carries small amounts of B12 into the body. It handles the small amounts in food and everyday supplements well, but it fills up quickly.</li>
<li><strong>Passive diffusion.</strong> A small fixed share of any dose soaks through the gut without intrinsic factor: about <strong>1 to 2%</strong>, according to the Linus Pauling Institute. So a 1,000 mcg (1 mg) tablet gives about <strong>10 mcg</strong>, several times the daily requirement, even in someone whose intrinsic factor route has failed.</li>
</ul>
<p>That second route is why very large tablets can work even for people who cannot absorb B12 normally. It is also why B12 tablets come in doses of 500 to 2,000 mcg, far above the 2.2 mcg an Indian adult needs.</p>
<h2>Tablets, sublingual, injections and nasal spray compared</h2>
<div class="tw"><table><thead><tr><th>Form</th><th>How it gets in</th><th>Typical use</th><th>What the evidence says</th></tr></thead><tbody>
<tr><td>Swallowed tablet</td><td>Intrinsic factor for small doses; about 1–2% by diffusion for large ones</td><td>Daily maintenance (low dose) or 1,000–2,000 mcg a day for deficiency</td><td>Similar B12 levels to injections in trials; low-quality evidence</td></tr>
<tr><td>Sublingual (under the tongue)</td><td>Mostly swallowed in the end, then absorbed as above</td><td>Same as tablets</td><td>No difference from swallowed tablets or injections in a 2025 review</td></tr>
<tr><td>Injection (intramuscular)</td><td>Straight into the blood, no gut needed</td><td>Usual treatment for pernicious anaemia; severe deficiency; 1 mg doses</td><td>Reliable; needs a clinic visit or a trained person</td></tr>
<tr><td>Nasal spray</td><td>Through the lining of the nose</td><td>Prescription product in some countries</td><td>Less common; ask your doctor</td></tr>
</tbody></table></div>
<h2>What the trials found: oral vs injection</h2>
<p>The <strong>Cochrane review</strong> (2018) found three randomised trials with 153 people followed for three to four months. In two trials that used <strong>1,000 mcg a day by mouth</strong>, blood B12 levels were not meaningfully different from injections. A third trial using <strong>2,000 mcg a day</strong> found higher levels with tablets than with injections. Oral treatment cost less. The reviewers rated the evidence <strong>low quality</strong>, because the trials were few and small, and none measured symptoms such as tingling or tiredness.</p>
<p>A larger 2025 meta-analysis pooled <strong>16 studies with 6,098 people</strong>. B12 levels rose and homocysteine fell with every route, and there was <strong>no significant difference between oral, sublingual and injected B12</strong>, including in older people and after stomach surgery. The authors noted high variation between studies and possible publication bias, so this is encouraging rather than final.</p>
<h2>When injections are still the right call</h2>
<p>Tablets are not the answer for everyone. Ask your doctor about injections, and do not switch on your own, if any of these apply:</p>
<ul>
<li><strong>Pernicious anaemia</strong>, where the body stops making intrinsic factor. Injections are the usual treatment, although daily oral doses of up to 2,000 mcg have also been used. It affects an estimated 2 to 3% of people over 65.</li>
<li><strong>Nerve symptoms</strong> such as numbness, tingling, balance problems or memory changes, where doctors often want levels up quickly and reliably.</li>
<li><strong>Stomach or bowel surgery</strong>, or conditions that affect the gut.</li>
<li>You were <strong>prescribed injections</strong>. Follow that plan and ask before changing it.</li>
</ul>
<h2>Who is more likely to need extra B12</h2>
<div class="tw"><table><thead><tr><th>Group</th><th>Why</th></tr></thead><tbody>
<tr><td>Vegetarians and vegans</td><td>B12 comes almost only from animal foods; see <a href="/science/vitamin-b12-foods-vegetarian-india/">B12 foods for vegetarians in India</a></td></tr>
<tr><td>People over 60</td><td>Atrophic gastritis, which reduces B12 release from food, affects an estimated 10 to 30% of people over 60</td></tr>
<tr><td>People on metformin</td><td>Lowered blood B12 in short trials (by about 57 pmol/L in a meta-analysis)</td></tr>
<tr><td>Long-term acid-reducing medicines</td><td>Deficiency usually takes at least two to three years of continuous use to develop</td></tr>
</tbody></table></div>
<p>For the symptoms and which blood tests to ask for, read <a href="/science/low-b12-signs-in-vegetarians/">signs of low B12 in vegetarians</a>.</p>
<h2>Maintenance vs correction: two different doses</h2>
<p>ICMR-NIN (2020) sets the B12 requirement for Indian adults at <strong>2.2 mcg a day</strong>, up from 1 mcg in 2010. A daily dose around that level is meant to <strong>keep</strong> normal levels in people who absorb B12 normally. Correcting a deficiency is different: that is where 1,000 to 2,000 mcg tablets or injections come in, under a doctor's care, with a repeat blood test.</p>
<p>B12 is one of the safest vitamins at high doses. No upper limit has been set, and the Linus Pauling Institute notes that no toxic or adverse effects have been linked to large intakes in healthy people. In the Cochrane trials, 2 of 30 people in one oral group stopped early because of side effects.</p>
<h2>Does the form of B12 matter?</h2>
<p>Cyanocobalamin is the most common form in oral supplements and is well studied. Methylcobalamin and hydroxocobalamin are alternatives; the Linus Pauling Institute suggests them for people with kidney disease because of concerns about high-dose cyanocobalamin in that group. For everyone else, the dose and the route matter more than the form. See <a href="/ingredients/vitamin-b12-methylcobalamin/">methylcobalamin vs cyanocobalamin</a> for the details.</p>
<p>One caution if you also take folic acid: high folic acid can hide the anaemia of B12 deficiency while nerve damage continues. Read <a href="/science/folate-vs-folic-acid/">folate vs folic acid</a>.</p>
<h2>How the Super Routine Day Pack fits</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> contains <strong>2.2 mcg of vitamin B12</strong> as cyanocobalamin, 100% of the Indian RDA, taken after breakfast. It is a maintenance dose, not a treatment. If you have a diagnosed deficiency, follow your doctor's tablet or injection plan; the Day Pack does not replace it. For timing, see <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take vitamin D3 and B12</a>.</p>
''',
 "faq": [
  ("Are B12 tablets as good as injections?", "For raising blood B12 levels, trials found high-dose tablets (1,000 to 2,000 mcg a day) worked about as well as injections, but the evidence is low in quality. People with pernicious anaemia, nerve symptoms or gut surgery should follow their doctor's advice, which is often injections."),
  ("Is sublingual B12 better than a normal tablet?", "Not according to the evidence so far. A 2025 review of 16 studies found no significant difference between sublingual, swallowed and injected B12."),
  ("How much B12 is absorbed from a 1,000 mcg tablet?", "About 1%, or roughly 10 mcg, by passive diffusion, according to the Linus Pauling Institute. That is still several times the Indian requirement of 2.2 mcg a day."),
  ("How long do B12 tablets take to work?", "The trials comparing tablets with injections measured results after three to four months. Your doctor will usually repeat the blood test to check the response."),
 ],
 "sources": [S_COCHRANE_B12, S_MAZUR, S_LPI_B12, S_NIN],
},
# ---------------------------------------------------------------- FISH OIL SIDE EFFECTS
{
 "path": SCI + "fish-oil-side-effects/", "crumb": "Fish Oil Side Effects", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-12-31", "modified": "2026-12-31", "reviewed": "2026-12-31",
 "about": "Side effects and safety of fish oil (omega-3) supplements",
 "title": "Fish Oil Side Effects: Burps, Heart Rhythm and Safe Doses",
 "description": "Fish oil side effects explained: fishy burps, nausea, loose stools, bleeding and heart rhythm risk by dose, what the trials show, and who should be careful.",
 "h1": "Fish oil side effects: what is common, what is rare and what dose matters",
 "blurb": "Fishy burps, nausea and loose stools, plus what large trials show about bleeding and heart rhythm at doses below and above 1 g a day.",
 "answer": "Fish oil side effects are <strong>usually mild</strong>, says the NIH: an unpleasant taste, bad breath, <strong>fishy burps</strong>, heartburn, nausea, loose stools, headache and smelly sweat. Two rarer risks depend on dose. In large trials, omega-3 supplements raised the risk of an irregular heartbeat (<strong>atrial fibrillation</strong>) a little at 1 g a day or less and more above 1 g. Bleeding was not raised overall, but people on <strong>warfarin or other blood thinners</strong> should ask their doctor first.",
 "facts": [("Most common", "Taste, burps, stomach upset"), ("Heart rhythm risk", "Higher above 1 g/day"), ("FDA ceiling", "5 g/day EPA + DHA"), ("Take it", "With a meal")],
 "body": '''
<p>Most lists of fish oil side effects stop at "burping and upset stomach". That is the common part. The part that matters more, and is missing from most lists, is <strong>how the risk changes with dose</strong>: what a normal 250 to 1,000 mg of EPA + DHA does compared with the 2 to 4 g used in heart trials. This guide uses the NIH Office of Dietary Supplements, the NIH National Center for Complementary and Integrative Health (NCCIH) and three meta-analyses covering more than 220,000 trial participants.</p>
<h2>Common fish oil side effects and what helps</h2>
<div class="tw"><table><thead><tr><th>What you notice</th><th>How common</th><th>What helps</th></tr></thead><tbody>
<tr><td>Fishy taste or burps</td><td>Common; more belching with EPA + DHA products than placebo in trials</td><td>Take it with a meal; keep the total dose modest</td></tr>
<tr><td>Heartburn, nausea, stomach discomfort</td><td>Common, usually mild</td><td>Take it in the middle of a meal, not on an empty stomach</td></tr>
<tr><td>Loose stools or diarrhoea</td><td>Listed by the NIH</td><td>Lower the dose; check total EPA + DHA across products</td></tr>
<tr><td>Bad breath, smelly sweat</td><td>Listed by the NIH</td><td>Usually fades; lower the dose if not</td></tr>
<tr><td>Headache</td><td>Listed by the NIH</td><td>Stop if it persists and talk to a doctor</td></tr>
<tr><td>Rash or itching</td><td>Seen more often than placebo in prescription omega-3 trials</td><td>Stop and talk to a doctor; ask about fish allergy</td></tr>
</tbody></table></div>
<p>The NIH and NCCIH both describe these effects as <strong>usually mild</strong>. A 2018 meta-analysis of 21 trials of prescription omega-3 (24,460 people) found no definite serious side effect. It did find more fishy taste and skin problems (rash, itching) than with placebo, and products with both EPA and DHA caused more belching and nausea. Those products also raised LDL cholesterol slightly, by about 4 mg/dL on average.</p>
<h2>Fish oil and irregular heartbeat: the dose matters</h2>
<p>This is the side effect most people have not heard of. In 2021, researchers pooled 7 large trials with 81,210 participants (average age 65) followed for about 5 years. Omega-3 supplements were linked to a higher risk of <strong>atrial fibrillation</strong>, an irregular heart rhythm:</p>
<div class="tw"><table><thead><tr><th>Daily omega-3 dose in the trials</th><th>Change in atrial fibrillation risk</th></tr></thead><tbody>
<tr><td>1 g a day or less</td><td>About 12% higher (hazard ratio 1.12)</td></tr>
<tr><td>More than 1 g a day</td><td>About 49% higher (hazard ratio 1.49)</td></tr>
<tr><td>Each extra 1 g a day</td><td>About 11% higher</td></tr>
</tbody></table></div>
<p>Two points keep this in proportion. These were older adults, many with heart disease or risk factors, so the absolute risk for a healthy 30-year-old is likely far smaller. And these are relative increases: a 12% rise on a small risk is still a small risk. But the pattern is clear enough that <strong>more is not better</strong>. If you have had atrial fibrillation or palpitations, talk to your doctor before taking fish oil at any dose.</p>
<h2>Does fish oil cause bleeding?</h2>
<p>Less than its reputation suggests. A 2024 meta-analysis of 11 trials with 120,643 people found <strong>no overall increase in bleeding</strong> with omega-3 compared with control, including bleeding in the brain or gut. The exception was high-dose purified EPA, used as a prescription medicine for very high triglycerides: bleeding rose by about half in relative terms, but only by about 0.6 percentage points in absolute terms.</p>
<p>The NIH still advises caution: high doses of omega-3 may cause bleeding problems when taken with <strong>warfarin or other anticoagulant medicines</strong>. If you take one, tell your doctor before starting fish oil. They may want to check your INR.</p>
<h2>How much fish oil is too much?</h2>
<div class="tw"><table><thead><tr><th>EPA + DHA a day</th><th>What it is</th></tr></thead><tbody>
<tr><td>250–500 mg</td><td>A common amount in one or two everyday softgels</td></tr>
<tr><td>Up to 1 g</td><td>Typical supplement range; smallest increase in heart-rhythm risk in trials</td></tr>
<tr><td>2–4 g</td><td>Doses used in heart trials and prescription products, under medical care</td></tr>
<tr><td>5 g</td><td>The US FDA's ceiling for EPA + DHA from supplements</td></tr>
</tbody></table></div>
<p>Count <strong>EPA + DHA</strong>, not "fish oil". A capsule labelled 1,000 mg fish oil may hold only about 300 mg of EPA + DHA, and you will not know until you read the back of the label. Our <a href="/science/supplement-label-calculator/">supplement label calculator</a> does the maths. Note that the ICMR-NIN figure of about 2.2 g of omega-3 fats a day for Indian adults covers <strong>all</strong> omega-3 fats, mostly plant ALA from foods like mustard oil and flaxseed, not EPA and DHA alone.</p>
<h2>Fish oil capsules: when to take them to reduce side effects</h2>
<p>Take fish oil <strong>with a meal that contains some fat</strong>. A classic absorption study found that taking fish oil with a high-fat meal raised EPA absorption from natural fish oil from 69% to 90%, and roughly tripled absorption from ethyl ester concentrates, to about 60%. Taking it mid-meal rather than on an empty stomach is also the simplest step against heartburn and nausea. Morning or night matters less than taking it at the same meal each day. For more on timing and on rTG versus ethyl ester forms, see <a href="/ingredients/omega-3-rtg/">when to take fish oil and which form to choose</a>.</p>
<p>You will see tips such as freezing capsules or choosing enteric-coated softgels to cut burps. We found no good trials on these, so treat them as worth a try rather than proven.</p>
<h2>Cod liver oil is different</h2>
<p>The NCCIH points out that cod liver oil also contains <strong>vitamins A and D</strong>, in amounts that vary from product to product, and both can be harmful in excess. If you take cod liver oil with a multivitamin, add up the vitamin A and D from both. Plain fish oil and algal oil do not carry this issue.</p>
<h2>Who should check with a doctor first</h2>
<ul>
<li>Anyone taking <strong>warfarin or another blood thinner</strong>.</li>
<li>People with <strong>atrial fibrillation</strong>, palpitations or other heart rhythm problems.</li>
<li>People with a <strong>fish or shellfish allergy</strong>.</li>
<li>Anyone due for <strong>surgery</strong>: tell the surgeon about every supplement you take.</li>
<li>Pregnant or breastfeeding women, and anyone with a medical condition or on regular medicines.</li>
</ul>
<p>Prescription omega-3 medicines are not the same as supplements. The NCCIH notes that their make-up and testing differ, so their effects, good or bad, may not carry over to ordinary fish oil.</p>
<h2>How the Super Routine Night Pack fits</h2>
<p>The <a href="/night-pack/">Super Routine Night Pack</a> contains <strong>580 mg of EPA + DHA</strong> (360 mg EPA, 220 mg DHA) from fish oil in rTG form, taken after dinner. We kept it under 1 g a day on purpose, because of the dose pattern above. If you already take a separate fish oil, count both. Vegetarians who do not eat fish can read <a href="/science/omega-3-for-vegetarians-india/">omega-3 for vegetarians in India</a>, and anyone who would rather eat their omega-3 can see <a href="/science/omega-3-foods-india/">omega-3 rich fish and foods in India</a>.</p>
''',
 "faq": [
  ("What are the side effects of fish oil capsules?", "Usually mild: an unpleasant or fishy taste, burps, bad breath, heartburn, nausea, stomach discomfort, loose stools, headache and smelly sweat. Taking the capsule with a meal helps most people."),
  ("Is it safe to take fish oil every day?", "For most healthy adults, a daily dose up to about 1 g of EPA + DHA is a common supplement range. Large trials found a small rise in irregular heartbeat at 1 g or less and a larger rise above 1 g, so more is not better. Ask your doctor first if you take a blood thinner or have a heart rhythm problem."),
  ("Why does fish oil make me burp?", "Taking it in the middle of a meal that contains some fat is the simplest fix. Trials of prescription omega-3 found belching more often with products containing both EPA and DHA."),
  ("Does fish oil thin your blood?", "A 2024 analysis of 11 trials with over 120,000 people found no overall rise in bleeding with omega-3. High-dose purified EPA raised it slightly. The NIH still advises talking to your doctor if you take warfarin or another anticoagulant."),
 ],
 "sources": [S_OM_C, S_NCCIH_OM, S_GENCER, S_JAVAID, S_CHANG_O3, S_LAWSON, S_NIN],
},
# ---------------------------------------------------------------- FOLATE VS FOLIC ACID
{
 "path": SCI + "folate-vs-folic-acid/", "crumb": "Folate vs Folic Acid", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-12-31", "modified": "2026-12-31", "reviewed": "2026-12-31",
 "about": "Folate, folic acid and methylfolate (vitamin B9)",
 "title": "Folate vs Folic Acid vs Methylfolate: What's the Difference?",
 "description": "Folate is the vitamin B9 in food, folic acid the man-made form, methylfolate the active form. How they compare, Indian needs, Indian foods and the DFE maths.",
 "h1": "Folate vs folic acid vs methylfolate: what is the difference?",
 "blurb": "Food folate, folic acid and methylfolate compared: absorption, the DFE maths, the Indian requirement, the best Indian foods and who should be careful.",
 "answer": "<strong>Folate</strong> is vitamin B9 as it occurs in food. <strong>Folic acid</strong> is the man-made form used in most tablets and fortified atta; it is absorbed better than food folate (about 85% with food versus about 50%). <strong>Methylfolate</strong> (L-5-MTHF) is the active form your blood already carries, and the NIH says it is absorbed as well as or better than folic acid. Indian adults need <strong>300 mcg DFE (men)</strong> and <strong>220 mcg DFE (women)</strong> a day. The upper limit of 1,000 mcg applies to folic acid, not food folate.",
 "facts": [("Indian need", "300 mcg men, 220 mcg women"), ("Folic acid with food", "About 85% absorbed"), ("Food folate", "About 50% absorbed"), ("Upper limit", "1,000 mcg folic acid")],
 "body": '''
<p>The three names describe the same vitamin, B9, in different chemical forms. The differences matter for three practical questions: how much you actually absorb, how to read a label, and whether a pricier "methylfolate" product is worth it. This guide uses the NIH Office of Dietary Supplements folate fact sheet, the ICMR-NIN 2020 requirements for Indians, FSSAI fortification rules and the ICMR-NIN Indian Food Composition Tables.</p>
<h2>Folate, folic acid and methylfolate compared</h2>
<div class="tw"><table><thead><tr><th></th><th>Food folate</th><th>Folic acid</th><th>Methylfolate (L-5-MTHF)</th></tr></thead><tbody>
<tr><td>What it is</td><td>Natural forms in food (mostly polyglutamates)</td><td>Fully oxidised, man-made form</td><td>The main form of folate in blood</td></tr>
<tr><td>Where you find it</td><td>Greens, dals, beans, fruit</td><td>Most tablets, fortified atta, maida and rice</td><td>Some supplements</td></tr>
<tr><td>How much is absorbed</td><td>About 50%</td><td>At least 85% with food; nearly 100% on an empty stomach</td><td>Same as or more than folic acid (NIH)</td></tr>
<tr><td>Needs converting by the body?</td><td>Yes</td><td>Yes, in several steps</td><td>No, already active</td></tr>
<tr><td>Upper limit applies?</td><td>No</td><td>Yes, 1,000 mcg a day</td><td>No formal limit set</td></tr>
</tbody></table></div>
<h2>DFE: the unit on labels, explained</h2>
<p>Because the forms are absorbed differently, requirements are set in <strong>dietary folate equivalents (DFE)</strong>. The NIH conversion is:</p>
<ul>
<li>1 mcg DFE = 1 mcg food folate</li>
<li>1 mcg DFE = 0.6 mcg folic acid taken with food (so 1 mcg folic acid = 1.7 mcg DFE)</li>
<li>1 mcg DFE = 0.5 mcg folic acid on an empty stomach</li>
</ul>
<p>So a tablet with <strong>100 mcg of folic acid</strong> counts as <strong>170 mcg DFE</strong>. There is no official factor for methylfolate; US rules let makers use 1.7 or a lower factor of their own. When you compare labels, compare DFE, and check whether the label also shows the folic acid amount separately, because the upper limit is counted in folic acid, not DFE.</p>
<h2>How much folate do Indians need?</h2>
<div class="tw"><table><thead><tr><th></th><th>India (ICMR-NIN 2020)</th><th>US (NIH)</th></tr></thead><tbody>
<tr><td>Men</td><td>300 mcg DFE</td><td>400 mcg DFE</td></tr>
<tr><td>Women</td><td>220 mcg DFE</td><td>400 mcg DFE</td></tr>
<tr><td>Upper limit (adults)</td><td colspan="2">1,000 mcg a day of folic acid from supplements and fortified food (NIH)</td></tr>
</tbody></table></div>
<p>Indian figures come from the ICMR-NIN brief note, which uses reference weights of 65 kg for men and 55 kg for women. Pregnancy needs are higher and are set by your doctor; this guide does not cover them. For every nutrient on one page, see the <a href="/science/indian-rda-chart/">Indian RDA chart</a>.</p>
<h2>Best Indian foods for folate</h2>
<p>Values per normal portion from the ICMR-NIN Indian Food Composition Tables (raw weight; cooking can lower folate, so treat these as upper figures):</p>
<div class="tw"><table><thead><tr><th>Food</th><th>Portion</th><th>Folate</th><th>% of women's need (220 mcg)</th></tr></thead><tbody>
<tr><td>Palak (spinach)</td><td>100 g</td><td>142 mcg</td><td>65%</td></tr>
<tr><td>Kesar mango</td><td>150 g</td><td>136 mcg</td><td>62%</td></tr>
<tr><td>Sarson (mustard leaves)</td><td>100 g</td><td>110 mcg</td><td>50%</td></tr>
<tr><td>Matki (moth bean)</td><td>30 g dry</td><td>105 mcg</td><td>48%</td></tr>
<tr><td>Rajma</td><td>30 g dry</td><td>95 mcg</td><td>43%</td></tr>
<tr><td>Papaya</td><td>150 g</td><td>91 mcg</td><td>41%</td></tr>
<tr><td>Soya bean</td><td>30 g dry</td><td>86 mcg</td><td>39%</td></tr>
<tr><td>Methi leaves</td><td>100 g</td><td>75 mcg</td><td>34%</td></tr>
<tr><td>Lobia (chawli)</td><td>30 g dry</td><td>75 mcg</td><td>34%</td></tr>
<tr><td>Kala chana</td><td>30 g dry</td><td>70 mcg</td><td>32%</td></tr>
<tr><td>Bhindi</td><td>100 g</td><td>64 mcg</td><td>29%</td></tr>
<tr><td>Toor dal</td><td>30 g dry</td><td>32 mcg</td><td>15%</td></tr>
</tbody></table></div>
<p><strong>A typical day, worked out.</strong> Poha with milk for breakfast, four rotis, a small bowl of rice, two katoris of toor dal, aloo-tamatar sabzi and a banana come to about <strong>166 mcg</strong> of folate: below the need for both women and men. Add one serving of palak or sarson and the same day reaches about <strong>308 mcg</strong>. The difference between a low-folate and a good-folate day is often <strong>one bowl of greens or a whole-bean dal</strong>. Try your own meals in the <a href="/science/indian-food-nutrient-calculator/">Indian food nutrient calculator</a>.</p>
<h2>Fortified atta and rice: how much folic acid they add</h2>
<p>Under FSSAI fortification standards, fortified atta, maida and rice carry <strong>75 to 125 mcg of folic acid per kilogram</strong>, and the pack must say "fortified with" and show the fortification logo. That is 4.5 to 7.5 mcg in 60 g of atta (about two rotis), or roughly 8 to 13 mcg DFE. Useful, but small next to a bowl of greens. Fortification is voluntary unless the government makes it mandatory for a food, so check the pack.</p>
<h2>Is methylfolate better than folic acid?</h2>
<p>For most people, the honest answer is: <strong>not proven</strong>. Points from the NIH fact sheet:</p>
<ul>
<li>Methylfolate is absorbed <strong>as well as or better than</strong> folic acid, and does not need converting.</li>
<li>Some people carry a common <strong>MTHFR</strong> gene variant (677C&gt;T) that makes the body less efficient at producing active folate. About 10% of Asians and Caucasians carry two copies. Research on whether they benefit from methylfolate instead of folic acid is <strong>inconclusive</strong>.</li>
<li>For people who could become pregnant, the US CDC recommends <strong>400 mcg of folic acid</strong> a day, not methylfolate, even for those with the MTHFR variant.</li>
<li>When folic acid intake is high, <strong>unmetabolised folic acid</strong> appears in the blood. Small studies found it after single doses of 300 to 400 mcg but not 100 to 200 mcg. Whether this matters for health is not known.</li>
</ul>
<p>So methylfolate is a reasonable choice, and it is the form we use, but it is not a reason to pay much more or to switch from a folic acid product your doctor prescribed.</p>
<h2>Why too much folic acid can hide low B12</h2>
<p>The 1,000 mcg upper limit exists because of vitamin B12. Both deficiencies cause the same type of anaemia. High folic acid can correct the anaemia of B12 deficiency without fixing the nerve damage, so the B12 problem can go unnoticed, and the NIH notes concern that high folate may make B12-related anaemia and memory symptoms worse. This matters in India, where many vegetarians are low in B12. If you take folic acid, make sure your B12 is covered too: see <a href="/science/low-b12-signs-in-vegetarians/">signs of low B12 in vegetarians</a>.</p>
<h2>Who should be careful</h2>
<ul>
<li><strong>Methotrexate</strong>: folate can interfere with it in cancer treatment; talk to your oncologist. With low-dose methotrexate for arthritis or psoriasis, folate may reduce stomach side effects, so follow your doctor's plan.</li>
<li><strong>Anti-seizure medicines</strong> (phenytoin, carbamazepine, valproate): they can lower folate, and folate can lower their blood levels. Ask your doctor before adding any.</li>
<li><strong>Sulfasalazine</strong>: it reduces folate absorption; ask your doctor whether you need extra.</li>
<li>Women planning pregnancy: ask your doctor about the right dose and form.</li>
</ul>
<p>Low folate shows up as tiredness, weakness, poor concentration, headache, palpitations or a sore tongue, the same signs as low B12. A blood test, not guesswork, tells them apart.</p>
<h2>Folate in the Super Routine Day Pack</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> contains <strong>300 mcg DFE of folate as L-methylfolate</strong>, 100% of the Indian requirement for men and more than the 220 mcg for women, together with 2.2 mcg of vitamin B12, taken after breakfast. It is not a pregnancy supplement. See <a href="/ingredients/multivitamins/">every vitamin in the Day Pack with its form and dose</a>, how it compares in <a href="/science/best-multivitamin-in-india/">choosing a multivitamin in India</a>, and what women in particular need in <a href="/science/daily-vitamins-for-women-india/">daily vitamins for women in India</a>.</p>
''',
 "faq": [
  ("What is the difference between folate and folic acid?", "Folate is vitamin B9 as it occurs naturally in food such as greens and dals. Folic acid is the man-made form used in tablets and fortified flour. Folic acid is absorbed better: about 85% with food, against about 50% for food folate."),
  ("Is methylfolate better than folic acid?", "Methylfolate is the active form and is absorbed as well as or better than folic acid, says the NIH. Evidence that it gives better results for most people, including those with the MTHFR variant, is inconclusive. For pregnancy planning, the CDC recommends folic acid."),
  ("How much folate do I need a day in India?", "ICMR-NIN (2020) sets 300 mcg DFE a day for adult men and 220 mcg DFE for adult women. Pregnancy needs are higher and should be set by your doctor."),
  ("Which Indian foods are highest in folate?", "Per normal portion: palak, mango, sarson, matki, rajma, papaya, soya bean, methi and lobia. One serving of greens can supply half or more of a woman's daily need."),
 ],
 "sources": [S_FOL, S_NIN, S_FSSAI_FORT, S_IFCT],
},
# ---------------------------------------------------------------- MULTIVITAMIN SIDE EFFECTS
{
 "path": SCI + "multivitamin-side-effects/", "crumb": "Multivitamin Side Effects", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-12-30", "modified": "2026-12-30", "reviewed": "2026-12-30",
 "about": "Side effects of multivitamin and multimineral supplements",
 "title": "Multivitamin Side Effects: Causes, Fixes and Night Use",
 "description": "Multivitamin side effects, from nausea and constipation to yellow urine, and the nutrient behind each. Can you take it at night, and who should be careful.",
 "h1": "Multivitamin side effects: what causes them and how to avoid them",
 "blurb": "Nausea, constipation, bright yellow urine and flushing traced to the nutrient behind each, plus whether you can take a multivitamin at night.",
 "answer": "A multivitamin with doses near the daily requirement is unlikely to harm a healthy adult, says the NIH. The side effects people notice usually come from <strong>one ingredient</strong>: <strong>nausea</strong> from iron or zinc on an empty stomach, <strong>constipation</strong> from iron or calcium, <strong>bright yellow urine</strong> from vitamin B2 (harmless), and <strong>flushing</strong> from the nicotinic acid form of niacin. Most are avoided by taking it <strong>with a meal</strong>. Real risks come from stacking products above the upper limits.",
 "facts": [("Take it", "With a meal"), ("Yellow urine", "Vitamin B2, harmless"), ("Iron upper limit", "45 mg/day"), ("Zinc upper limit", "40 mg/day")],
 "body": '''
<p>"Side effects" lists for multivitamins usually read like a medicine leaflet: nausea, headache, upset stomach, all with no explanation. A multivitamin is 15 to 25 separate nutrients, and when something goes wrong it is almost always one of them. Find that one and you can usually fix the problem without stopping. This guide uses the NIH Office of Dietary Supplements fact sheets.</p>
<h2>Side effect finder: symptom, likely cause, what to do</h2>
<div class="tw"><table><thead><tr><th>What you notice</th><th>Most likely cause</th><th>What helps</th></tr></thead><tbody>
<tr><td>Nausea or stomach upset soon after</td><td>Iron or zinc taken without food</td><td>Take it with a full meal, not with tea on an empty stomach</td></tr>
<tr><td>Constipation</td><td>Iron; calcium carbonate</td><td>Take with food; ask whether you need the iron; calcium citrate causes less</td></tr>
<tr><td>Gas or bloating</td><td>Calcium carbonate</td><td>Split calcium into doses of 500 mg or less, with meals</td></tr>
<tr><td>Bright yellow urine</td><td>Vitamin B2 (riboflavin)</td><td>Nothing; it is harmless</td></tr>
<tr><td>Red, warm, tingling skin on face and chest</td><td>Niacin as nicotinic acid, 30 mg or more</td><td>Choose a product with nicotinamide, or a lower dose</td></tr>
<tr><td>Headache or dizziness</td><td>High zinc or high nicotinic acid</td><td>Check the label against the upper limits below</td></tr>
<tr><td>Loose stools</td><td>Magnesium, if the product has a lot</td><td>Keep supplemental magnesium under 350 mg a day</td></tr>
</tbody></table></div>
<p>If a symptom is severe, does not settle, or you have a rash, swelling or breathing trouble, stop the product and see a doctor.</p>
<h2>Nausea: the most common complaint</h2>
<p>Iron is the usual cause. The NIH says supplemental iron at 45 mg a day or more can cause nausea and constipation, and that stomach upset, abdominal pain and vomiting are worse <strong>when food is not taken at the same time</strong>. Zinc is the second suspect: high intakes can cause nausea, vomiting, loss of appetite, dizziness and headaches. The adult upper limit for zinc is 40 mg a day.</p>
<p>The fix is usually simple: take the multivitamin in the middle of or right after a proper meal, not first thing in the morning with only chai. If nausea continues, look at the iron. Many adults, including most men, do not need a multivitamin with iron at all; our guide to <a href="/science/best-multivitamin-in-india/">choosing the best multivitamin in India</a> explains who does.</p>
<h2>Constipation and bloating</h2>
<p>Iron and calcium carbonate are the two common causes. The NIH notes that calcium carbonate causes more gas, bloating and constipation than calcium citrate, especially in older adults. A general multivitamin rarely has much calcium; a separate calcium tablet usually does. If you need calcium, food may be the gentler route: see <a href="/science/calcium-rich-foods-india/">calcium rich foods in India</a>.</p>
<h2>Bright yellow urine: harmless</h2>
<p>Vitamin B2 (riboflavin) is a yellow compound, and the body passes out what it does not need in urine. The NIH lists discoloured urine as a minimal side effect even at 400 mg a day, about 160 times the Indian requirement, and no upper limit has been set for riboflavin. Neon-yellow urine after a B-complex or multivitamin does not mean the vitamins are "wasted" or that your kidneys are struggling.</p>
<h2>Flushing: check which form of niacin is on the label</h2>
<p>The NIH says <strong>30 mg or more of nicotinic acid</strong> from supplements can turn the skin of the face, arms and chest red, with burning, tingling or itching, and sometimes headache or dizziness. The adult upper limit for supplemental niacin is 35 mg a day. Most daily multivitamins use <strong>nicotinamide</strong> (niacinamide) at near the requirement instead; flushing is not listed for nicotinamide, whose side effects appear only at 500 mg a day or more.</p>
<h2>Too much: the side effects that matter more</h2>
<p>The NIH says a basic multivitamin with nutrients near the recommended amounts should pose no safety risk to healthy people. The risk rises when people take <strong>several supplements plus fortified foods</strong> and add up past the upper limits. The ones to watch:</p>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>Indian daily need (adult)</th><th>Upper limit (NIH)</th><th>Why it matters</th></tr></thead><tbody>
<tr><td>Vitamin A (preformed, retinyl)</td><td>1,000 mcg men, 840 mcg women</td><td>3,000 mcg (10,000 IU)</td><td>Excess in pregnancy can cause birth defects</td></tr>
<tr><td>Iron</td><td>19 mg men, 29 mg women</td><td>45 mg</td><td>Nausea, constipation; fatal poisoning in young children</td></tr>
<tr><td>Zinc</td><td>17 mg men, 13 mg women</td><td>40 mg</td><td>50 mg or more for weeks can lower copper</td></tr>
<tr><td>Niacin (nicotinic acid)</td><td>18 mg men, 14 mg women</td><td>35 mg from supplements</td><td>Flushing from 30 mg</td></tr>
<tr><td>Folic acid</td><td>300 mcg men, 220 mcg women (folate)</td><td>1,000 mcg from supplements</td><td>About 4% of folic acid supplement users exceed it</td></tr>
<tr><td>Calcium</td><td>1,000 mg</td><td>2,500 mg (2,000 mg over 50)</td><td>Constipation; kidney stone risk at high supplement intakes</td></tr>
</tbody></table></div>
<p>Indian requirements are from ICMR-NIN (2020). The full list is in our <a href="/science/indian-rda-chart/">Indian RDA chart</a>, and <a href="/science/is-it-safe-to-take-supplements-every-day/">is it safe to take supplements every day?</a> covers how daily stacks go over the limits. Two more warnings from the NIH:</p>
<ul>
<li><strong>Smokers</strong> (and possibly former smokers) should avoid products with large amounts of beta-carotene or vitamin A. In trials, high-dose beta-carotene raised lung cancer rates in smokers.</li>
<li><strong>Warfarin:</strong> vitamin K can reduce its effect. Talk to your doctor before any multivitamin with vitamin K, including vitamin K2.</li>
</ul>
<h2>Can you take a multivitamin at night?</h2>
<p>Yes, if night is when you eat a proper meal. What matters is the food, not the clock:</p>
<ul>
<li>Vitamins A, D, E and K need some fat to be absorbed. In a clinic study, people who moved their vitamin D to their <strong>largest meal</strong> of the day raised their blood levels by about half.</li>
<li>Iron and zinc cause less nausea with food, and calcium carbonate is absorbed best with a meal.</li>
<li>Taking it on an empty stomach at bedtime is the version most likely to upset your stomach.</li>
</ul>
<p>Some people say B vitamins at night keep them awake. We found no good trial evidence either way. If you notice it, move the multivitamin to breakfast or lunch. Our <a href="/science/when-to-take-vitamins-chart/">vitamin timing chart</a> shows which supplements suit morning and which suit night, and <a href="/science/best-supplements-to-take-in-the-morning/">the best supplements to take in the morning</a> covers breakfast in detail.</p>
<h2>Who should check with a doctor first</h2>
<ul>
<li>Pregnant women or women planning pregnancy: use a prenatal product chosen with your doctor, because of vitamin A and folate.</li>
<li>Anyone taking warfarin, thyroid medicine, antibiotics or other regular medicines. Iron, zinc and calcium can block some antibiotics and thyroid tablets; leave the gaps shown in our timing chart.</li>
<li>People with kidney disease, or a history of kidney stones.</li>
<li>Smokers choosing a product with beta-carotene.</li>
<li>Parents: keep every iron-containing supplement out of children's reach. Iron is a leading cause of poisoning deaths in children under 6.</li>
</ul>
<h2>How the Super Routine Day Pack is built around these side effects</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> is a multivitamin and multimineral sachet taken after breakfast. Its 13 vitamins and 7 trace minerals are at 100% of the requirement, with niacin as nicotinamide (14 mg), zinc at 17 mg, vitamin A at 1,000 mcg, and <strong>no iron and no calcium</strong>. It does contain vitamin B2, so yellow urine is expected, and vitamin K2, so ask your doctor first if you take warfarin. If you are pregnant, ask your doctor before using it. See <a href="/ingredients/multivitamins/">every vitamin, its form and dose</a>.</p>
''',
 "faq": [
  ("What are the side effects of taking a multivitamin daily?", "At doses near the daily requirement, usually none. The ones people notice are nausea (often from iron or zinc on an empty stomach), constipation (iron or calcium), bright yellow urine (vitamin B2, harmless) and flushing (nicotinic acid). Taking it with a meal prevents most of them."),
  ("Why does my urine turn bright yellow after a multivitamin?", "Vitamin B2 (riboflavin) is yellow, and the body passes out what it does not need in urine. The NIH treats discoloured urine as a minimal, harmless side effect."),
  ("Can multivitamins cause constipation?", "Yes, mainly those with iron, and calcium carbonate tablets. Taking them with food helps. If you do not need iron, a multivitamin without it may suit you better."),
  ("Is it OK to take a multivitamin at night?", "Yes, if you take it with your evening meal. Fat-soluble vitamins need food, and iron and zinc cause less nausea with a meal. An empty stomach at bedtime is the version most likely to upset your stomach."),
 ],
 "sources": [S_MVMS, S_FE, S_ZN, S_NIAC, S_RIBO, S_CA, S_NCCIH_SLEEP, S_NIN, S_MULLIGAN],
},
# ---------------------------------------------------------------- VITAMIN D FROM SUNLIGHT AND FOOD IN INDIA
{
 "path": SCI + "vitamin-d-sunlight-and-food-india/", "crumb": "Vitamin D From Sunlight and Food", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-12-29", "modified": "2026-12-29", "reviewed": "2026-12-29",
 "about": "Vitamin D from sunlight and food in India",
 "title": "Vitamin D From Sunlight in India: Best Time, Minutes, Foods",
 "description": "When Indian sun makes the most vitamin D, how many minutes are suggested, why winter sun in the north may not be enough, and which foods have vitamin D.",
 "h1": "Vitamin D from sunlight and food in India: what actually works",
 "blurb": "Indian studies on the best hours for sun, why early morning sun does little, why winter sun in the north may not raise levels, and food sources.",
 "answer": "Your skin makes vitamin D from UVB light, and Indian studies found UVB is strongest <strong>between about 11 am and 1 or 2 pm</strong>, not in the early morning. The NIH says roughly <strong>5 to 30 minutes of midday sun on the face, arms, hands and legs, at least twice a week</strong>, is often enough. In India, though, low vitamin D is common despite the sunshine, winter sun in the north may not raise levels, and food gives little. Adults need <strong>600 IU a day</strong> (ICMR-NIN).",
 "facts": [("Adults need", "600 IU/day"), ("Strongest UVB", "About 11 am to 2 pm"), ("Through a window", "No vitamin D"), ("1 egg yolk", "About 44 IU")],
 "body": '''
<p>Advice about the "right time" for sunlight is everywhere in India, and much of it disagrees. This guide uses measurements made in India, plus the NIH Office of Dietary Supplements, to answer the practical questions: when, how long, and what to do when sunlight is not enough.</p>
<h2>What time of day makes the most vitamin D in India?</h2>
<p>Two Indian studies measured it directly:</p>
<ul>
<li><strong>Tirupati, south India:</strong> researchers exposed the skin's vitamin D precursor to sunlight every hour from 8 am to 4 pm for over a year. Conversion to vitamin D was highest <strong>between 11 am and 2 pm in every season</strong>. The authors conclude that sun in those hours promotes vitamin D production year round at that latitude.</li>
<li><strong>Four zones of India (north, north-east, west and south):</strong> UVB was measured every hour from 10 am to 3 pm for a year. It was highest <strong>between 11 am and 1 pm</strong> throughout the year in all locations. The north-east had consistently low UVB.</li>
</ul>
<p>So the popular advice to sit in the 7 to 9 am sun is pleasant, but early morning light carries little UVB. If your goal is vitamin D, late morning to early afternoon is what the Indian measurements support.</p>
<h2>How many minutes of sun do you need?</h2>
<p>The NIH says some researchers suggest about <strong>5 to 30 minutes of sun between 10 am and 4 pm</strong>, on the face, arms, hands and legs without sunscreen, daily or at least twice a week, usually leads to enough vitamin D. Treat this as a rough guide, not a prescription. The same fact sheet lists what lowers the amount you make:</p>
<div class="tw"><table><thead><tr><th>Factor</th><th>Effect on vitamin D made in the skin</th></tr></thead><tbody>
<tr><td>Time of day</td><td>Little UVB early or late; most around midday</td></tr>
<tr><td>Season and day length</td><td>Less in winter</td></tr>
<tr><td>Cloud cover and smog</td><td>Reduce UVB reaching you</td></tr>
<tr><td>Darker skin</td><td>More melanin means less vitamin D from the same sun</td></tr>
<tr><td>Older age</td><td>Older skin makes less</td></tr>
<tr><td>Sunscreen</td><td>SPF 8 or more appears to block the UVB that makes vitamin D</td></tr>
<tr><td>Glass</td><td>Blocks UVB: sun through a window, or in a closed car, makes none</td></tr>
<tr><td>Little skin exposed</td><td>The suggestion assumes face, arms, hands and legs</td></tr>
</tbody></table></div>
<h2>Is Indian sunshine enough? What the studies found</h2>
<p>Living in a sunny country does not guarantee good levels:</p>
<ul>
<li><strong>Winter in the north:</strong> in the four-zone study, schoolchildren sat in the sun for 30 minutes a day, between 11 am and noon, with about 10% of the body exposed, for four weeks of winter. Their average blood vitamin D did not rise; it fell slightly, from 6.3 to 5.1 ng/mL. The authors concluded that supplements are needed in those months.</li>
<li><strong>Delhi:</strong> a study of healthy groups found low vitamin D in every group except the one with the most direct sunlight.</li>
<li><strong>Even very active outdoor adults:</strong> young paramilitary recruits with good diet, plenty of sun and daily outdoor exercise averaged 18.4 ng/mL (men) and 25.3 ng/mL (women). The NIH treats 20 ng/mL or more as generally adequate, so many of the men were below it.</li>
</ul>
<p>The honest summary: midday sun helps, especially outside winter, but office work, darker skin, covered clothing, pollution and winter all cut into it. Many Indians end up low despite the sunshine.</p>
<h2>Vitamin D from food: why it rarely covers 600 IU</h2>
<p>Few foods contain much vitamin D, and most Indian staples have almost none. These are the NIH's values, shown against the 600 IU Indian requirement:</p>
<div class="tw"><table><thead><tr><th>Food</th><th>Vitamin D</th><th>Share of 600 IU</th></tr></thead><tbody>
<tr><td>Cod liver oil, 1 tablespoon</td><td>1,360 IU</td><td>227%</td></tr>
<tr><td>Trout, cooked, 85 g</td><td>645 IU</td><td>108%</td></tr>
<tr><td>Salmon, cooked, 85 g</td><td>570 IU</td><td>95%</td></tr>
<tr><td>Mushrooms exposed to UV light, half a cup</td><td>366 IU</td><td>61%</td></tr>
<tr><td>Milk fortified with vitamin D, 1 cup</td><td>120 IU</td><td>20%</td></tr>
<tr><td>Egg, 1 large (in the yolk)</td><td>44 IU</td><td>7%</td></tr>
</tbody></table></div>
<p>For a vegetarian, that leaves fortified foods and mushrooms grown under UV light, and only when the label says so. Check the vitamin D amount on any milk or oil sold as fortified.</p>
<h2>Sun safety: getting vitamin D without harming your skin</h2>
<ul>
<li>The NIH calls ultraviolet radiation a carcinogen and says limiting sun exposure is still sensible. Short exposure is the idea; burning is never needed.</li>
<li>After your few minutes, cover up or use sunscreen as usual.</li>
<li>Experts do not believe sunlight itself causes vitamin D toxicity. Supplements can: too much raises blood calcium and can cause nausea, vomiting, muscle weakness, extreme thirst and kidney stones.</li>
<li>If you have had skin cancer or a skin condition, ask your doctor what sun exposure is safe for you.</li>
</ul>
<h2>When to test, and when a supplement makes sense</h2>
<p>The NIH lists people with limited sun exposure, darker skin, obesity, older adults and people with conditions that limit fat absorption as more likely to be low. If that is you, or you work indoors through winter, a blood test for 25(OH)D tells you where you stand. A low result usually means a doctor-led course, then a daily maintenance dose; our guide to <a href="/science/vitamin-d-60000-iu-vs-daily-600-iu/">60,000 IU weekly vs 600 IU daily</a> explains the difference. For daily use, take vitamin D with a meal, as explained in <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take vitamin D3 and B12</a>.</p>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> gives 600 IU of vitamin D3 with vitamin K2 after breakfast, matching the adult requirement. Read more about <a href="/ingredients/vitamin-d3-k2/">vitamin D3 and K2: benefits, dosage and timing</a>, or see every daily need in the <a href="/science/indian-rda-chart/">Indian RDA chart</a>. If you take warfarin, ask your doctor before any product with vitamin K2.</p>
''',
 "faq": [
  ("Is morning sunlight at 7 to 8 am good for vitamin D?", "Not very. Indian measurements found UVB, the light that makes vitamin D, is low in the early morning and highest between about 11 am and 1 or 2 pm."),
  ("How many minutes of sunlight do I need for vitamin D in India?", "The NIH cites a rough guide of 5 to 30 minutes of midday sun on the face, arms, hands and legs, at least twice a week. Darker skin, winter, smog and covered clothing mean you make less, so it is not a guarantee."),
  ("Does sunlight through a window give vitamin D?", "No. Glass blocks UVB, so sitting by a closed window or in a closed car does not make vitamin D."),
  ("Which Indian vegetarian food has the most vitamin D?", "Very few have much. Mushrooms grown under UV light and milk or other foods fortified with vitamin D are the main vegetarian options. Check the label for the amount."),
 ],
 "sources": [S_D, S_NIN,
  ("Harinarayan et al. (2013), Dermato-Endocrinology: vitamin D status and sun exposure in India (Tirupati)", "https://doi.org/10.4161/derm.23873"),
  ("Marwaha et al. (2016), Osteoporosis International: regional and seasonal variations in UVB and vitamin D synthesis in India", "https://doi.org/10.1007/s00198-015-3427-0"),
  ("Goswami et al. (2000), American Journal of Clinical Nutrition: low 25-hydroxyvitamin D in healthy subjects in Delhi", "https://doi.org/10.1093/ajcn/72.2.472"),
  ("Tandon et al. (2003), National Medical Journal of India: bone mineral parameters in healthy young Indian adults with optimal vitamin D availability", "https://pubmed.ncbi.nlm.nih.gov/14765619/")],
},
# ---------------------------------------------------------------- IS IT SAFE TO TAKE SUPPLEMENTS EVERY DAY
{
 "path": SCI + "best-multivitamin-in-india/", "crumb": "Best Multivitamin in India", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-12-28", "modified": "2026-12-28", "reviewed": "2026-12-28",
 "about": "Choosing a multivitamin and multimineral supplement in India",
 "title": "Best Multivitamin in India: How to Choose by the Label",
 "description": "How to pick the best multivitamin in India for daily use: the Indian RDA for men and women, a 7-point label check, iron, side effects and when to take it.",
 "h1": "Best multivitamin in India: how to choose one by the label",
 "blurb": "A 7-point label check for any multivitamin multimineral tablet, with the Indian daily requirement for men and women side by side.",
 "answer": "The best multivitamin is the one that <strong>fills your gaps at close to 100% of the Indian daily requirement</strong>, without megadoses. Look for about <strong>600 IU of vitamin D</strong>, <strong>2.2 mcg of vitamin B12</strong> and <strong>13 to 17 mg of zinc</strong>. Choose iron only if you need it. Take one product, with a meal, and never two multivitamins together.",
 "facts": [("Vitamin D", "600 IU"), ("Vitamin B12", "2.2 mcg"), ("Zinc", "17 mg men, 13 mg women"), ("Take it", "With a meal")],
 "body": '''
<p>Most "best multivitamin" lists rank products by sales or ratings. Ratings tell you about taste and delivery, not about doses. This guide gives you the numbers to check any multivitamin tablet, capsule or sachet yourself. We make a daily supplement too, so we have not ranked or named other brands.</p>
<h2>Indian daily requirement: what a good multivitamin should be near</h2>
<p>These figures assume moderate activity. The <a href="/science/indian-rda-chart/">full Indian RDA chart</a> also covers sedentary adults, pregnancy and upper limits.</p>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>Men</th><th>Women</th></tr></thead><tbody>
<tr><td>Vitamin A</td><td>1,000 mcg</td><td>840 mcg</td></tr>
<tr><td>Vitamin C</td><td>80 mg</td><td>65 mg</td></tr>
<tr><td>Vitamin D</td><td>600 IU (15 mcg)</td><td>600 IU (15 mcg)</td></tr>
<tr><td>Vitamin B1</td><td>1.8 mg</td><td>1.7 mg</td></tr>
<tr><td>Vitamin B2</td><td>2.5 mg</td><td>2.4 mg</td></tr>
<tr><td>Vitamin B3</td><td>18 mg</td><td>14 mg</td></tr>
<tr><td>Vitamin B6</td><td>2.4 mg</td><td>1.9 mg</td></tr>
<tr><td>Folate</td><td>300 mcg</td><td>220 mcg</td></tr>
<tr><td>Vitamin B12</td><td>2.2 mcg</td><td>2.2 mcg</td></tr>
<tr><td>Zinc</td><td>17 mg</td><td>13 mg</td></tr>
<tr><td>Iron</td><td>19 mg</td><td>29 mg</td></tr>
<tr><td>Iodine</td><td>150 mcg</td><td>150 mcg</td></tr>
<tr><td>Magnesium</td><td>440 mg</td><td>370 mg</td></tr>
<tr><td>Calcium</td><td>1,000 mg</td><td>1,000 mg</td></tr>
</tbody></table></div>
<p>These are the adult values in the ICMR-National Institute of Nutrition 2020 brief note. They cover food and supplements together, so a tablet does not need to reach 100% of everything. Pregnancy and breastfeeding change these numbers; use a prenatal product chosen with your doctor.</p>
<h2>The 7-point multivitamin label check</h2>
<ol>
<li><strong>Are the amounts printed for every nutrient?</strong> If the label shows only a blend weight, you cannot judge it.</li>
<li><strong>Vitamin D near 600 IU.</strong> Some labels use mcg; 15 mcg is the same. Use our <a href="/science/supplement-label-calculator/">vitamin D IU to mcg calculator</a>.</li>
<li><strong>Vitamin B12 at 2.2 mcg or more.</strong> This matters most for vegetarians, because B12 occurs naturally only in animal foods. The NIH says no form of B12 has been shown to be better than another.</li>
<li><strong>Zinc between 13 and 17 mg.</strong> The upper limit from all sources is 40 mg a day, and long-term excess can lower copper.</li>
<li><strong>Iron only if you need it.</strong> See the section below.</li>
<li><strong>No megadoses of vitamin A.</strong> It is stored in the body. If you eat liver or take cod liver oil, add those up too.</li>
<li><strong>A batch lab report and an FSSAI licence number.</strong> Ask the brand for the report if it is not on the website.</li>
</ol>
<h2>Multivitamin with iron or without?</h2>
<p>Women need 29 mg of iron a day and men 19 mg, mostly from food. Women with heavy periods and vegetarians are more likely to run short. The upper limit is 45 mg a day from food and supplements, and iron can cause constipation, nausea and stomach pain. If you are unsure, ask your doctor for a blood test first. Keep any iron product away from children, because an overdose can be fatal. Food comes first: see our chart of <a href="/science/iron-rich-foods-india/">iron rich foods in India</a>.</p>
<h2>Multivitamin vs multimineral: what is the difference?</h2>
<p>A multivitamin strictly means vitamins only. Most tablets sold as multivitamins also contain minerals, and "multivitamin multimineral" on the label makes that clear. Two minerals rarely fit in full: <strong>calcium and magnesium</strong> are needed in hundreds of milligrams, so a single tablet holds only a small share. If you need more of either, food or a separate product does it better; see <a href="/science/calcium-rich-foods-india/">calcium rich foods in India</a>. Read about <a href="/ingredients/trace-minerals/">trace minerals</a> and <a href="/ingredients/magnesium-glycinate/">magnesium glycinate</a>.</p>
<h2>Best multivitamin for men, women and vegetarians</h2>
<div class="tw"><table><thead><tr><th>You are</th><th>Check first</th></tr></thead><tbody>
<tr><td>A man with a mixed diet</td><td>Vitamin D, zinc, little or no iron</td></tr>
<tr><td>A woman with periods</td><td>Iron need, folate, vitamin D</td></tr>
<tr><td>Vegetarian or vegan</td><td>B12, zinc, iron; ask whether the vitamin D3 and capsule are vegetarian</td></tr>
<tr><td>Over 50</td><td>B12 and vitamin D; medicines you take</td></tr>
<tr><td>Planning a pregnancy</td><td>A prenatal supplement from your doctor, not a general multivitamin</td></tr>
</tbody></table></div>
<p>More detail: <a href="/science/daily-vitamins-for-women-india/">daily vitamins for women in India</a> and <a href="/science/supplements-for-men-india/">daily supplements for men in India</a>.</p>
<h2>Does a daily multivitamin work?</h2>
<p>It works for what it is meant to do: raise your intake of nutrients you are short of. It is not proven to prevent heart disease or cancer in healthy adults. Do not expect a burst of energy either. The NIH says extra B12, for example, does not improve energy in people who already get enough. If you eat well and your blood tests are normal, you may not need one.</p>
<h2>Side effects and who should ask a doctor</h2>
<ul>
<li>Nausea is more likely on an empty stomach, especially with iron or zinc.</li>
<li>Vitamin K can interfere with warfarin.</li>
<li>Iron, zinc, calcium and magnesium can block some antibiotics and thyroid tablets. Our <a href="/science/when-to-take-vitamins-chart/">vitamin timing chart</a> shows the gaps to leave.</li>
<li>Ask your doctor first if you are pregnant, have kidney disease or take regular medicines.</li>
</ul>
<p>For each symptom and the nutrient usually behind it, see <a href="/science/multivitamin-side-effects/">multivitamin side effects and how to avoid them</a>.</p>
<h2>How the Super Routine Day Pack compares with this checklist</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> is a multivitamin and multimineral sachet with <a href="/ingredients/multivitamins/">13 vitamins</a> and 7 trace minerals: 600 IU of vitamin D3, 2.2 mcg of B12 and 17 mg of zinc, plus L-theanine and Panax ginseng at 200 mg each. It has <strong>no iron and no calcium</strong>, so it is not the right choice if you need those. It comes with a <a href="/night-pack/">Night Pack</a> at ₹1,489 a month and launches in February 2027. If you want only a basic multivitamin, a simple tablet that passes the seven checks will cost less.</p>
<p>Still deciding what you need at all? Read our guide to the <a href="/science/best-daily-supplements-india/">best daily supplements in India</a>.</p>
''',
 "faq": [
  ("Which multivitamin is best for daily use?", "One that gives vitamins and minerals at close to the Indian daily requirement, with no megadoses: about 600 IU of vitamin D, 2.2 mcg of B12 and 13 to 17 mg of zinc. Choose iron only if you need it."),
  ("Can I take a multivitamin every day?", "Most healthy adults can take one multivitamin a day when the amounts are near the daily requirement. Do not combine two multivitamins, and ask your doctor if you take regular medicines."),
  ("When should I take a multivitamin, morning or night?", "With a meal that contains some fat, because vitamins A, D, E and K need it. Breakfast or lunch is easiest to remember. The meal matters more than the hour."),
  ("Is a multivitamin with minerals better than one without?", "It covers more gaps, such as zinc, iodine and selenium. Check the amounts, and whether you want the version with iron."),
 ],
 "sources": [S_NIN, S_MVMS, S_D, S_B12, S_FE, S_ZN],
},
{
 "path": SCI + "magnesium-glycinate-vs-citrate/", "crumb": "Magnesium Glycinate vs Citrate", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-12-28", "modified": "2026-12-28", "reviewed": "2026-12-28",
 "about": "Magnesium glycinate compared with magnesium citrate and oxide",
 "title": "Magnesium Glycinate vs Citrate vs Oxide: Which Is Better?",
 "description": "Magnesium glycinate vs citrate vs oxide compared: absorption, stomach comfort, elemental magnesium, sleep and constipation, and which form suits you.",
 "h1": "Magnesium glycinate vs citrate vs oxide: which is better?",
 "blurb": "Absorption, stomach comfort, elemental magnesium and what the trials really show, plus which form suits sleep, constipation or a daily top-up.",
 "answer": "For a <strong>daily top-up</strong>, <strong>magnesium glycinate</strong> is the usual choice because it is gentle on the stomach. <strong>Citrate</strong> has better evidence for absorption and suits people who also tend to be constipated. <strong>Oxide</strong> holds the most magnesium per tablet but is absorbed less well. The dose of elemental magnesium matters more than the form.",
 "facts": [("Gentlest", "Glycinate"), ("Best absorption evidence", "Citrate"), ("Most magnesium by weight", "Oxide, 60%"), ("Limit from supplements", "350 mg/day")],
 "body": '''
<h2>Magnesium glycinate vs citrate vs oxide at a glance</h2>
<div class="tw"><table><thead><tr><th></th><th>Glycinate (bisglycinate)</th><th>Citrate</th><th>Oxide</th></tr></thead><tbody>
<tr><td>Bound to</td><td>Glycine, an amino acid</td><td>Citric acid</td><td>Oxygen</td></tr>
<tr><td>Magnesium by weight</td><td>About 14%</td><td>About 11 to 16%</td><td>About 60%</td></tr>
<tr><td>Absorption evidence</td><td>Small, mixed studies</td><td>More bioavailable than oxide (NIH)</td><td>Lower (NIH)</td></tr>
<tr><td>Stomach</td><td>Gentle for most people</td><td>Can loosen stools</td><td>Among the forms most linked to diarrhoea</td></tr>
<tr><td>Usually chosen for</td><td>Daily top-up, evening routine</td><td>Daily top-up with a tendency to constipation</td><td>Antacids and low-cost tablets</td></tr>
</tbody></table></div>
<h2>Which form is absorbed best?</h2>
<p>The NIH says magnesium aspartate, citrate, lactate and chloride are more bioavailable than oxide and sulfate. It does not rank glycinate, and you should be wary of labels that claim it is "the most absorbable".</p>
<p>Two human studies show why. In 12 patients who had part of the small bowel removed, absorption was almost the same for glycinate and oxide overall (23.5% against 22.8%). Glycinate did better only in the four patients who absorbed oxide worst, and all 12 tolerated it better. In a 2024 study of 40 healthy adults, blood magnesium rose after oxide and after citrate at one time point each, and did not rise significantly after bisglycinate. That study tested a competing ingredient and had authors from the company behind it, so it is not the last word.</p>
<h2>Which is better for sleep?</h2>
<p>Glycinate has the most direct trial. In 155 adults with poor sleep, 250 mg of elemental magnesium as bisglycinate lowered an insomnia score slightly more than placebo over four weeks. The authors called the effect small. No large trial has compared glycinate with citrate for sleep, so nobody can say which wins. Details are in our <a href="/ingredients/magnesium-glycinate/">magnesium glycinate guide</a>.</p>
<h2>Which is better for constipation?</h2>
<p>Citrate, because it draws water into the bowel. That is also its drawback if your stomach is sensitive. If constipation lasts more than a couple of weeks, or comes with bleeding or weight loss, see a doctor rather than changing supplements.</p>
<h2>Is magnesium bisglycinate the same as glycinate?</h2>
<p>Yes, in practice. Bisglycinate means one magnesium bound to two glycine molecules, which is what most labels mean by glycinate. "Chelated magnesium glycinate" describes the same bond. The word to look for is <strong>buffered</strong>: it means magnesium oxide has been added, which raises the magnesium figure and lowers the comfort advantage.</p>
<h2>How to compare two magnesium labels</h2>
<ol>
<li>Find the <strong>elemental magnesium</strong> per serving, not the compound weight.</li>
<li>Check how many tablets make one serving.</li>
<li>Keep the total from supplements at or below 350 mg a day.</li>
<li>Look for "buffered" or "with magnesium oxide" in the ingredients.</li>
</ol>
<p>Our free <a href="/science/supplement-label-calculator/">elemental magnesium calculator</a> does the maths, and <a href="/science/elemental-magnesium-explained/">elemental magnesium explained</a> covers other forms.</p>
<h2>Who should be careful with any form</h2>
<ul>
<li><strong>Kidney disease:</strong> do not take magnesium without medical advice.</li>
<li><strong>Antibiotics such as doxycycline or ciprofloxacin:</strong> take them at least 2 hours before, or 4 to 6 hours after, magnesium.</li>
<li><strong>Osteoporosis tablets such as alendronate:</strong> keep 2 hours apart.</li>
<li><strong>Diuretics and long-term acidity medicines:</strong> these can change magnesium levels, so ask your doctor.</li>
</ul>
<h2>Why we use glycinate in the Night Pack</h2>
<p>The Super Routine <a href="/night-pack/">Night Pack</a> uses magnesium glycinate giving 300 mg of elemental magnesium. We chose it for stomach comfort in something taken every evening, not because it is proven to absorb better. If constipation is your main concern, citrate may suit you more.</p>
''',
 "faq": [
  ("Is magnesium glycinate or citrate better?", "Glycinate is the gentler choice for daily use. Citrate has better evidence for absorption and can help if you tend to be constipated. Compare the elemental magnesium per serving either way."),
  ("Can I take magnesium glycinate and citrate together?", "You can, but add up the elemental magnesium from both and stay at or below 350 mg a day from supplements. There is no clear benefit in combining them."),
  ("Why is magnesium oxide so common?", "It is cheap and contains about 60% magnesium, so tablets can be small. It is less bioavailable than citrate and is among the forms most linked to diarrhoea."),
  ("Which magnesium is best to take at night?", "Any form can be taken at night. Many people choose glycinate because it is gentle on the stomach. The sleep evidence is modest."),
 ],
 "sources": [S_MG,
  ("Schuette et al. (1994), JPEN: bioavailability of magnesium diglycinate vs magnesium oxide", "https://doi.org/10.1177/0148607194018005430"),
  ("Pajuelo et al. (2024), Nutrients: magnesium absorption and side effects across sources", "https://doi.org/10.3390/nu16244367"),
  ("Schuster et al. (2025), Nature and Science of Sleep: magnesium bisglycinate in adults reporting poor sleep", "https://doi.org/10.2147/NSS.S524348")],
},
{
 "path": SCI + "when-to-take-vitamins-chart/", "crumb": "When to Take Vitamins Chart", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-12-28", "modified": "2026-12-28", "reviewed": "2026-12-28",
 "about": "Timing of vitamin and mineral supplements",
 "title": "When to Take Vitamins Chart: Morning, Night and With Food",
 "description": "A printable chart of when to take vitamins and supplements: morning or night, with or without food, what to keep apart, and how strong the evidence is.",
 "h1": "When to take vitamins: a printable timing chart",
 "blurb": "A one-page printable chart: morning or night, with or without food, what to keep apart, and whether each timing rule is proven or just habit.",
 "answer": "Take <strong>vitamins A, D, E and K and any multivitamin with a meal that has some fat</strong>. Take <strong>B12 and vitamin C at any time</strong>, usually in the morning. Keep <strong>iron away from calcium and from zinc</strong>. Take <strong>calcium in doses of 500 mg or less</strong>. <strong>Magnesium and ashwagandha</strong> suit the evening, mostly out of habit. Food and spacing matter more than the clock.",
 "facts": [("With a fatty meal", "A, D, E, K, multivitamin"), ("Any time", "B12, C, magnesium, omega-3"), ("Keep apart", "Iron and calcium"), ("Thyroid tablet", "4 hours from iron, calcium")],
 "body": '''
<style>.pbtn{font:700 16px/1 Manrope,Inter,sans-serif;background:#0B2654;color:#fff;border:0;border-radius:999px;padding:14px 22px;cursor:pointer;margin:4px 0 12px}@media print{.printme .noprint{display:none!important}header.top,footer,.join,.crumbs,.pbtn,.noprint,.byline,.answer,.facts,article>h1~*:not(.printme){display:none!important}.printme{display:block!important}h1{display:none}.printme h2{margin:0 0 8px}main,article{padding:0!important;margin:0!important;max-width:none!important}body{background:#fff}.tw{overflow:visible;margin:0}.printme table{font-size:12px;min-width:0;width:100%}.printme td,.printme th{padding:6px!important}.printme p{margin:8px 0 0}@page{size:A4;margin:12mm}}</style>
<div class="printme"><h2>Vitamin and supplement timing chart</h2>
<p class="noprint"><small>On a phone, swipe the table sideways to see every column.</small></p>
<div class="tw"><table><thead><tr><th>Supplement</th><th>Best time</th><th>Food</th><th>Keep apart from</th><th>Is the timing proven?</th></tr></thead><tbody>
<tr><td>Multivitamin</td><td>Breakfast or lunch</td><td>With a meal containing fat</td><td>A second multivitamin</td><td>Food: yes. Hour: habit</td></tr>
<tr><td>Vitamin D3 (and A, E, K)</td><td>Your most regular meal</td><td>With fat: milk, curd, eggs, nuts, ghee</td><td>Vitamin K: warfarin</td><td>Food: yes, in trials. Hour: no trial found</td></tr>
<tr><td>Vitamin B12</td><td>Morning is simplest</td><td>With or without</td><td>Nothing common</td><td>Weak: one small high-dose study on sleep</td></tr>
<tr><td>Vitamin C</td><td>Any; with iron if you take it</td><td>With or without</td><td>Nothing common</td><td>Yes: it helps absorb iron from plant foods</td></tr>
<tr><td>Iron</td><td>Same time daily, away from calcium</td><td>Food lowers stomach upset</td><td>Calcium, zinc, thyroid tablet (4 hours), levodopa</td><td>Zinc and medicines: yes. Calcium: not settled</td></tr>
<tr><td>Calcium</td><td>Split into doses of 500 mg or less</td><td>Carbonate with food; citrate either way</td><td>Iron, thyroid tablet (4 hours), some antibiotics</td><td>Yes</td></tr>
<tr><td>Zinc</td><td>Any fixed time</td><td>With food if it upsets you</td><td>Iron of 25 mg or more; some antibiotics</td><td>Spacing: yes. Hour: habit</td></tr>
<tr><td>Magnesium</td><td>Evening suits most people</td><td>With or without</td><td>Some antibiotics; osteoporosis tablets (2 hours)</td><td>Spacing: yes. Hour: habit</td></tr>
<tr><td>Omega-3 fish oil</td><td>Any meal</td><td>With food</td><td>Blood thinners: ask your doctor</td><td>Hour: habit</td></tr>
<tr><td>Ashwagandha</td><td>Evening suits most people</td><td>With food if it upsets you</td><td>Sedatives, thyroid medicine: ask your doctor</td><td>Hour: habit</td></tr>
<tr><td>Melatonin</td><td>Before bed</td><td>With or without</td><td>Other sleep products</td><td>Yes: it signals night to the body clock</td></tr>
</tbody></table></div>
<p><small>superroutine.in · General information for healthy adults, not medical advice. Follow your doctor's instructions for anything prescribed.</small></p></div>
<p class="noprint"><button type="button" class="pbtn" onclick="window.print()">Print or save the chart as PDF</button></p>
<h2>A simple daily schedule</h2>
<div class="tw"><table><thead><tr><th>When</th><th>What fits</th></tr></thead><tbody>
<tr><td>On waking</td><td>Thyroid tablet, if prescribed. Nothing with iron or calcium for 4 hours</td></tr>
<tr><td>After breakfast</td><td>Multivitamin, vitamin D3, B12, zinc</td></tr>
<tr><td>Lunch or mid-afternoon</td><td>Iron with a source of vitamin C such as lemon or amla, if a doctor advised iron</td></tr>
<tr><td>Dinner</td><td>Omega-3, calcium if you need it</td></tr>
<tr><td>Before bed</td><td>Magnesium, ashwagandha</td></tr>
</tbody></table></div>
<p>You do not need every row. Most people need one or two supplements at most, and our <a href="/science/best-daily-supplements-india/">guide to daily supplements in India</a> helps you work out which.</p>
<h2>The four rules that matter</h2>
<h3>1. Fat-soluble vitamins go with a meal</h3>
<p>In a randomised study of 50 older adults, peak vitamin D3 was 32% higher when the dose was taken with a breakfast containing fat than with a fat-free one. The same logic applies to vitamins A, E and K. More detail is in <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take vitamin D3 and B12</a>.</p>
<h3>2. Iron travels alone</h3>
<p>Iron of 25 mg or more can lower zinc absorption. Calcium may reduce iron absorption, although the NIH says this is not firmly established, so taking them at different times is a sensible precaution. The NIH also lists plant polyphenols among the things that reduce iron absorption. Tea and coffee contain them, so keep your chai away from your iron tablet.</p>
<h3>3. Split large calcium doses</h3>
<p>Calcium is absorbed best at 500 mg or less at a time. Calcium carbonate needs food; calcium citrate does not.</p>
<h3>4. Medicines come first</h3>
<ul>
<li><strong>Levothyroxine:</strong> 4 hours away from iron and calcium.</li>
<li><strong>Quinolone and tetracycline antibiotics:</strong> at least 2 hours before, or 4 to 6 hours after, zinc or magnesium.</li>
<li><strong>Alendronate and similar bone medicines:</strong> 2 hours away from magnesium.</li>
<li><strong>Warfarin:</strong> do not start vitamin K or fish oil without your doctor.</li>
</ul>
<h2>Which vitamins should you not take at night?</h2>
<p>None is proven harmful at night. High-dose B12 is the one with some reason for caution, and iron or zinc on an empty stomach at bedtime may upset you. A multivitamin with no dinner alongside it is also a poor fit, because the fat-soluble vitamins need food. For what does suit the evening, see <a href="/science/best-supplements-for-night/">the best supplements to take at night</a>.</p>
<h2>How Super Routine handles timing</h2>
<p>We built the chart into two sachets. The <a href="/day-pack/">Day Pack</a> goes after breakfast because it holds the fat-soluble vitamins and zinc. The <a href="/night-pack/">Night Pack</a> goes after dinner, with magnesium, ashwagandha and omega-3. There is no iron or calcium in either, so nothing inside competes with them. Questions are answered in the <a href="/faq/">Super Routine FAQ</a>.</p>
<p>For pairs that clash, see <a href="/science/supplements-not-to-take-together/">which vitamins should not be taken together</a>.</p>
''',
 "faq": [
  ("What is the best time of day to take vitamins?", "With breakfast or lunch for most people, because vitamins A, D, E and K need a meal with fat and a daytime meal is easy to remember. The food matters more than the hour."),
  ("Can I take all my vitamins at once?", "Often yes. Keep iron separate from calcium and zinc, split calcium into doses of 500 mg or less, and follow the spacing for thyroid tablets and antibiotics."),
  ("Should vitamins be taken before or after food?", "After food for a multivitamin and for vitamins A, D, E and K. B12 and vitamin C work with or without food. Iron causes less stomach upset with food."),
  ("Can I print this vitamin timing chart?", "Yes. Use the button under the chart to print it or save it as a PDF. You can share it with a link to this page."),
 ],
 "sources": [
  ("Dawson-Hughes et al. (2015), Journal of the Academy of Nutrition and Dietetics: dietary fat increases vitamin D3 absorption", "https://doi.org/10.1016/j.jand.2014.09.014"),
  ("Mayer et al. (1996), Neuropsychopharmacology: effects of vitamin B12 on performance and circadian rhythm", "https://doi.org/10.1016/S0893-133X(96)00055-3"),
  S_D, S_B12, S_FE,
  ("NIH Office of Dietary Supplements: Calcium fact sheet for consumers", ODS + "Calcium-Consumer/"),
  ("NIH Office of Dietary Supplements: Zinc fact sheet for consumers", ODS + "Zinc-Consumer/"),
  S_MG, S_ASH, S_MEL],
},
{
 "path": SCI + "supplement-label-calculator/", "crumb": "Supplement Label Calculator", "crumbs": SCI_CRUMB,
 "schema_type": "WebPage", "published": "2026-12-28", "modified": "2026-12-28", "reviewed": "2026-12-28",
 "about": "Supplement label calculator",
 "title": "Vitamin D IU to mcg and Elemental Magnesium Calculator",
 "description": "Free supplement label calculator: convert vitamin D IU to mcg, find elemental magnesium in glycinate or citrate, and work out omega-3 and cost per day.",
 "h1": "Supplement label calculator: vitamin D IU to mcg, elemental magnesium and cost per day",
 "blurb": "Free calculators: vitamin D IU to mcg, elemental magnesium by form, EPA + DHA strength and the real cost per day of any pack.",
 "answer": "To convert vitamin D, <strong>divide IU by 40 to get mcg</strong>: 600 IU is 15 mcg and 1,000 IU is 25 mcg. To find elemental magnesium, <strong>multiply the compound weight by the magnesium share</strong>, about 14% for glycinate: 1,000 mg of magnesium glycinate gives about 141 mg. The calculators below do both, plus omega-3 strength and cost per day.",
 "facts": [("Vitamin D", "40 IU = 1 mcg"), ("Magnesium glycinate", "About 14% magnesium"), ("Supplement limit, magnesium", "350 mg/day"), ("Vitamin D limit", "4,000 IU (100 mcg)")],
 "body": '''
<style>.calc{background:#fff;border:1px solid #c7d9ee;border-radius:16px;padding:18px;margin:14px 0 22px}.calc .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}.calc label{font-weight:600;font-size:15px;display:block}.calc input,.calc select{width:100%;box-sizing:border-box;margin-top:6px;padding:12px;font:500 16px Inter,sans-serif;border:1px solid #8aa6cc;border-radius:10px;background:#fff;color:#0B2654}.calc output{display:block;margin-top:14px;font:700 19px/1.4 Manrope,Inter,sans-serif;color:#0B2654}.calc small{display:block;margin-top:4px}</style>
<h2>Vitamin D IU to mcg calculator</h2>
<div class="calc"><div class="g"><label>IU<input id="diu" type="number" inputmode="decimal" min="0" value="600"></label><label>mcg (µg)<input id="dmcg" type="number" inputmode="decimal" min="0" value="15"></label></div><output id="dout" for="diu dmcg">600 IU = 15 mcg</output><small id="dnote">100% of the Indian adult requirement of 600 IU.</small></div>
<div class="tw"><table><thead><tr><th>Vitamin D in IU</th><th>In mcg</th></tr></thead><tbody>
<tr><td>200 IU</td><td>5 mcg</td></tr>
<tr><td>400 IU</td><td>10 mcg</td></tr>
<tr><td>600 IU</td><td>15 mcg</td></tr>
<tr><td>800 IU</td><td>20 mcg</td></tr>
<tr><td>1,000 IU</td><td>25 mcg</td></tr>
<tr><td>2,000 IU</td><td>50 mcg</td></tr>
<tr><td>4,000 IU</td><td>100 mcg</td></tr>
<tr><td>60,000 IU</td><td>1,500 mcg</td></tr>
</tbody></table></div>
<p>A 60,000 IU sachet is a weekly or monthly treatment dose used on a doctor's advice, not a daily one. See <a href="/science/vitamin-d-60000-iu-vs-daily-600-iu/">vitamin D 60,000 IU vs daily 600 IU</a>, or our guide to <a href="/ingredients/vitamin-d3-k2/">vitamin D3 with K2</a>.</p>
<h2>Elemental magnesium calculator</h2>
<div class="calc"><div class="g"><label style="grid-column:1/-1">Form<select id="mform"><option value="0.6030">Magnesium oxide</option><option value="0.1616">Magnesium citrate</option><option value="0.1554">Magnesium malate</option><option value="0.1410" selected>Magnesium glycinate (bisglycinate)</option><option value="0.0892">Magnesium taurate</option><option value="0.0825">Magnesium L-threonate</option></select></label><label>Compound per serving (mg)<input id="mmg" type="number" inputmode="decimal" min="0" value="1000"></label></div><output id="mout" for="mform mmg">About 141 mg of elemental magnesium</output><small id="mnote"></small></div>
<div class="tw"><table><thead><tr><th>Form (pure compound)</th><th>Magnesium share</th><th>In 1,000 mg</th><th>Needed for 300 mg elemental</th></tr></thead><tbody>
<tr><td>Magnesium oxide</td><td>60.3%</td><td>603 mg</td><td>500 mg</td></tr>
<tr><td>Magnesium citrate</td><td>16.2%</td><td>162 mg</td><td>1,860 mg</td></tr>
<tr><td>Magnesium malate</td><td>15.5%</td><td>155 mg</td><td>1,930 mg</td></tr>
<tr><td>Magnesium glycinate (bisglycinate)</td><td>14.1%</td><td>141 mg</td><td>2,130 mg</td></tr>
<tr><td>Magnesium taurate</td><td>8.9%</td><td>89 mg</td><td>3,360 mg</td></tr>
<tr><td>Magnesium L-threonate</td><td>8.3%</td><td>83 mg</td><td>3,640 mg</td></tr>
</tbody></table></div>
<p>These shares are calculated from the chemical formula of the pure, dry compound. Real ingredients contain water, and some products are buffered with oxide, so the "elemental magnesium" line on the pack always wins. If a label claims much more than this table allows, ask the brand how. Background: <a href="/science/elemental-magnesium-explained/">elemental magnesium explained</a>.</p>
<h2>Omega-3 strength calculator</h2>
<div class="calc"><div class="g"><label>Fish oil per serving (mg)<input id="ofo" type="number" inputmode="decimal" min="1" value="1000"></label><label>EPA (mg)<input id="oepa" type="number" inputmode="decimal" min="0" value="180"></label><label>DHA (mg)<input id="odha" type="number" inputmode="decimal" min="0" value="120"></label></div><output id="oout" for="ofo oepa odha">300 mg EPA + DHA (30% of the oil)</output><small>EPA + DHA is the number to compare, not "1000 mg fish oil".</small></div>
<p>What the forms mean: <a href="/ingredients/omega-3-rtg/">rTG fish oil, EPA, DHA and dose</a>.</p>
<h2>Cost per day calculator</h2>
<div class="calc"><div class="g"><label>Pack price (₹)<input id="cp" type="number" inputmode="decimal" min="0" value="600"></label><label>Tablets in pack<input id="cn" type="number" inputmode="numeric" min="1" value="60"></label><label>Tablets per day<input id="cd" type="number" inputmode="decimal" min="0.5" step="0.5" value="2"></label></div><output id="cout" for="cp cn cd">₹20.00 a day, lasts 30 days</output><small>A "60 tablet" pack at two a day is a one-month pack.</small></div>
<script>(function(){var $=function(i){return document.getElementById(i)},n=function(i){var v=parseFloat($(i).value);return isFinite(v)&&v>=0?v:0},f=function(x,d){return x.toLocaleString("en-IN",{maximumFractionDigits:d})};
function dn(iu){$("dout").textContent=f(iu,1)+" IU = "+f(iu/40,3)+" mcg";$("dnote").textContent=iu>4000?"Above the 4,000 IU adult daily upper limit. Only take this on a doctor's advice.":f(iu/6,0)+"% of the Indian adult requirement of 600 IU."}
$("diu").oninput=function(){var v=n("diu");$("dmcg").value=+(v/40).toFixed(4);dn(v)};$("dmcg").oninput=function(){var v=n("dmcg")*40;$("diu").value=+v.toFixed(2);dn(v)};
function m(){var e=n("mmg")*parseFloat($("mform").value);$("mout").textContent="About "+f(e,0)+" mg of elemental magnesium";$("mnote").textContent=e>350?"Above the 350 mg adult daily limit for magnesium from supplements. Ask your doctor first.":"Within the 350 mg adult daily limit for magnesium from supplements."}
$("mform").onchange=m;$("mmg").oninput=m;m();
function o(){var t=n("oepa")+n("odha"),b=n("ofo");$("oout").textContent=f(t,0)+" mg EPA + DHA"+(b>0?" ("+f(100*t/b,0)+"% of the oil)":"")}["ofo","oepa","odha"].forEach(function(i){$(i).oninput=o});
function c(){var d=n("cd"),k=n("cn");$("cout").textContent=d>0&&k>0?"₹"+(n("cp")*d/k).toLocaleString("en-IN",{minimumFractionDigits:2,maximumFractionDigits:2})+" a day, lasts "+f(Math.floor(k/d),0)+" days":"Enter the pack size and daily amount"}["cp","cn","cd"].forEach(function(i){$(i).oninput=c})})();</script>
<h2>How to use these numbers</h2>
<ul>
<li>Compare <strong>elemental minerals and EPA + DHA</strong> between products, never compound weight or total oil.</li>
<li>Compare <strong>cost per day at the dose you would actually take</strong>, not price per pack.</li>
<li>Add up <strong>every product you use</strong> before checking a limit. A multivitamin already contains vitamin D and often some magnesium.</li>
</ul>
<p>The calculators run in your browser. What you type is not sent to us or stored.</p>
<h2>Super Routine in these units</h2>
<p>The <a href="/day-pack/">Day Pack</a> has 600 IU (15 mcg) of vitamin D3. The <a href="/night-pack/">Night Pack</a> has about 2.1 g of magnesium glycinate, giving 300 mg elemental, and 580 mg of EPA + DHA. At ₹1,489 for 30 days that is about ₹50 a day.</p>
''',
 "faq": [
  ("How do I convert vitamin D IU to mcg?", "Divide the IU by 40. So 400 IU is 10 mcg, 600 IU is 15 mcg, 1,000 IU is 25 mcg and 2,000 IU is 50 mcg. To go from mcg to IU, multiply by 40."),
  ("How much elemental magnesium is in 1000 mg of magnesium glycinate?", "About 141 mg if it is pure magnesium bisglycinate, which is about 14.1% magnesium by weight. Buffered products can show more because they contain magnesium oxide."),
  ("How much elemental magnesium is in magnesium citrate?", "About 16% of the weight of pure, dry trimagnesium citrate, so 1,000 mg gives about 162 mg. Hydrated forms give less."),
  ("Is 60,000 IU of vitamin D the same as 1,500 mcg?", "Yes. 60,000 divided by 40 is 1,500 mcg. It is a treatment dose taken weekly or monthly on a doctor's advice, not a daily dose."),
 ],
 "sources": [S_D, S_MG, S_OM, S_NIN],
},
{
 "path": SCI + "is-it-safe-to-take-supplements-every-day/", "crumb": "Is It Safe to Take Supplements Every Day?", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-29", "about": "Safety of taking dietary supplements every day",
 "blurb": "When daily supplements are safe, the upper limits that matter, how doubling up goes wrong, herbs with limited long-term data, and who should ask a doctor first.",
 "title": "Is It Safe to Take Supplements Every Day? Limits and Risks",
 "description": "Is it safe to take supplements every day? Daily doses near the RDA are safe for most adults. See upper limits, doubling-up risks, herbs and interactions.",
 "h1": "Is it safe to take supplements every day?",
 "answer": "<strong>For most healthy adults, yes, if the doses stay near the daily requirement.</strong> The NIH says basic multivitamins with nutrients at roughly recommended amounts should be safe for healthy people. The risks come from megadoses, stacking several products until you pass an upper limit, herbs with limited long-term data, and interactions with medicines.",
 "facts": [("Vitamin D upper limit", "4,000 IU/day"), ("Zinc upper limit", "40 mg/day"), ("Supplemental magnesium limit", "350 mg/day"), ("Vitamin A (retinol) limit", "3,000 mcg RAE/day")],
 "body": f'''
<p>Taking a supplement every day is normal: the NIH Office of Dietary Supplements (ODS) estimates that about one-third of US adults take a multivitamin. The real question is not "daily or not", but <strong>how much, of what, and alongside which medicines</strong>. This guide uses NIH and NCCIH safety data to show where the line sits.</p>
<h2>Why daily doses near the RDA are safe for most people</h2>
<p>The ODS multivitamin fact sheet says basic multivitamins, with nutrients at about the recommended intakes, should be safe for healthy people, and that studies of users show no adverse effects beyond minor stomach upset seen in placebo groups as well. Daily intake is how nutrients are meant to be taken: the recommended amounts (RDA in the US, set for India by ICMR-NIN) are daily figures.</p>
<p>Being safe is not the same as being needed. The US Preventive Services Task Force found little or no benefit of vitamin and mineral supplements for preventing cancer, heart disease or death in the general population. Supplements fill gaps; they do not replace food or treat disease.</p>
<h2>Upper limits: the numbers that matter</h2>
<p>Each nutrient with known risks has a Tolerable Upper Intake Level (UL), the most you can take every day without likely harm. These are the adult ULs from the NIH fact sheets:</p>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>Adult UL per day</th><th>What happens above it</th></tr></thead><tbody>
<tr><td>Vitamin D</td><td>4,000 IU (100 mcg)</td><td>Toxicity, almost always from supplements, raises blood calcium</td></tr>
<tr><td>Vitamin A (preformed: retinol, retinyl esters)</td><td>3,000 mcg RAE (10,000 IU)</td><td>Liver problems, joint pain; birth defects in pregnancy. Beta-carotene has no UL</td></tr>
<tr><td>Zinc</td><td>40 mg</td><td>50 mg or more for weeks can cause low copper</td></tr>
<tr><td>Magnesium (from supplements only)</td><td>350 mg</td><td>Diarrhoea; higher risk with kidney disease</td></tr>
<tr><td>Iron</td><td>45 mg</td><td>Accidental overdose is a leading cause of fatal poisoning in children under 6</td></tr>
<tr><td>Vitamin B12</td><td>No UL set</td><td>Low potential for toxicity</td></tr>
<tr><td>Omega-3 (EPA + DHA)</td><td>No UL; up to about 5 g/day considered safe (EFSA, FDA)</td><td>Possible bleeding effects at high doses; 4 g/day for years slightly raised atrial fibrillation risk in heart patients</td></tr>
</tbody></table></div>
<h2>How daily supplement use actually goes wrong</h2>
<p><strong>1. Doubling up.</strong> The ODS warns that people who combine a multivitamin, single-nutrient products and fortified foods can exceed the UL. A typical Indian example is a weekly vitamin D 60,000 IU sachet on top of a multivitamin; that averages about 8,570 IU a day before the multivitamin is added (see <a href="/science/vitamin-d-60000-iu-vs-daily-600-iu/">vitamin D 60,000 IU vs daily 600 IU</a>).</p>
<p><strong>2. Megadoses marketed as "extra strength".</strong> A 50 mg zinc tablet is already above the 40 mg adult UL. Supplements dosed many times above the RDA are a different product from a daily maintenance supplement.</p>
<p><strong>3. Herbs taken for longer than they were studied.</strong> The ODS says ashwagandha appears well tolerated for up to about 3 months, but its long-term safety is not known, and a few cases of liver injury have been reported. NCCIH says Asian (Panax) ginseng appears safe for most people for up to 6 months, while its long-term safety has been questioned; insomnia is its most common side effect.</p>
<p><strong>4. Interactions with medicines.</strong> NCCIH notes that some supplements make medicines less effective or raise bleeding risk before surgery. Common ones:</p>
<ul>
<li><strong>Warfarin:</strong> vitamin K changes its effect; fish oil may raise INR; ginseng may interfere with clotting.</li>
<li><strong>Antibiotics (tetracyclines, quinolones such as ciprofloxacin):</strong> take them at least 2 hours before or 4–6 hours after zinc or magnesium.</li>
<li><strong>Thyroid medicine:</strong> ashwagandha may affect thyroid hormones.</li>
<li><strong>Diabetes, blood pressure, sedative and immunosuppressant medicines:</strong> ashwagandha may interact; ginseng may lower blood sugar.</li>
</ul>
<p><strong>5. Quality.</strong> NCCIH warns that what is on a label may not be what is in the product, and that "natural" does not always mean safe. Buy from brands that publish full doses and test results. For a worked example of reading a lab report, see <a href="/science/shilajit-lab-report-heavy-metals/">how to read a shilajit lab report</a>.</p>
<h2>Who should check with a doctor before daily supplements</h2>
<ul>
<li>Anyone pregnant, trying to conceive or breastfeeding (many supplements have not been tested in pregnancy, and preformed vitamin A above the UL can cause birth defects).</li>
<li>Children and teenagers under 18.</li>
<li>People with kidney or liver disease.</li>
<li>Anyone taking regular medicines, especially those listed above.</li>
<li>Anyone with a planned surgery: tell your surgeon about every supplement, well in advance.</li>
<li>Smokers and former smokers: avoid products with large amounts of beta-carotene or vitamin A.</li>
</ul>
<h2>A simple checklist for safe daily use</h2>
<ol>
<li>Add up each nutrient across every product and fortified food you take; stay under the UL.</li>
<li>Prefer doses near 100% of the daily requirement over megadoses, unless a doctor has prescribed a treatment dose.</li>
<li>Take one multivitamin, not two.</li>
<li>Keep minerals that compete apart, and space them from antibiotics (see <a href="/science/supplements-not-to-take-together/">supplements not to take together</a>).</li>
<li>Tell your doctor or pharmacist everything you take.</li>
</ol>
<h2>How the Super Routine Day and Night Packs fit</h2>
<p>Super Routine daily supplements are designed for everyday use at maintenance doses. The <a href="/day-pack/">Day Pack</a> gives <a href="/ingredients/multivitamins/">13 vitamins</a> and <a href="/ingredients/trace-minerals/">7 trace minerals</a> at about 100% of the daily requirement (vitamin D3 600 IU, zinc 17 mg, vitamin A 900 mcg RAE), all below the adult ULs above, plus <a href="/ingredients/l-theanine-panax-ginseng/">L-theanine and Panax ginseng</a> 200 mg each. The <a href="/night-pack/">Night Pack</a> gives magnesium glycinate with 280 mg elemental magnesium (under the 350 mg supplemental limit), ashwagandha KSM-66 600 mg and 1,000 mg of omega-3 EPA + DHA.</p>
<p>Because it is a complete daily multivitamin, do not take it with another multivitamin or a separate vitamin D, zinc or magnesium product without asking your doctor. Ashwagandha and ginseng have been studied for months rather than years, so if you plan to take them long term, review that with your doctor. Do not use Super Routine if you are pregnant, breastfeeding or under 18. The full list of who should avoid it is in the <a href="/faq/">Super Routine FAQ</a>.</p>
''',
 "faq": [
  ("Is it OK to take a multivitamin every day?", "For most healthy adults, yes. The NIH says basic multivitamins with nutrients at about the recommended amounts should be safe. Avoid taking two multivitamins, or adding single nutrients that push you above the upper limits."),
  ("Which vitamins are dangerous in high doses?", "Fat-soluble vitamins A and D build up in the body. Preformed vitamin A above 3,000 mcg RAE a day and vitamin D above 4,000 IU a day can cause harm. Minerals such as zinc (40 mg), iron (45 mg) and supplemental magnesium (350 mg) also have adult upper limits."),
  ("Should I take a break from supplements?", "Vitamins and minerals at daily-requirement doses do not need breaks. Some herbs, such as ashwagandha (studied for up to about 3 months) and ginseng (up to 6 months), have limited long-term data, so discuss long-term use with your doctor."),
  ("Can supplements interact with my medicines?", "Yes. Vitamin K affects warfarin, zinc and magnesium bind some antibiotics, and ashwagandha may affect thyroid, diabetes and blood pressure medicines. Tell your doctor or pharmacist about everything you take."),
 ],
 "sources": [S_MVMS, S_D, S_A, S_ZN, S_MG, S_FE, S_OM, S_ASH, S_GINSENG, S_NCCIH_WISE],
},
# ---------------------------------------------------------------- SIGNS OF LOW B12 IN VEGETARIANS
{
 "path": SCI + "low-b12-signs-in-vegetarians/", "crumb": "Signs of Low B12 in Vegetarians", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-29", "about": "Vitamin B12 deficiency in vegetarians",
 "blurb": "The early and late signs of low vitamin B12, why vegetarians in India are at higher risk, which blood tests to ask for, and how much B12 you need.",
 "title": "Signs of Low B12 in Vegetarians: Symptoms, Tests, Sources",
 "description": "Vitamin B12 deficiency symptoms in vegetarians: tiredness, tingling, sore tongue, pale skin. Why Indian vegetarians are at risk, which tests to ask for.",
 "h1": "Signs of low vitamin B12 in vegetarians",
 "answer": "<strong>Common signs of low B12 are tiredness, pale skin, a sore or swollen tongue, palpitations, and numbness or tingling in the hands and feet.</strong> Nerve symptoms can appear before anaemia does. Vegetarians are at higher risk because B12 occurs naturally only in animal foods, so milk, curd, paneer, eggs, fortified foods or a supplement matter.",
 "facts": [("Adult need (ICMR-NIN)", "2.2 mcg/day"), ("Adult RDA (NIH)", "2.4 mcg/day"), ("Upper limit", "None set"), ("Key tests", "B12, MMA, homocysteine")],
 "body": f'''
<p>Vitamin B12 helps make red blood cells, DNA and the myelin that protects nerves. Your body cannot make it, and in nature it comes only from animal foods. That is why low B12 is especially common among vegetarians in India. This guide covers the signs, the tests and the realistic sources, using the NIH Office of Dietary Supplements (ODS), ICMR-NIN and Indian studies.</p>
<h2>Signs and symptoms of low B12</h2>
<div class="tw"><table><thead><tr><th>Type</th><th>Signs listed by the NIH</th></tr></thead><tbody>
<tr><td>Blood</td><td>Megaloblastic anaemia (large, abnormal red blood cells), low red or white cells or platelets, pale skin, palpitations</td></tr>
<tr><td>General</td><td>Fatigue, weight loss</td></tr>
<tr><td>Mouth</td><td>Glossitis: a sore, smooth or swollen tongue</td></tr>
<tr><td>Nerves</td><td>Numbness and tingling in the hands and feet</td></tr>
<tr><td>Brain</td><td>Memory problems and, in severe or long-standing cases, dementia</td></tr>
</tbody></table></div>
<p>Two points matter for vegetarians. First, the NIH notes that <strong>nerve symptoms can occur without anaemia</strong>, so a normal haemoglobin does not rule out low B12. Second, early deficiency is often silent. In a Pune study of 119 young, healthy vegetarian graduates, about half met the definition of B12 deficiency, yet none had clinical signs.</p>
<h2>What it looks like in Indian patients</h2>
<p>A study of 220 patients with B12 deficiency at hospitals in Varanasi and Lucknow (2015–2020) gives a clear picture:</p>
<ul>
<li>86% were strict vegetarians.</li>
<li>Tingling or pins and needles (paraesthesia) was reported by 98%.</li>
<li>Head heaviness or headache affected 95%.</li>
<li>88% had anaemia, and 38% had skin changes.</li>
</ul>
<p>The authors urge doctors to think of B12 when symptoms are vague, especially in pure vegetarians, because most of the damage is reversible if treated early. Older adults are another risk group: at AIIMS Raebareli, 17% of older patients tested had B12 below 200 pg/mL and another 17% were borderline.</p>
<h2>Who is most at risk</h2>
<ul>
<li><strong>Lifelong or strict vegetarians and vegans</strong>, especially with low milk intake.</li>
<li><strong>Pregnant and breastfeeding women.</strong> In rural Vellore, 55% of pregnant women had B12 below 200 pg/mL. The NIH notes that exclusively breastfed babies of vegan mothers can also become deficient.</li>
<li><strong>Older adults</strong>, as the AIIMS Raebareli figures above show.</li>
<li><strong>People taking metformin</strong>, or acid-reducing medicines (proton pump inhibitors such as omeprazole, and H2 blockers), which can reduce absorption.</li>
</ul>
<h2>Which tests to ask for</h2>
<p>A serum B12 test is the usual start, but it is not perfect. The NIH gives these markers:</p>
<div class="tw"><table><thead><tr><th>Test</th><th>Suggests deficiency</th></tr></thead><tbody>
<tr><td>Serum vitamin B12</td><td>Below 200–250 pg/mL (148–185 pmol/L) in most labs</td></tr>
<tr><td>Methylmalonic acid (MMA)</td><td>Above 0.271 micromol/L; the most sensitive marker</td></tr>
<tr><td>Homocysteine</td><td>Above 15 micromol/L, though other causes exist</td></tr>
</tbody></table></div>
<p>If your B12 is in the grey zone (about 150–399 pg/mL), experts suggest checking MMA. The Pune study found that combining B12, holotranscobalamin and homocysteine identified deficiency in Indian vegetarians more accurately than B12 alone.</p>
<h2>How much B12 do you need, and from where?</h2>
<p>ICMR-NIN sets the adult requirement at 2.2 mcg a day; the NIH RDA is 2.4 mcg (2.6 mcg in pregnancy, 2.8 mcg when breastfeeding). Vegetarian food sources from the NIH table:</p>
<div class="tw"><table><thead><tr><th>Food</th><th>B12 per serving</th></tr></thead><tbody>
<tr><td>Milk, 1 cup</td><td>1.3 mcg</td></tr>
<tr><td>Plain yoghurt, 6 oz (about 170 g)</td><td>1.0 mcg</td></tr>
<tr><td>Fortified breakfast cereal, 1 serving</td><td>0.6 mcg (varies by brand)</td></tr>
<tr><td>Cheddar cheese, 1.5 oz (about 42 g)</td><td>0.5 mcg</td></tr>
<tr><td>Egg, 1 large</td><td>0.5 mcg</td></tr>
</tbody></table></div>
<p>Two cups of milk a day get close to the requirement, but many people drink less. Plant foods are not reliable sources. The NIH says fortified foods and supplements substantially reduce the risk for vegetarians. B12 has no upper limit because of its low toxicity. Absorption is efficient at small doses (about 50% at 1–2 mcg) and falls at high doses (about 1.3% at 1,000 mcg), which is why treatment doses are much larger than daily maintenance doses.</p>
<p>If a test shows deficiency, your doctor may prescribe high-dose tablets or injections; follow that plan. A daily supplement is for maintenance, not for correcting a deficiency.</p>
<h2>How the Super Routine Day Pack fits</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> contains <a href="/ingredients/vitamin-b12-methylcobalamin/">vitamin B12 as methylcobalamin</a>, 2.5 mcg, about 100% of the daily requirement, with folate as L-methylfolate and the other B vitamins in its <a href="/ingredients/multivitamins/">13 multivitamins</a>. It is taken after breakfast. That suits vegetarians who want steady daily cover alongside milk and curd. It is not a treatment for diagnosed deficiency. For timing, read <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take vitamin D3 and B12</a>, and for the wider picture, our <a href="/science/daily-vitamins-for-women-india/">guide to daily vitamins for women in India</a>. If you take metformin or acid-reducing medicines, mention B12 to your doctor. See the <a href="/faq/">Super Routine FAQ</a> for who should avoid the packs.</p>
''',
 "faq": [
  ("What are the first signs of low B12?", "Tiredness, pale skin, a sore tongue and tingling in the hands or feet are common early signs. Many people, especially young vegetarians, have low B12 on a blood test with no symptoms at all."),
  ("Can vegetarians get enough B12 without supplements?", "It is possible with enough milk, curd, cheese or eggs, or with fortified foods: a cup of milk gives about 1.3 mcg of the 2.2–2.4 mcg daily need. Many vegetarians fall short, which is why the NIH says fortified foods and supplements reduce risk."),
  ("Which test is best for B12 deficiency?", "Serum B12 is the usual first test. If it is borderline, methylmalonic acid (MMA) is the most sensitive marker, and homocysteine can help."),
  ("Does metformin cause low B12?", "The NIH says metformin might reduce vitamin B12 absorption, as can acid-reducing medicines such as proton pump inhibitors and H2 blockers. If you take them long term, ask your doctor whether to check your B12."),
 ],
 "sources": [S_B12, S_NIN, S_SINGH_B12, S_NAIK, S_BARNEY, S_BISWAS, S_RIZZO],
},
# ---------------------------------------------------------------- OMEGA-3 FOR VEGETARIANS IN INDIA
{
 "path": SCI + "omega-3-for-vegetarians-india/", "crumb": "Omega-3 for Vegetarians", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-29", "about": "Omega-3 fatty acids for vegetarians",
 "blurb": "ALA from flaxseed, chia and walnuts vs EPA and DHA, why conversion is low, what studies show for algal oil, and how vegetarians in India can cover omega-3.",
 "title": "Omega-3 for Vegetarians in India: Flaxseed, Chia or Algal Oil?",
 "description": "Omega-3 for vegetarians: why flaxseed, chia and walnuts give ALA but little EPA and DHA, how algal oil compares with fish oil, doses and who should avoid.",
 "h1": "Omega-3 for vegetarians in India: flaxseed, chia or algal oil?",
 "answer": "<strong>Vegetarians get omega-3 as ALA from flaxseed, chia seeds, walnuts and soybean or canola oil, but the body converts less than 15% of ALA into EPA and DHA.</strong> Studies show vegetarians have low EPA and DHA levels, and that algal (microalgae) oil, a vegetarian source of DHA, raises them. Fish oil is the other option for those who eat it.",
 "facts": [("ALA need (NIH AI)", "1.6 g men · 1.1 g women"), ("ALA → EPA/DHA", "Under 15%"), ("Algal oil", "≈100–300 mg DHA/serving"), ("Safe EPA + DHA", "Up to about 5 g/day")],
 "body": f'''
<p>Omega-3 is one of the nutrients vegetarians in India most often ask about, because the best-known source, fish, is off the menu. The answer depends on which omega-3 you mean. This guide explains the three types and what the research shows, using the NIH Office of Dietary Supplements (ODS), ICMR-NIN and peer-reviewed studies.</p>
<h2>ALA, EPA and DHA: three different omega-3s</h2>
<div class="tw"><table><thead><tr><th>Omega-3</th><th>Main sources</th><th>Vegetarian?</th></tr></thead><tbody>
<tr><td>ALA (alpha-linolenic acid)</td><td>Flaxseed (alsi), chia, walnuts, soybean and canola oils</td><td>Yes</td></tr>
<tr><td>EPA (eicosapentaenoic acid)</td><td>Fish, fish oil; some algal oils</td><td>Only from algae</td></tr>
<tr><td>DHA (docosahexaenoic acid)</td><td>Fish, fish oil, algal oil</td><td>Only from algae</td></tr>
</tbody></table></div>
<p>ALA is an essential fat: you must eat it. EPA and DHA are the long-chain forms found mainly in fish and algae. The body can make EPA and DHA from ALA, but the NIH says this conversion is very limited, at less than 15%, so eating EPA and DHA directly is the only practical way to raise their levels.</p>
<h2>Vegetarian ALA sources and how much you need</h2>
<p>The NIH Adequate Intake for ALA is 1.6 g a day for men and 1.1 g for women. ICMR-NIN gives a combined target of about 2.2 g of omega-3 fats a day for Indian adults. ALA is easy to get from food:</p>
<div class="tw"><table><thead><tr><th>Food (NIH data)</th><th>ALA per serving</th></tr></thead><tbody>
<tr><td>Flaxseed oil, 1 tablespoon</td><td>7.26 g</td></tr>
<tr><td>Chia seeds, 1 ounce (28 g)</td><td>5.06 g</td></tr>
<tr><td>Walnuts, 1 ounce (28 g)</td><td>2.57 g</td></tr>
<tr><td>Whole flaxseed, 1 tablespoon</td><td>2.35 g</td></tr>
<tr><td>Canola oil, 1 tablespoon</td><td>1.28 g</td></tr>
<tr><td>Soybean oil, 1 tablespoon</td><td>0.92 g</td></tr>
</tbody></table></div>
<p>A tablespoon of ground flaxseed in curd or a roti dough covers the ALA requirement. ICMR-NIN also advises limiting visible fat, for example to about 27 g of cooking oil a day on a 2,000 kcal diet, so add seeds rather than extra oil.</p>
<h2>Do vegetarians have low EPA and DHA?</h2>
<p>Yes, according to the studies we found. The omega-3 index measures EPA + DHA in red blood cells; around 8% is often described as desirable. In the Adventist Health Study-2, people who did not take fish oil had these average levels:</p>
<div class="tw"><table><thead><tr><th>Diet</th><th>Omega-3 index</th><th>EPA + DHA intake</th></tr></thead><tbody>
<tr><td>Vegan</td><td>3.7%</td><td>10 mg/day</td></tr>
<tr><td>Lacto-ovo vegetarian</td><td>3.9%</td><td>18 mg/day</td></tr>
<tr><td>Pesco-vegetarian (eats fish)</td><td>5.7%</td><td>158 mg/day</td></tr>
<tr><td>Non-vegetarian</td><td>5.0%</td><td>117 mg/day</td></tr>
</tbody></table></div>
<p>The authors concluded that vegans and vegetarians were well below recommended targets, and that the most reasonable way to raise levels is an algae-derived EPA and DHA supplement. More ALA did not seem to fix this: a 2021 review of 13 randomised trials found that high-dose flaxseed or echium oil did not raise the omega-3 index, while microalgal oil raised it in every study.</p>
<h2>Algal oil: the vegetarian source of DHA</h2>
<p>Algal oil comes from microalgae, the organisms that make the DHA fish later accumulate. The NIH says algal oil supplements usually provide about 100–300 mg of DHA per serving, some with EPA, and a small study found its DHA as bioavailable as DHA from cooked salmon. In a randomised trial in 104 healthy vegetarians, 0.94 g of DHA a day from microalgae oil for 8 weeks raised the omega-3 index from 4.8% to 8.4%, and 69% reached 8% or more; nobody on placebo did.</p>
<p>When choosing one, check the label for the actual milligrams of DHA and EPA per capsule, not just "1000 mg algal oil", and whether the capsule shell is vegetarian.</p>
<h2>Safety, side effects and who should be careful</h2>
<ul>
<li><strong>Dose:</strong> no upper limit has been set; EFSA and the US FDA consider up to about 5 g a day of EPA + DHA from supplements safe.</li>
<li><strong>Side effects</strong> are usually mild: an unpleasant taste, bad breath, heartburn, nausea, stomach upset, diarrhoea or headache.</li>
<li><strong>Blood thinners:</strong> fish oil may prolong clotting time in people taking warfarin, although 3–6 g a day did not significantly change it in studies. Ask your doctor if you take an anticoagulant.</li>
<li><strong>Heart rhythm:</strong> 4 g a day for several years slightly increased atrial fibrillation risk in people with or at high risk of heart disease.</li>
<li><strong>Pregnancy:</strong> pregnant vegetarians should ask their doctor whether they need EPA or DHA.</li>
</ul>
<h2>How Super Routine fits (and an honest note for vegetarians)</h2>
<p>The <a href="/night-pack/">Super Routine Night Pack</a> provides 1,000 mg of EPA + DHA from <a href="/ingredients/omega-3-rtg/">deep sea fish oil in rTG form</a>, with magnesium glycinate and ashwagandha KSM-66, taken after dinner. <strong>Because the omega-3 comes from fish, the Night Pack is not vegetarian.</strong> If you are vegetarian, use the food table above for ALA and consider an algal oil supplement for DHA and EPA. The <a href="/day-pack/">Day Pack</a> (13 vitamins, 7 trace minerals, L-theanine and ginseng) contains no fish oil.</p>
<p>For more on choosing supplements as a vegetarian, see <a href="/science/low-b12-signs-in-vegetarians/">signs of low B12 in vegetarians</a> and our <a href="/science/best-daily-supplements-india/">honest guide to the best daily supplements in India</a>. Questions about the packs are answered in the <a href="/faq/">Super Routine FAQ</a>.</p>
''',
 "faq": [
  ("Is flaxseed enough omega-3 for vegetarians?", "Flaxseed easily covers ALA, the plant omega-3. But the body converts less than 15% of ALA into EPA and DHA, and trials of high-dose flaxseed oil did not raise the omega-3 index. Algal oil is the vegetarian way to get DHA directly."),
  ("Which omega-3 is best for vegetarians?", "Algal (microalgae) oil, because it provides DHA, and sometimes EPA, directly. In a trial in vegetarians, 0.94 g of algal DHA a day for 8 weeks raised the omega-3 index from 4.8% to 8.4%."),
  ("How much omega-3 should a vegetarian take daily?", "The NIH Adequate Intake for ALA is 1.6 g a day for men and 1.1 g for women. No official EPA + DHA target is set for vegetarians; algal oil supplements usually give 100–300 mg of DHA per serving."),
  ("Is Super Routine's Night Pack vegetarian?", "No. Its omega-3 is deep sea fish oil. The Day Pack contains no fish oil."),
 ],
 "sources": [S_OM, S_NIN, S_HARRIS_O3, S_LANE_O3, S_GEPPERT],
},
# ---------------------------------------------------------------- VITAMIN D 60,000 IU VS 600 IU
{
 "path": SCI + "vitamin-d-60000-iu-vs-daily-600-iu/", "crumb": "Vitamin D 60,000 IU vs 600 IU", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-27", "about": "Vitamin D3 60,000 IU weekly and 600 IU daily doses",
 "blurb": "What a 60,000 IU vitamin D sachet is for, how it compares with a daily 600 IU dose, the maths behind weekly dosing, blood levels and safety.",
 "title": "Vitamin D 60,000 IU Weekly vs Daily 600 IU: Which Is Right?",
 "description": "Vitamin D3 60,000 IU sachets vs a daily 600 IU dose: what each is for, why 60K weekly averages 8,571 IU a day, blood levels, safety and when to test.",
 "h1": "Vitamin D 60,000 IU weekly vs daily 600 IU: which is right for you?",
 "answer": "<strong>60,000 IU is a treatment dose</strong>, usually taken once a week for 6–12 weeks to correct a measured deficiency. <strong>600 IU a day is the adult maintenance requirement</strong> (ICMR-NIN and NIH). A weekly 60,000 IU sachet averages about 8,570 IU a day, over twice the 4,000 IU upper limit, so it is not a long-term dose.",
 "facts": [("Adult requirement", "600 IU/day"), ("Adult upper limit", "4,000 IU/day"), ("60,000 IU weekly", "≈ 8,571 IU/day"), ("Adequate blood level", "20 ng/mL or more")],
 "body": f'''
<p>Vitamin D3 60,000 IU sachets and capsules are among the most searched supplements in India, and many people take them without a test, often for months. This guide explains what the two doses are for, using the NIH Office of Dietary Supplements (ODS), the ICMR-National Institute of Nutrition (ICMR-NIN) and Indian clinical studies that used the 60,000 IU regimen.</p>
<h2>The numbers side by side</h2>
<div class="tw"><table><thead><tr><th>Dose</th><th>What it is</th><th>Average per day</th></tr></thead><tbody>
<tr><td>600 IU daily (15 mcg)</td><td>Adult requirement (ICMR-NIN 2020; NIH RDA for ages 19–70)</td><td>600 IU</td></tr>
<tr><td>800 IU daily (20 mcg)</td><td>NIH RDA for adults over 70</td><td>800 IU</td></tr>
<tr><td>4,000 IU daily (100 mcg)</td><td>NIH Tolerable Upper Intake Level for adults</td><td>4,000 IU</td></tr>
<tr><td>60,000 IU once a month</td><td>Sometimes used as maintenance after a course, on a doctor's advice</td><td>≈ 2,000 IU</td></tr>
<tr><td>60,000 IU once a week</td><td>Short treatment course for a measured deficiency</td><td>≈ 8,571 IU</td></tr>
</tbody></table></div>
<p>The daily averages are simple arithmetic (60,000 ÷ 7 and 60,000 ÷ 30). 1 mcg of vitamin D equals 40 IU.</p>
<h2>What 60,000 IU weekly is used for in India</h2>
<p>In Indian clinical studies, 60,000 IU appears as a short course for people whose blood test shows low vitamin D, not as an everyday supplement. Examples:</p>
<ul>
<li>Women with vitamin D below 20 ng/mL received 60,000 IU weekly for 8 weeks in a Jabalpur study.</li>
<li>Patients at Tata Memorial Centre with levels of 20 ng/mL or less received 60,000 IU weekly for 8 weeks, <strong>followed by 800 IU a day</strong> as maintenance.</li>
<li>Children with deficiency received 60,000 IU weekly for 6 weeks at BHU Varanasi. Most reached sufficiency, but only 23% of those who did were still sufficient 3 months after stopping. The authors stress the need for regular monitoring and maintenance.</li>
</ul>
<p>The pattern is consistent: a correction course, a re-test, then a lower maintenance dose. A 60,000 IU sachet every week with no end date is not part of that pattern.</p>
<h2>Weekly or daily: does it matter?</h2>
<p>Both can raise blood levels. In a 2026 randomised study of 50 vitamin D-deficient adults with long-bone fractures, 60,000 IU weekly for 12 weeks raised blood levels more than 1,000 IU daily (32.8 vs 27.3 ng/mL at 12 weeks), and both were well tolerated. That was a supervised treatment setting with baseline levels below 30 ng/mL.</p>
<p>For healthy people, regular modest doses look sensible. A 2021 meta-analysis of 43 trials found a small overall reduction in acute respiratory infections with vitamin D; the protective effect was seen with daily doses of 400–1,000 IU, although the formal test for a difference between daily and less frequent dosing was not significant. Very large, infrequent doses can backfire: in a trial of 2,256 women aged 70 or older, a single 500,000 IU dose each year <strong>increased</strong> falls by 15% and fractures by 26% compared with placebo.</p>
<h2>How much is too much?</h2>
<p>The NIH uses blood 25-hydroxyvitamin D (25(OH)D) levels to judge status:</p>
<div class="tw"><table><thead><tr><th>Blood 25(OH)D</th><th>What the NIH says</th></tr></thead><tbody>
<tr><td>Below 12 ng/mL (30 nmol/L)</td><td>At risk of deficiency</td></tr>
<tr><td>20 ng/mL (50 nmol/L) or more</td><td>Generally adequate for bone and overall health in healthy people</td></tr>
<tr><td>Above 50 ng/mL (125 nmol/L)</td><td>Linked to potential adverse effects</td></tr>
<tr><td>Above 150 ng/mL (375 nmol/L)</td><td>Typical of vitamin D toxicity</td></tr>
</tbody></table></div>
<p>Toxicity raises blood calcium. This is not only theoretical in India: at PGIMER Chandigarh, vitamin D intoxication caused 8.7% of the cases of sustained high blood calcium among hospitalised adults.</p>
<p>People also respond differently. In a Delhi study, children with obesity given 60,000 IU weekly for five doses had a 25% smaller rise in blood levels than children of normal weight, while some normal-weight children briefly went above the normal range. This is why the right dose depends on a test, not on a pack size.</p>
<h2>Which one should you take?</h2>
<div class="tw"><table><thead><tr><th>Your situation</th><th>Usual approach</th></tr></thead><tbody>
<tr><td>Blood test shows deficiency</td><td>Doctor-prescribed course (often 60,000 IU weekly for 6–12 weeks), re-test, then maintenance</td></tr>
<tr><td>No test, limited sun, want everyday support</td><td>A daily dose around the 600 IU requirement, staying under 4,000 IU a day in total</td></tr>
<tr><td>Already on a 60,000 IU course</td><td>Do not add other vitamin D products without asking your doctor</td></tr>
<tr><td>High calcium, kidney stones, sarcoidosis or kidney disease</td><td>Only under medical supervision</td></tr>
</tbody></table></div>
<p>Whatever the dose, take it with a meal: the NIH notes that fat in the gut enhances vitamin D absorption. Orlistat can lower vitamin D absorption, and vitamin D can interact with some statins. For timing details, see <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take vitamin D3 and B12</a>.</p>
<h2>How the Super Routine Day Pack fits</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> contains {link("d3","vitamin D3 600 IU with K2")}, taken after breakfast with vitamin B12 1 mg, zinc picolinate 12 mg and purified shilajit 250 mg. That is a daily maintenance amount that matches the adult requirement, not a treatment for deficiency. If your doctor has prescribed 60,000 IU, finish that course and ask them whether a daily 600 IU afterwards suits you. If you take warfarin, speak to your doctor first because the pack contains vitamin K2. Price and pack details are in the <a href="/faq/">Super Routine FAQ</a>, and the full list of what to take when is in <a href="/science/super-routine-day-and-night-supplements/">how the two sachets work</a>.</p>
<p>Ask your doctor or pharmacist before starting any vitamin D product if you have a medical condition or take regular medicines.</p>
''',
 "faq": [
  ("Is 60,000 IU vitamin D safe to take every week?", "Only as a short course prescribed after a blood test. Taken weekly it averages about 8,570 IU a day, which is above the 4,000 IU adult upper limit, and long-term use without monitoring can raise blood calcium."),
  ("How long should I take vitamin D 60,000 IU?", "Indian studies typically used 6 to 12 weeks, followed by a re-test and a lower maintenance dose. Follow your doctor's plan rather than continuing indefinitely."),
  ("Is 600 IU of vitamin D a day enough?", "600 IU is the daily requirement for most adults (800 IU over 70) and is meant to maintain normal levels. It is not designed to correct a diagnosed deficiency."),
  ("Can I take daily vitamin D after a 60,000 IU course?", "That is the usual pattern in studies: a correction course followed by a daily maintenance dose. Ask your doctor which dose suits your blood level."),
 ],
 "sources": [S_D, S_NIN, S_SANDERS, S_JOLLIFFE, S_SELVARAJ, S_SRIVASTAVA, S_JINDAL, S_LAL, S_SULAIMAN],
},
# ---------------------------------------------------------------- SHILAJIT LAB REPORT
{
 "path": SCI + "shilajit-lab-report-heavy-metals/", "crumb": "Shilajit Lab Report", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-27", "about": "Heavy metal testing of shilajit",
 "blurb": "How to read a shilajit certificate of analysis: lead, arsenic, mercury and cadmium in ppm, the limits used for herbal products, and red flags.",
 "title": "How to Read a Shilajit Lab Report for Heavy Metals",
 "description": "Shilajit lab report explained: lead, arsenic, mercury and cadmium limits in ppm, what a real certificate of analysis shows, red flags and accredited testing.",
 "h1": "How to read a shilajit lab report for heavy metals",
 "answer": "A real shilajit lab report (certificate of analysis) names an accredited laboratory, matches your batch number, and gives a measured number in ppm (mg/kg) for <strong>lead, arsenic, mercury and cadmium</strong>. Limits often cited for herbal products are 10 ppm for lead and arsenic, 1 ppm for mercury and about 0.2–0.3 ppm for cadmium. Lower is better.",
 "facts": [("Lead, arsenic (herbal limit)", "10 ppm"), ("Mercury", "1 ppm"), ("Cadmium", "≈ 0.2–0.3 ppm"), ("1 ppm equals", "1 mg per kg")],
 "body": f'''
<p>Shilajit is a mineral-rich resin from mountain rock, so it naturally carries whatever metals are in that rock. Many brands now say "lab tested", but a phrase on a label is not a result. This guide shows what a genuine heavy-metal report contains, how to read the numbers, and the red flags that should make you put the jar down.</p>
<h2>Why shilajit needs heavy-metal testing</h2>
<ul>
<li>A 2024 review in <em>Biological Trace Element Research</em> found around 65 elements reported in shilajit, including toxic metals such as lead, arsenic, cadmium and mercury. Most studies found levels below the permissible limits, but some found them exceeded, and the authors conclude that taking shilajit without knowing its metal levels is not safe.</li>
<li>A 2021 analysis of Indian and Pakistani shilajit found lead, arsenic and mercury above permissible limits in the samples tested.</li>
<li>The US Department of Defense's Operation Supplement Safety notes that raw shilajit can contain lead, cadmium, arsenic and mercury, and that "without laboratory testing, there is no way to know the actual ingredients."</li>
<li>This is not only a shilajit issue. In a 2008 <em>JAMA</em> study, 20.7% of Ayurvedic medicines bought online contained detectable lead, mercury or arsenic, and 75% of those products claimed Good Manufacturing Practices.</li>
</ul>
<h2>The parts of a shilajit lab report</h2>
<div class="tw"><table><thead><tr><th>Field</th><th>What to look for</th></tr></thead><tbody>
<tr><td>Laboratory name</td><td>An independent lab, not the brand itself. In India, look for NABL accreditation to ISO/IEC 17025 for the test in question.</td></tr>
<tr><td>Report number and date</td><td>Recent, and from before the batch was sold</td></tr>
<tr><td>Sample or batch number</td><td>Must match the batch number printed on your pack</td></tr>
<tr><td>Method</td><td>An instrumental method for trace metals such as ICP-MS or ICP-OES</td></tr>
<tr><td>Result</td><td>An actual number for each metal, with units</td></tr>
<tr><td>Limit of quantification (LOQ)</td><td>The smallest amount the lab can measure. "ND" or "BLQ" means not detected or below that level.</td></tr>
<tr><td>Specification</td><td>The limit the result is judged against, ideally shown next to it</td></tr>
</tbody></table></div>
<h2>Reading the numbers</h2>
<p>Results are usually in <strong>ppm</strong> (parts per million, the same as mg/kg) or <strong>ppb</strong> (parts per billion, µg/kg). 1 ppm = 1,000 ppb. A lead result of 0.5 ppm is the same as 500 ppb.</p>
<p>The 2024 review summarises the levels recommended by the WHO and the US FDA for herbal products:</p>
<div class="tw"><table><thead><tr><th>Metal</th><th>Limit often cited for herbal products</th><th>What a good report shows</th></tr></thead><tbody>
<tr><td>Lead (Pb)</td><td>10 ppm</td><td>A measured value well below the limit, or ND</td></tr>
<tr><td>Arsenic (As)</td><td>10 ppm</td><td>A measured value well below the limit, or ND</td></tr>
<tr><td>Mercury (Hg)</td><td>1 ppm</td><td>ND or a very low value</td></tr>
<tr><td>Cadmium (Cd)</td><td>0.2–0.3 ppm</td><td>ND or a very low value</td></tr>
</tbody></table></div>
<p>These are ceilings, not targets. To see what a result means for you, multiply it by the amount you take. Example: shilajit with 1 ppm lead taken at 250 mg (0.25 g) a day gives 0.25 micrograms of lead a day. Smaller is always better, and no one should treat a "passing" result as permission to take more than the label says.</p>
<h2>Red flags on a shilajit lab report</h2>
<ul>
<li><strong>No numbers:</strong> "heavy metals: complies" or "passed" without a value for each metal.</li>
<li><strong>Missing metals:</strong> only lead tested, with no arsenic, mercury or cadmium.</li>
<li><strong>No batch match:</strong> the report is for a different batch, or has no batch number at all.</li>
<li><strong>Old or undated:</strong> a report from years ago does not describe what is in today's jar.</li>
<li><strong>No units, or the wrong ones:</strong> a result of "0.8" means nothing without ppm or ppb.</li>
<li><strong>In-house only:</strong> the brand tested its own product, or the lab cannot be found.</li>
<li><strong>Unverifiable accreditation:</strong> you can check a lab's status with NABL.</li>
</ul>
<h2>What else a good report covers</h2>
<p>Heavy metals are the priority, but a complete certificate usually also shows microbial tests (total plate count, yeast and mould, E. coli, Salmonella) and, for many brands, fulvic acid content. WebMD notes that the FDA has not tested shilajit products to confirm that they contain what their labels state, and that shilajit's contents vary by mountain range, so batch-level testing matters.</p>
<h2>Who should avoid shilajit</h2>
<ul>
<li>Anyone allergic to shilajit (mineral pitch, mumio). Operation Supplement Safety lists possible allergic reactions, raised blood pressure and dizziness.</li>
<li>Pregnant or breastfeeding women: it is not known whether shilajit is safe.</li>
<li>People with kidney, liver or prostate problems, or on testosterone therapy: speak to a doctor first.</li>
<li>Anyone on regular medicines: interactions between shilajit and medicines are not fully understood.</li>
</ul>
<h2>How Super Routine handles shilajit testing</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> contains {link("shil","purified Himalayan shilajit")} 250 mg, taken after breakfast with vitamin D3, B12 and zinc. Our specification is no detectable lead, arsenic, mercury, cadmium or thallium. Super Routine is pre-launch: each batch will be tested by an independent laboratory before release, and the reports will be published on this site, with the batch number, so you can read them using the checklist above. More on why shilajit sits in the morning sachet is in <a href="/science/super-routine-day-and-night-supplements/">how the two Super Routine sachets work</a> and the <a href="/science/best-supplements-to-take-in-the-morning/">best supplements to take in the morning</a>. Common questions are answered in the <a href="/faq/">Super Routine FAQ</a>.</p>
<p>Ask your doctor or pharmacist before taking shilajit if you have a medical condition or take regular medicines.</p>
''',
 "faq": [
  ("What is a safe level of lead in shilajit?", "Limits often cited for herbal products are 10 ppm for lead and arsenic, 1 ppm for mercury and about 0.2 to 0.3 ppm for cadmium. A good report shows values well below these, or not detected."),
  ("Is Indian shilajit safe?", "It depends on the batch, not the country. Studies of Indian and Pakistani shilajit have found heavy metals above permissible limits in some samples, so only buy purified shilajit with a batch-matched lab report."),
  ("What does ND mean on a shilajit lab report?", "ND means not detected: the metal was below the smallest amount the lab can measure. Check the report's limit of quantification to see how low that is."),
  ("How do I know if a shilajit lab report is real?", "Check that it names an independent lab you can verify, matches your batch number, is recent, and gives a number with units for lead, arsenic, mercury and cadmium."),
 ],
 "sources": [S_HUSSAIN, S_ALDAKHEEL, S_SAPER, S_OPSS, S_SHIL_W, S_NABL],
},
# ---------------------------------------------------------------- WOMEN'S DAILY VITAMINS
{
 "path": SCI + "daily-vitamins-for-women-india/", "crumb": "Daily Vitamins for Women in India", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-27", "about": "Daily vitamins and minerals for adult women in India",
 "blurb": "Iron, folic acid, vitamin D, calcium and B12 for women in India: ICMR-NIN requirements, upper limits, timing and what to avoid taking together.",
 "title": "Daily Vitamins for Women in India: What Matters Most",
 "description": "Which daily vitamins women in India may need: iron, folic acid, vitamin D, calcium and B12. ICMR-NIN requirements, upper limits, timing and cautions.",
 "h1": "Daily vitamins for women in India: what matters most",
 "answer": "For most women in India the nutrients that matter most are <strong>iron</strong> (needs are highest during the menstruating years), <strong>folic acid</strong> if you could become pregnant, <strong>vitamin D</strong> and <strong>calcium</strong> for bones, and <strong>vitamin B12</strong> if you are vegetarian. Test before taking iron, keep iron and calcium apart, and stay under each upper limit.",
 "facts": [("Iron (ICMR-NIN, women)", "29 mg/day"), ("Folic acid if pregnancy possible", "400 mcg/day (NIH)"), ("Calcium (ICMR-NIN)", "1,000 mg/day"), ("Vitamin D", "600 IU/day")],
 "body": f'''
<p>Search results for "daily vitamins for women" are mostly product listings with 25 or more ingredients. This guide starts from what Indian women actually need, using the ICMR-National Institute of Nutrition (ICMR-NIN) 2020 requirements for Indians and the NIH Office of Dietary Supplements for upper limits and interactions. Food comes first; supplements fill specific gaps.</p>
<h2>Daily needs for adult women in India</h2>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>ICMR-NIN RDA, women (2020)</th><th>Adult upper limit (NIH)</th><th>Who is most likely to fall short</th></tr></thead><tbody>
<tr><td>Iron</td><td>29 mg</td><td>45 mg</td><td>Heavy periods, pregnancy, vegetarian diets</td></tr>
<tr><td>Folate</td><td>220 mcg DFE</td><td>1,000 mcg (folic acid from supplements and fortified foods)</td><td>Women who could become pregnant</td></tr>
<tr><td>Calcium</td><td>1,000 mg</td><td>2,500 mg (19–50), 2,000 mg (51+)</td><td>Low dairy intake, after menopause</td></tr>
<tr><td>{link("d3","Vitamin D")}</td><td>600 IU</td><td>4,000 IU</td><td>Little sun exposure, mostly indoor work</td></tr>
<tr><td>{link("b12","Vitamin B12")}</td><td>2.2 mcg</td><td>None set</td><td>Vegetarians and vegans</td></tr>
</tbody></table></div>
<p>The RDAs are totals from food and supplements. ICMR-NIN uses a reference body weight of 55 kg for Indian women. Pregnancy and breastfeeding change these needs; follow your doctor's prenatal advice.</p>
<h2>Iron: important, but test first</h2>
<p>Women need far more iron than men during the menstruating years: the NIH RDA is 18 mg for women aged 19–50 versus 8 mg for men. The ICMR-NIN requirement for Indian women is higher still, at 29 mg a day. The NIH lists heavy periods and pregnancy as the main risk factors for deficiency, and notes that vegetarian diets need about 1.8 times more iron.</p>
<p>Iron is still not a just-in-case supplement. The upper limit is 45 mg a day, and doses at or above that commonly cause nausea and constipation. People with haemochromatosis should avoid iron supplements. Ask for a blood test (haemoglobin and ferritin) before starting, and take iron only as advised.</p>
<ul>
<li>Vitamin C, for example from lemon, amla or guava, improves absorption of plant iron.</li>
<li>Take iron and calcium supplements at different times of day.</li>
<li>Levothyroxine (thyroid medicine) should not be taken within 4 hours of iron.</li>
<li>Acid-reducing medicines (PPIs) lower iron absorption.</li>
</ul>
<h2>Folic acid: for any woman who could become pregnant</h2>
<p>The NIH states that women of childbearing age should get 400 mcg a day of folic acid from supplements or fortified foods, on top of folate from food. The US Preventive Services Task Force advises starting 400–800 mcg a day at least one month before conception and continuing through the first 2–3 months of pregnancy. Keep folic acid from supplements and fortified foods under 1,000 mcg a day unless a doctor prescribes more. If you take antiepileptic medicines or methotrexate, check with your doctor before taking folate.</p>
<h2>Vitamin D and calcium: for bones</h2>
<p>Vitamin D contributes to normal calcium absorption and bones. The adult requirement is 600 IU a day; stay under 4,000 IU unless a doctor prescribes a treatment course (see <a href="/science/vitamin-d-60000-iu-vs-daily-600-iu/">vitamin D 60,000 IU vs daily 600 IU</a>).</p>
<p>For calcium, food is the best starting point: dairy foods such as milk, curd and paneer. If you supplement, absorption is highest in doses of <strong>500 mg or less</strong>, so split larger amounts. Calcium carbonate is absorbed better with food; calcium citrate can be taken without food. The NIH notes that higher supplemental calcium might increase the risk of kidney stones, and that calcium should be kept 4 hours from levothyroxine and 2 hours from quinolone antibiotics. The NIH RDA rises to 1,200 mg for women over 50.</p>
<h2>Vitamin B12: essential for vegetarians</h2>
<p>B12 is found naturally in animal foods and is poorly represented in plants, so vegetarian and vegan women are at higher risk of low levels. Dairy and eggs help, but many vegetarians benefit from a supplement. The ICMR-NIN requirement is 2.2 mcg a day.</p>
<h2>A simple day and night routine for women</h2>
<div class="tw"><table><thead><tr><th>When</th><th>What</th><th>Why then</th></tr></thead><tbody>
<tr><td>Morning, with breakfast</td><td>Vitamin D, B12, folic acid</td><td>Vitamin D absorbs best with a meal containing fat</td></tr>
<tr><td>Midday, with a vitamin C-rich meal (if prescribed)</td><td>Iron</td><td>Keeps iron away from calcium and thyroid medicine</td></tr>
<tr><td>Evening, with dinner</td><td>Calcium (500 mg or less at a time), magnesium</td><td>Spaces calcium away from iron</td></tr>
</tbody></table></div>
<p>More on which supplements to keep apart is in <a href="/science/supplements-not-to-take-together/">supplements not to take together</a>.</p>
<h2>Pregnancy and breastfeeding</h2>
<p>Needs change in pregnancy (the NIH iron RDA rises to 27 mg), and prenatal supplements should be chosen with your doctor. Some popular "women's wellness" herbs are not suitable: the NIH says ashwagandha may not be safe during pregnancy or breastfeeding, and it may affect thyroid function.</p>
<h2>How Super Routine fits for women</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> (after breakfast) contains vitamin D3 600 IU with K2, vitamin B12 1 mg, zinc picolinate 12 mg and purified shilajit 250 mg. The <a href="/night-pack/">Night Pack</a> (after dinner or 30–60 minutes before bed) contains magnesium glycinate 1000 mg (140 mg elemental), ashwagandha KSM-66 300 mg, omega-3 rTG 750 mg and melatonin 3 mg. It covers vitamin D, B12 and magnesium, but it deliberately contains <strong>no iron, folic acid or calcium</strong>, so women who need those should take them separately, as advised by their doctor and spaced as above. Super Routine is not for women who are pregnant, trying to conceive or breastfeeding, or who take thyroid, sedative or blood-thinning medicines, unless their doctor agrees. See the <a href="/faq/">Super Routine FAQ</a> for the ₹1,200/month founding price, the <a href="/science/best-daily-supplements-india/">best daily supplements in India</a> for a broader view, and our guide to <a href="/science/supplements-for-men-india/">daily supplements for men in India</a>.</p>
<p>Ask your doctor or pharmacist before starting any supplement if you have a medical condition or take regular medicines.</p>
''',
 "faq": [
  ("What vitamins should a woman take daily in India?", "Only those that fill a gap. For many women that means vitamin D (little sun), vitamin B12 (vegetarians), folic acid if pregnancy is possible, and iron or calcium if diet or a blood test shows a need."),
  ("Should women take iron every day?", "Not without a reason. Iron needs are higher during the menstruating years, but get a blood test first and take iron only as advised. The adult upper limit is 45 mg a day."),
  ("Can I take iron and calcium together?", "It is better to take them at different times of day, because calcium may reduce iron absorption."),
  ("Do I need folic acid if I am not pregnant?", "The NIH advises 400 mcg a day of folic acid for all women who could become pregnant, because it matters in the earliest weeks, often before a pregnancy is known."),
 ],
 "sources": [S_NIN, S_FE, S_FOL, S_CA, S_D, S_RIZZO, S_ASH_C],
},
# ---------------------------------------------------------------- MAGNESIUM GLYCINATE + ASHWAGANDHA
{
 "path": SCI + "magnesium-glycinate-and-ashwagandha-together/", "crumb": "Magnesium Glycinate and Ashwagandha", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-26", "about": "Taking magnesium glycinate and ashwagandha together",
 "blurb": "Can you take magnesium glycinate and ashwagandha together? What the evidence shows, the best time, safe doses, and who should avoid the pair.",
 "title": "Magnesium Glycinate and Ashwagandha Together: Is It Safe?",
 "description": "Can you take magnesium glycinate and ashwagandha together? No known interaction, but each has its own limits. Evidence, timing and who should avoid it.",
 "h1": "Magnesium glycinate and ashwagandha together: is it safe?",
 "answer": "Yes, for most healthy adults. NIH fact sheets list <strong>no interaction between magnesium and ashwagandha</strong>. The cautions come from each one separately: keep supplemental magnesium under <strong>350 mg a day</strong>, and avoid ashwagandha if you are pregnant, have thyroid or liver problems, or take sedatives, thyroid, diabetes, blood pressure or immune-suppressing medicines.",
 "facts": [("Known interaction", "None listed by NIH"), ("Magnesium limit (supplements)", "350 mg/day"), ("Ashwagandha in studies", "240–1,250 mg/day extract"), ("Ashwagandha safety data", "Up to about 3 months")],
 "body": f'''
<p>Magnesium glycinate and ashwagandha are two of the most popular evening supplements in India, and they are often sold in the same tablet. This guide covers what each one does, whether taking them together is safe, what the only trial of a similar combination found, and how to time them. Every fact here comes from the NIH Office of Dietary Supplements (ODS), NCCIH or a peer-reviewed study, listed at the end.</p>
<h2>Can you take magnesium glycinate and ashwagandha together?</h2>
<p>Yes, for most healthy adults. The NIH ODS fact sheets for magnesium and for ashwagandha each list the medicines they interact with. Neither lists the other. Magnesium's interactions are with certain antibiotics, bisphosphonates, diuretics and acid-reducing medicines; ashwagandha's are with thyroid, diabetes, blood pressure, immunosuppressant and sedative medicines. So the pair has no known interaction of its own, and the safety rules are simply the rules for each ingredient.</p>
<div class="tw"><table><thead><tr><th></th><th>{link("mg","Magnesium glycinate")}</th><th>{link("ash","Ashwagandha")}</th></tr></thead><tbody>
<tr><td>What it is</td><td>Magnesium bound to the amino acid glycine</td><td>Root (or root-and-leaf) extract of <em>Withania somnifera</em></td></tr>
<tr><td>Doses studied or advised</td><td>Adult RDA 400–420 mg (men), 310–320 mg (women) from all sources</td><td>240–1,250 mg/day of extract in stress trials; 250–600 mg/day KSM-66 in sleep trials</td></tr>
<tr><td>Upper limit or safety window</td><td>350 mg/day from supplements</td><td>Well tolerated for up to about 3 months; long-term safety not known</td></tr>
<tr><td>Common side effects</td><td>Diarrhoea, nausea, cramping at high doses</td><td>Stomach upset, loose stools, nausea, drowsiness</td></tr>
<tr><td>Main medicine interactions</td><td>Tetracycline and quinolone antibiotics, bisphosphonates, diuretics, PPIs</td><td>Thyroid, diabetes, blood pressure, immunosuppressant and sedative medicines</td></tr>
</tbody></table></div>
<h2>Why people take them together</h2>
<p>They do different jobs. Magnesium is an essential mineral; it contributes to normal muscle and nervous system function, and many diets fall short of the recommended amount. Ashwagandha is an Ayurvedic herb that has been studied for stress and sleep. The ODS summarises that several small, short trials found it reduced stress and anxiety compared with placebo, and a 2021 meta-analysis of five studies found a small but significant effect on sleep, larger in people with insomnia. Both are commonly taken in the evening as part of a wind-down routine.</p>
<h2>What the research on the combination shows</h2>
<p>There are no large trials of magnesium glycinate plus ashwagandha specifically. The closest is a 2026 randomised, double-blind trial in 103 healthy, physically active adults. One group took a morning supplement containing <strong>600 mg ashwagandha</strong> with another adaptogen; another took an evening supplement with <strong>magnesium L-threonate (145 mg magnesium)</strong>, L-theanine and apigenin; a third took both; a fourth took placebos, for two weeks.</p>
<p>The results were honest and modest. The <strong>morning ashwagandha group alone</strong> showed lower weekly perceived stress and better subjective sleep quality than placebo. The group taking <strong>both</strong> did not do better; on sleep quality, the morning-only group did better than the combination group. The authors note that healthy people over a short period may have little room to improve. The magnesium form was threonate, not glycinate, so the result does not transfer directly. The fair conclusion: the combination is not proven to work better than either alone.</p>
<h2>Best time to take magnesium glycinate and ashwagandha</h2>
<ul>
<li><strong>Magnesium glycinate:</strong> any time of day; most people take it with dinner or in the evening.</li>
<li><strong>Ashwagandha:</strong> the NIH summary does not set a best time, and the 2026 trial above gave it in the morning. Choose one time and keep to it. Because drowsiness is a possible side effect, the evening suits many people.</li>
<li><strong>Space magnesium from antibiotics:</strong> take tetracycline or quinolone antibiotics at least 2 hours before, or 4–6 hours after, magnesium. Keep oral bisphosphonates 2 hours apart.</li>
<li><strong>Taking zinc as well?</strong> Very high zinc doses (around 142 mg a day) can interfere with magnesium absorption. Normal doses are fine; see <a href="/science/zinc-and-magnesium-together/">zinc and magnesium together</a>.</li>
</ul>
<p>Adding melatonin? Read <a href="/science/melatonin-and-magnesium-together/">melatonin and magnesium together</a>; it covers the extra drowsiness and driving cautions.</p>
<h2>Who should not take ashwagandha with magnesium</h2>
<ul>
<li><strong>Pregnant women:</strong> some experts advise against ashwagandha in pregnancy, and the French food safety agency ANSES advises against it during pregnancy and breastfeeding.</li>
<li><strong>Thyroid conditions or thyroid medicine:</strong> ashwagandha might affect thyroid function; cases of thyrotoxicosis that resolved on stopping have been reported.</li>
<li><strong>Liver problems:</strong> a few cases of liver injury have been reported with ashwagandha.</li>
<li><strong>Men with hormone-sensitive prostate cancer:</strong> ashwagandha might not be safe, because it may raise testosterone.</li>
<li><strong>Anyone on diabetes, blood pressure, immunosuppressant or sedative medicines:</strong> ask your doctor first.</li>
<li><strong>Kidney disease:</strong> the risk of magnesium toxicity rises when kidney function is impaired.</li>
</ul>
<h2>How much is too much?</h2>
<p>Add up magnesium from every product. The 350 mg limit counts magnesium from supplements and medicines (including antacids and laxatives), not from food. Loose stools are the usual first sign of too much. Labels often show the compound weight, not the magnesium itself; our guide to <a href="/science/elemental-magnesium-explained/">elemental magnesium</a> shows how to work it out. For ashwagandha, the NIH notes that benefits in stress trials appeared greater at 500–600 mg a day, and that safety beyond about 3 months is unknown, so review long-term use with your doctor.</p>
<h2>How the Super Routine Night Pack combines them</h2>
<p>The Super Routine <a href="/night-pack/">Night Pack</a> contains magnesium glycinate 1000 mg (<strong>140 mg elemental</strong>, well under the 350 mg limit) and <strong>ashwagandha KSM-66 300 mg</strong>, within the range used in sleep studies, together with omega-3 rTG 750 mg and melatonin 3 mg. Take it after dinner or 30–60 minutes before bed. Zinc is in the separate <a href="/day-pack/">Day Pack</a>, after breakfast. Because the Night Pack already contains ashwagandha and magnesium, do not add another ashwagandha or high-dose magnesium product. For price and sachet details see the <a href="/faq/">Super Routine FAQ</a>, and for the wider evidence, our guide to the <a href="/science/best-supplements-for-night/">best supplements to take at night</a>.</p>
<p>If you take any regular medicine, or have a thyroid, liver or kidney condition, ask your doctor or pharmacist before starting.</p>
''',
 "faq": [
  ("Can I take magnesium glycinate and ashwagandha at night?", "Yes. Many people take both in the evening. Ashwagandha can cause drowsiness, so the evening suits most people. Keep supplemental magnesium under 350 mg a day."),
  ("Is it safe to take ashwagandha and magnesium every day?", "For most healthy adults, short-term daily use appears safe. Ashwagandha has been studied for up to about 3 months and its long-term safety is not known, so review longer use with your doctor."),
  ("Does magnesium glycinate interact with ashwagandha?", "No interaction between them is listed in the NIH fact sheets. Each has its own medicine interactions, such as antibiotics for magnesium and thyroid or sedative medicines for ashwagandha."),
  ("Who should not take magnesium and ashwagandha together?", "Pregnant or breastfeeding women, people with thyroid, liver or kidney conditions, men with hormone-sensitive prostate cancer, and anyone taking thyroid, diabetes, blood pressure, immunosuppressant or sedative medicines without medical advice."),
 ],
 "sources": [S_MG, S_ASH, S_MASTROFINI, S_ZN],
},
# ---------------------------------------------------------------- ELEMENTAL MAGNESIUM
{
 "path": SCI + "elemental-magnesium-explained/", "crumb": "Elemental Magnesium Explained", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-26", "about": "Elemental magnesium in supplements",
 "blurb": "What elemental magnesium means, how much is in glycinate, citrate and oxide, how to read a magnesium label in India, and the 350 mg limit.",
 "title": "Elemental Magnesium Explained: How to Read Labels in India",
 "description": "Elemental magnesium is the magnesium itself, not the whole compound. How much is in glycinate, citrate and oxide, how to read labels, and the 350 mg limit.",
 "h1": "Elemental magnesium explained: how to read magnesium labels in India",
 "answer": "<strong>Elemental magnesium</strong> is the weight of the magnesium itself, without the compound it is bound to. \"1000 mg magnesium glycinate\" gives only about <strong>140 mg elemental magnesium</strong>, because glycinate is roughly 14% magnesium. Compare products by elemental magnesium, and keep the total from supplements under <strong>350 mg a day</strong>.",
 "facts": [("Glycinate", "≈14% magnesium"), ("Citrate", "≈11–16%"), ("Oxide", "≈60%, poorly absorbed"), ("Supplement limit", "350 mg/day elemental")],
 "body": f'''
<p>Magnesium never comes alone in a tablet or sachet. It is always bound to something else (glycine, citric acid, oxygen, chloride) to make a stable compound. That compound is what is weighed on many labels, which is why two products that both say "500 mg" can contain very different amounts of magnesium. This guide explains the difference and how to compare products sold in India.</p>
<h2>What does elemental magnesium mean?</h2>
<p>Elemental magnesium is the share of a compound's weight that is magnesium. The rest is the carrier. The NIH Office of Dietary Supplements notes that a product's Supplement Facts panel declares the amount of elemental magnesium, and ConsumerLab explains that magnesium can make up less than half the weight of compounds such as citrate, chloride and glycinate. Recommended intakes and upper limits are always given in elemental magnesium.</p>
<h2>How much elemental magnesium is in each form?</h2>
<div class="tw"><table><thead><tr><th>Form</th><th>Elemental magnesium (approx.)</th><th>Elemental Mg in 500 mg of compound</th><th>Absorption note (NIH)</th></tr></thead><tbody>
<tr><td>Oxide</td><td>60%</td><td>≈300 mg</td><td>Lower bioavailability</td></tr>
<tr><td>Carbonate</td><td>45%</td><td>≈225 mg</td><td>Not compared by NIH</td></tr>
<tr><td>Hydroxide</td><td>42%</td><td>≈210 mg</td><td>Common in antacids and laxatives</td></tr>
<tr><td>Citrate</td><td>11–16%</td><td>≈56–80 mg</td><td>Higher bioavailability</td></tr>
<tr><td>Glycinate (bisglycinate)</td><td>≈14%</td><td>≈70 mg</td><td>Not compared in the NIH summary</td></tr>
<tr><td>Chloride</td><td>12%</td><td>≈60 mg</td><td>Higher bioavailability</td></tr>
<tr><td>Lactate</td><td>12%</td><td>≈60 mg</td><td>Higher bioavailability</td></tr>
<tr><td>Aspartate</td><td>10%</td><td>≈50 mg</td><td>Higher bioavailability</td></tr>
<tr><td>Sulfate</td><td>10%</td><td>≈50 mg</td><td>Lower bioavailability</td></tr>
<tr><td>Gluconate</td><td>5%</td><td>≈25 mg</td><td>Not compared by NIH</td></tr>
</tbody></table></div>
<p>Percentages for oxide, carbonate, hydroxide, chloride, lactate, aspartate, sulfate and gluconate come from a 2019 review in <em>Medical Sciences</em>. For citrate, ConsumerLab gives 11.2% for magnesium citrate and 16.2% for trimagnesium dicitrate, both of which may be labelled "magnesium citrate". The glycinate figure is calculated from its formula: magnesium (24.3 g/mol) is about 14% of magnesium bisglycinate (about 172 g/mol).</p>
<h2>More elemental magnesium is not the same as more absorbed</h2>
<p>Oxide looks best on paper, with 60% magnesium, but the NIH notes that forms which dissolve well in liquid are absorbed more completely, and that the aspartate, citrate, lactate and chloride forms tend to have higher bioavailability than oxide and sulfate. A small glycinate dose may therefore be a better daily top-up than a large oxide one. Absorption also depends on the dose and on your own magnesium status.</p>
<h2>How to read a magnesium label in India</h2>
<p>Look for which of these two lines the label uses:</p>
<ul>
<li><strong>"Magnesium glycinate 1000 mg"</strong> means the compound. Multiply by the percentage above: about 140 mg of magnesium.</li>
<li><strong>"Magnesium (as magnesium glycinate) 140 mg"</strong> or <strong>"elemental magnesium 140 mg"</strong> means the magnesium itself. ConsumerLab explains that a line written this way should contain that amount of actual magnesium.</li>
</ul>
<p>If a label gives only the compound weight and the brand will not tell you the elemental figure, you cannot compare it fairly with other products. Also check the serving size: a "per serving" figure may mean two or three tablets.</p>
<h2>How much elemental magnesium do you need?</h2>
<div class="tw"><table><thead><tr><th></th><th>Men</th><th>Women</th></tr></thead><tbody>
<tr><td>ICMR-NIN RDA for Indians (2020)</td><td>440 mg</td><td>370 mg</td></tr>
<tr><td>US RDA, age 31+ (NIH)</td><td>420 mg</td><td>320 mg</td></tr>
<tr><td>Upper limit from supplements and medicines (NIH)</td><td colspan="2">350 mg</td></tr>
</tbody></table></div>
<p>The RDA is your total from food and supplements. The 350 mg upper limit applies only to magnesium from supplements and medicines, not food. A supplement is meant to close the gap between what you eat and what you need, not to supply the whole RDA.</p>
<h2>Signs you are taking too much</h2>
<p>The NIH says high doses of magnesium from supplements or medicines often cause diarrhoea, which can be accompanied by nausea and abdominal cramping. Very large doses of magnesium-containing laxatives and antacids (typically over 5,000 mg a day) have caused toxicity, and the risk rises with impaired kidney function. Count antacids and laxatives that contain magnesium in your daily total.</p>
<h2>Medicines to space from magnesium</h2>
<ul>
<li><strong>Tetracycline and quinolone antibiotics</strong> (doxycycline, ciprofloxacin, levofloxacin): take at least 2 hours before or 4–6 hours after magnesium.</li>
<li><strong>Oral bisphosphonates</strong> (alendronate): keep 2 hours apart.</li>
<li><strong>Diuretics and long-term proton pump inhibitors:</strong> they can change magnesium levels; ask your doctor.</li>
</ul>
<h2>Worked example: the Super Routine Night Pack</h2>
<p>The Super Routine <a href="/night-pack/">Night Pack</a> contains <strong>magnesium glycinate 1000 mg, giving 140 mg elemental magnesium</strong>. That is 40% of the 350 mg supplemental limit, leaving room for food and other products. We chose {link("mg","magnesium glycinate")} for its gentle profile on the stomach. Zinc is kept in the separate <a href="/day-pack/">Day Pack</a> (see <a href="/science/zinc-and-magnesium-together/">zinc and magnesium together</a>). If you already take another magnesium product, add the elemental amounts together before starting. More questions are answered in the <a href="/faq/">Super Routine FAQ</a>, and the evening evidence is covered in <a href="/science/magnesium-glycinate-and-ashwagandha-together/">magnesium glycinate and ashwagandha together</a>.</p>
''',
 "faq": [
  ("How much elemental magnesium is in 500 mg of magnesium glycinate?", "About 70 mg. Magnesium glycinate is roughly 14% magnesium by weight, so 1000 mg gives about 140 mg."),
  ("Is 140 mg of elemental magnesium enough?", "It is a top-up, not a full day's need. Indian adults need 370–440 mg a day in total (ICMR-NIN), mostly from food. 140 mg stays well under the 350 mg limit for supplements."),
  ("Which form of magnesium has the most elemental magnesium?", "Magnesium oxide, at about 60%. But the NIH notes that oxide is absorbed less well than citrate, chloride, lactate or aspartate."),
  ("Does the 350 mg limit include magnesium from food?", "No. The NIH upper limit of 350 mg covers magnesium from supplements and medicines only. Magnesium from food does not count towards it."),
 ],
 "sources": [S_MG, S_MG_REVIEW, S_CL_MG, S_NIN],
},
# ---------------------------------------------------------------- MEN'S STACK
{
 "path": SCI + "supplements-for-men-india/", "crumb": "Supplements for Men in India", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-26", "about": "Daily supplements for adult men in India",
 "blurb": "An honest day and night supplement stack for men in India: vitamin D, B12, zinc, magnesium and omega-3, with Indian RDAs, limits and timing.",
 "title": "Daily Supplements for Men in India: A Day and Night Stack",
 "description": "Which daily supplements men in India may need: vitamin D, B12, zinc, magnesium and omega-3. Indian RDAs, safe upper limits, morning vs night timing, cautions.",
 "h1": "Daily supplements for men in India: an honest day and night stack",
 "answer": "Most men in India do not need a long list of pills. Worth considering: <strong>vitamin D</strong> if you get little sun, <strong>vitamin B12</strong> if you are vegetarian, and <strong>magnesium</strong>, <strong>zinc</strong> or <strong>omega-3</strong> if your diet is short. Take vitamin D, B12 and zinc with breakfast, and magnesium in the evening. Skip iron unless a test shows you need it.",
 "facts": [("Vitamin D (ICMR-NIN)", "600 IU/day"), ("Magnesium (men, ICMR-NIN)", "440 mg/day"), ("Zinc (men, ICMR-NIN)", "17 mg/day"), ("Iron", "Only if tested low")],
 "body": f'''
<p>Most "men's multivitamin" pages are product lists. This guide starts from what Indian men actually need, using the ICMR-National Institute of Nutrition (ICMR-NIN) requirements for Indians and the NIH Office of Dietary Supplements (ODS) for safety limits and interactions. It then sorts the useful nutrients into a simple morning and evening routine. Food comes first; supplements fill the gaps.</p>
<h2>Daily needs for adult men in India</h2>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>ICMR-NIN RDA, men (2020)</th><th>Adult upper limit (NIH)</th><th>Who is most likely to fall short</th></tr></thead><tbody>
<tr><td>{link("d3","Vitamin D")}</td><td>600 IU</td><td>4,000 IU</td><td>Limited sun, darker skin, older age, obesity</td></tr>
<tr><td>{link("b12","Vitamin B12")}</td><td>2.2 mcg</td><td>None set</td><td>Vegetarians, older adults, metformin or antacid users</td></tr>
<tr><td>{link("zn","Zinc")}</td><td>17 mg</td><td>40 mg</td><td>Vegetarians (phytates in grains and beans reduce absorption)</td></tr>
<tr><td>{link("mg","Magnesium")}</td><td>440 mg</td><td>350 mg from supplements</td><td>Diets low in whole grains, pulses, nuts and greens</td></tr>
<tr><td>{link("om","Omega-3 (EPA/DHA)")}</td><td>No RDA set</td><td>Up to 5 g/day judged safe (FDA)</td><td>Men who rarely eat fish</td></tr>
</tbody></table></div>
<p>The RDAs are totals from food and supplements. ICMR-NIN uses a reference body weight of 65 kg for Indian men.</p>
<h2>The morning stack</h2>
<p><strong>Vitamin D.</strong> The NIH lists limited sun exposure, darker skin, older age and obesity among the factors that raise the risk of low vitamin D, and these apply to many office-based men in Indian cities. Take it with breakfast or another meal. Stay under 4,000 IU a day unless a doctor prescribes a treatment course; excess raises blood calcium and can cause nausea, weakness, excessive thirst and kidney stones. See <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take vitamin D3 and B12</a>.</p>
<p><strong>Vitamin B12.</strong> B12 comes naturally only from animal foods, so vegetarian men are at higher risk, as are men taking metformin or acid-reducing medicines. Oral absorption of large doses is low (about 1.3% of a 1,000 mcg dose), which is why supplements contain far more than the 2.2 mcg RDA. No upper limit has been set.</p>
<p><strong>Zinc.</strong> Zinc contributes to normal immune function. Men need more than women (17 mg vs 13 mg a day per ICMR-NIN), and vegetarians absorb less because of phytates. Keep total zinc under 40 mg a day: about 50 mg or more for weeks can lower copper status. Take quinolone or tetracycline antibiotics at least 2 hours before or 4–6 hours after zinc.</p>
<h2>The evening stack</h2>
<p><strong>Magnesium.</strong> It contributes to normal muscle and nervous system function. Keep supplemental magnesium under 350 mg a day of elemental magnesium; high doses cause diarrhoea. Read the label carefully, because the compound weight is not the magnesium content (see <a href="/science/elemental-magnesium-explained/">elemental magnesium explained</a>).</p>
<p><strong>Omega-3.</strong> There is no RDA for EPA and DHA. For men who rarely eat fish, a fish oil (or an algal oil, for vegetarians, which usually gives 100–300 mg DHA) is one option. Take it with a meal to reduce fishy aftertaste. Men on warfarin should have their INR monitored, and very high doses (4 g a day for years) slightly increased atrial fibrillation risk in people with heart disease.</p>
<p><strong>Optional: ashwagandha or melatonin for sleep and stress.</strong> Evidence for ashwagandha on stress and sleep is modest and short-term, and NCCIH notes that guidelines do not recommend melatonin for chronic insomnia. If you try either, see <a href="/science/magnesium-glycinate-and-ashwagandha-together/">magnesium glycinate and ashwagandha together</a> and the <a href="/science/best-supplements-for-night/">best supplements to take at night</a>.</p>
<h2>What men usually do not need</h2>
<ul>
<li><strong>Iron:</strong> it is not a just-in-case supplement. The adult upper limit is 45 mg a day, and iron interacts with zinc, levothyroxine and levodopa. Take it only if a blood test shows a need.</li>
<li><strong>Stacks of single products that overlap:</strong> a men's multivitamin plus separate zinc and vitamin D can push you over the limits above. Add up every label.</li>
<li><strong>"Booster" claims:</strong> be wary of any product that promises hormonal or performance results. Supplements support normal nutrition; they are not medicines.</li>
</ul>
<h2>Safety notes for men</h2>
<ul>
<li><strong>Prostate:</strong> the NIH says ashwagandha might not be safe for men with hormone-sensitive prostate cancer, because it may raise testosterone. WebMD advises men with prostate problems, or on testosterone therapy, to talk to a doctor before taking shilajit.</li>
<li><strong>Thyroid, diabetes and blood pressure medicines:</strong> ashwagandha may interact with them.</li>
<li><strong>Melatonin:</strong> people with epilepsy and those on blood thinners need medical supervision. Do not drive after taking it.</li>
<li><strong>Kidney disease:</strong> do not take magnesium supplements without medical advice.</li>
</ul>
<h2>Sample day and night routine</h2>
<div class="tw"><table><thead><tr><th>When</th><th>What</th><th>Why then</th></tr></thead><tbody>
<tr><td>After breakfast</td><td>Vitamin D3, B12, zinc</td><td>D3 absorbs best with a meal; easy to remember</td></tr>
<tr><td>After dinner</td><td>Magnesium, omega-3 (and melatonin only if you use it)</td><td>Fits a wind-down routine; keeps magnesium apart from zinc</td></tr>
</tbody></table></div>
<h2>How Super Routine fits this stack</h2>
<p>Super Routine puts this routine into two sachets. The <a href="/day-pack/">Day Pack</a> (after breakfast) contains vitamin D3 600 IU with K2, vitamin B12 1 mg, zinc picolinate 12 mg and purified Himalayan shilajit 250 mg. The <a href="/night-pack/">Night Pack</a> (after dinner or 30–60 minutes before bed) contains magnesium glycinate 1000 mg (140 mg elemental), ashwagandha KSM-66 300 mg, omega-3 rTG 750 mg and melatonin 3 mg. Every dose is below its upper limit, and there is no iron. It is not for everyone: skip it if you take thyroid, sedative or blood-thinning medicines, or have prostate, liver or kidney conditions, unless your doctor agrees. Compare it honestly with single products in <a href="/science/super-routine-vs-separate-supplements/">Super Routine vs 8 separate supplements</a>, or see the <a href="/faq/">Super Routine FAQ</a> for the ₹1,200/month founding price. For a broader view, read the <a href="/science/best-daily-supplements-india/">best daily supplements in India</a>, or the women's guide to <a href="/science/daily-vitamins-for-women-india/">daily vitamins for women in India</a>.</p>
<p>Ask your doctor or pharmacist before starting any supplement if you have a medical condition or take regular medicines.</p>
''',
 "faq": [
  ("What supplements should a man take daily in India?", "Only those that fill a gap. For many Indian men that is vitamin D (little sun), vitamin B12 (vegetarians) and possibly magnesium, zinc or omega-3 if the diet is short. Iron only if a test shows a need."),
  ("Should men take a multivitamin every day?", "It can fill gaps, but check that it does not double up on vitamin D, zinc or iron you already take, and keep every nutrient under its upper limit."),
  ("What is the best time for men to take vitamins?", "Vitamin D, B12 and zinc after breakfast, because vitamin D absorbs best with a meal. Magnesium and, if used, melatonin in the evening."),
  ("How much zinc should a man take daily?", "ICMR-NIN sets the Indian men's requirement at 17 mg a day from food and supplements combined. Keep the total under 40 mg a day."),
 ],
 "sources": [S_NIN, S_D, S_B12, S_ZN, S_MG, S_OM, S_ASH, S_MEL, S_SHIL_W, S_FE],
},
# ---------------------------------------------------------------- BEST DAILY SUPPLEMENTS IN INDIA
{
 "path": SCI + "best-daily-supplements-india/", "crumb": "Best Daily Supplements in India", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-23", "about": "Daily dietary supplements for adults in India",
 "blurb": "Which daily supplements are worth taking in India and for whom: vitamin D, B12, folic acid, iron, calcium and omega-3, with Indian RDAs, upper limits and safety.",
 "title": "Best Daily Supplements in India: An Honest Guide",
 "description": "The best daily supplements in India depend on your diet: vitamin D, B12, folic acid, iron, calcium and omega-3. Who needs them, safe limits, how to choose.",
 "h1": "Best daily supplements in India: an honest guide",
 "answer": "The best daily supplements are the ones that fill a real gap in your diet. For many Indian adults that means <strong>vitamin D</strong> (little sun), <strong>vitamin B12</strong> (vegetarians, older adults), <strong>folic acid</strong> for women who could become pregnant, and <strong>iron</strong> or <strong>calcium</strong> only if diet or a blood test shows a need. Food always comes first.",
 "facts": [("Food first", "Supplements fill gaps"), ("Vitamin D RDA (India)", "600 IU/day"), ("B12 RDA (India)", "2.2 mcg/day"), ("Folic acid (women who could conceive)", "400 mcg/day")],
 "body": f'''
<p>Search for the best daily supplements and you get bestseller lists. This guide does it differently: it starts from who actually benefits, using the ICMR-National Institute of Nutrition (ICMR-NIN) requirements for Indians, the NIH Office of Dietary Supplements (ODS) and the US Centers for Disease Control and Prevention (CDC). As the NIH puts it, nutritional needs should be met primarily through the diet. A supplement is for the gap that is left.</p>
<h2>Best daily supplements at a glance</h2>
<div class="tw"><table><thead><tr><th>Supplement</th><th>Who is most likely to benefit</th><th>Indian adult RDA (ICMR-NIN 2020)</th><th>Upper limit / main caution</th></tr></thead><tbody>
<tr><td>{link("d3","Vitamin D3")}</td><td>Limited sun exposure, darker skin, older adults</td><td>600 IU</td><td>4,000 IU/day; statins, orlistat</td></tr>
<tr><td>{link("b12","Vitamin B12")}</td><td>Vegetarians, adults over 50, metformin or antacid users</td><td>2.2 mcg</td><td>No limit set</td></tr>
<tr><td>Folic acid</td><td>Women who could become pregnant</td><td>Folate 220 mcg DFE (women)</td><td>CDC: 400 mcg folic acid daily for this group</td></tr>
<tr><td>Iron</td><td>Heavy periods, pregnancy, vegetarians, only if tested low</td><td>19 mg men, 29 mg women</td><td>45 mg/day; dangerous for children</td></tr>
<tr><td>Calcium</td><td>Low intake of milk, curd, paneer or ragi</td><td>1,000 mg</td><td>2,500 mg/day (19–50); thyroid medicine</td></tr>
<tr><td>{link("om","Omega-3")}</td><td>People who rarely eat fish</td><td>No RDA for EPA/DHA</td><td>Warfarin; up to 5 g/day EPA+DHA judged safe by the FDA</td></tr>
</tbody></table></div>
<p>The RDAs are totals from food and supplements combined, not the dose a supplement should contain.</p>
<h2>How to choose daily supplements</h2>
<ol>
<li><strong>Look at your diet first.</strong> Vegetarian? Little dairy? Rarely in the sun? Those answers point to specific nutrients.</li>
<li><strong>Test before you take iron or high-dose vitamin D.</strong> Both can cause harm in excess.</li>
<li><strong>Add up every product.</strong> The NIH warns that people who combine a multivitamin with other supplements and fortified foods can exceed upper limits.</li>
<li><strong>Pick products that print exact doses</strong>, so you can check them against the limits above.</li>
</ol>
<h2>1. Vitamin D</h2>
<p>ICMR-NIN sets the adult requirement at <strong>600 IU a day</strong>. The NIH lists people with limited sun exposure, darker skin and older adults among those most likely to be low. Take it with a meal that contains some fat. Keep total intake under 4,000 IU a day unless your doctor prescribes a treatment dose; excess raises blood calcium and can cause nausea, weakness and kidney stones. Timing is covered in <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take vitamin D3 and B12</a>.</p>
<h2>2. Vitamin B12</h2>
<p>B12 occurs naturally only in animal foods, so vegetarians have a higher risk of deficiency, says the NIH. People over 50 are advised to get B12 mainly from fortified foods or supplements, and metformin and acid-reducing medicines can lower B12 levels. The ICMR-NIN requirement is 2.2 mcg a day; supplements contain far more because only a small fraction of a large oral dose is absorbed. No upper limit has been set.</p>
<h2>3. Folic acid (for women who could become pregnant)</h2>
<p>The CDC recommends that all women capable of becoming pregnant get <strong>400 mcg of folic acid daily</strong>, because taking it before and in early pregnancy lowers the chance of neural tube defects. If you are planning a pregnancy, talk to your doctor about a prenatal supplement.</p>
<h2>4. Iron (only if you need it)</h2>
<p>Women with heavy periods, pregnant women and vegetarians are more likely to run short of iron, according to the NIH. But iron is not a "take it just in case" supplement. The adult upper limit is 45 mg a day, high doses cause constipation and nausea, and accidental iron overdose is a leading cause of fatal poisoning in children under 6, so store it out of reach. Iron reduces absorption of levothyroxine, and calcium may reduce iron absorption, so take them at different times. Vitamin C improves absorption of iron from plant foods.</p>
<h2>5. Calcium (if your diet is low in dairy)</h2>
<p>ICMR-NIN sets the adult requirement at 1,000 mg a day. If you eat milk, curd, paneer or ragi daily, you may not need a supplement. If you do, the NIH says absorption is best in doses of 500 mg or less, so split larger amounts, and take calcium carbonate with food. Keep calcium carbonate 4 hours away from levothyroxine.</p>
<h2>6. Omega-3 (if you rarely eat fish)</h2>
<p>There is no official requirement for EPA and DHA, the omega-3s in fish. If you eat little fish, a fish oil or, for vegetarians, an algal oil supplement is one option; the NIH notes algal oils usually provide about 100–300 mg of DHA. Side effects are usually mild (fishy taste, heartburn). People on warfarin should have their INR monitored.</p>
<h2>Do you need a daily multivitamin?</h2>
<p>For healthy adults, the evidence is modest. The NIH summarises the US Preventive Services Task Force view: there is insufficient evidence to judge the balance of benefits and harms of multivitamins for preventing heart disease or cancer. A multivitamin can still be a convenient way to fill gaps, especially for vegetarians and older adults, but check that it does not double up on vitamin D, zinc or iron you already take. Men can see our guide to <a href="/science/supplements-for-men-india/">daily supplements for men in India</a>, and women our guide to <a href="/science/daily-vitamins-for-women-india/">daily vitamins for women in India</a>. For the most common morning nutrients and how to space them, see the <a href="/science/best-supplements-to-take-in-the-morning/">best supplements to take in the morning</a>.</p>
<h2>How Super Routine daily supplements fit</h2>
<p>Super Routine daily supplements are one way to cover several of these gaps in two sachets. The <a href="/day-pack/">Day Pack</a> (after breakfast) contains vitamin D3 600 IU with K2, vitamin B12 1 mg, zinc picolinate 12 mg and purified shilajit 250 mg. The <a href="/night-pack/">Night Pack</a> (after dinner) contains magnesium glycinate (140 mg elemental), ashwagandha KSM-66, omega-3 rTG 750 mg and melatonin 3 mg.</p>
<p>To be clear about what it does not cover: there is <strong>no iron, calcium or folic acid</strong>, because those depend on individual needs and interact with other nutrients and medicines. Women planning a pregnancy should not use Super Routine; it contains ashwagandha, which some experts advise against in pregnancy, and melatonin, which has not been well studied in pregnancy. If you need only one or two nutrients, single products may suit you better; we compare costs openly in <a href="/science/super-routine-vs-separate-supplements/">Super Routine vs 8 separate supplements</a>. The Super Routine price is ₹1,200 a month at the founding rate; see the <a href="/faq/">Super Routine FAQ</a> or <a href="/">join the founding list</a>.</p>
<p>Ask your doctor or pharmacist before starting any daily supplement if you are pregnant, breastfeeding, under 18, have a medical condition or take regular medicines.</p>
''',
 "faq": [
  ("What are the best daily supplements to take?", "The ones that fill a real gap. For many Indian adults that means vitamin D, vitamin B12 for vegetarians and older adults, and folic acid for women who could become pregnant. Iron and calcium should be taken only if your diet or a blood test shows a need."),
  ("Is it OK to take supplements every day?", "Yes, if total intake from all products stays below upper limits, such as 4,000 IU of vitamin D, 40 mg of zinc and 45 mg of iron a day. Check with your doctor if you take regular medicines."),
  ("Should I take a multivitamin daily?", "It can fill gaps, but for healthy adults the evidence that multivitamins prevent heart disease or cancer is insufficient. Focus on the nutrients your diet lacks and avoid doubling up across products."),
  ("Which supplements should vegetarians take daily?", "Vitamin B12 is the most important, because it occurs naturally only in animal foods. Vegetarians may also need to watch iron, zinc and omega-3 (algal oil is a plant-based DHA source)."),
 ],
 "sources": [S_NIN, S_MVMS, S_D, S_B12, S_CDC_FA, S_FE, S_CA, S_OM, S_ZN],
},
# ---------------------------------------------------------------- BEST TIME TO TAKE VITAMIN D3 AND B12
{
 "path": SCI + "best-time-to-take-vitamin-d3-and-b12/", "crumb": "Best Time to Take D3 and B12", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-23", "about": "Timing of vitamin D3 and vitamin B12 supplements",
 "blurb": "When to take vitamin D3 and B12, whether they can go together, food and empty-stomach rules, morning vs night, and the medicines that affect them.",
 "title": "Best Time to Take Vitamin D3 and B12 (and Can You Combine?)",
 "description": "The best time to take vitamin D3 and B12: D3 with a meal that has some fat, B12 any time. Can you take them together, morning vs night, and interactions.",
 "h1": "Best time to take vitamin D3 and B12, and can you take them together?",
 "answer": "Take <strong>vitamin D3</strong> with a meal that contains some fat, because fat helps absorption; for most people that is breakfast or their main meal. <strong>Vitamin B12</strong> can be taken any time, with or without food. You can take vitamin D3 and B12 together: the NIH lists no interaction, so one dose after breakfast works well.",
 "facts": [("Vitamin D3", "With a meal containing fat"), ("Vitamin B12", "Any time, food optional"), ("Together?", "Yes"), ("Indian RDA", "D 600 IU · B12 2.2 mcg")],
 "body": f'''
<p>Vitamin D3 and B12 are two of the supplements Indian adults are most often advised to take, and they are commonly prescribed together. Their timing rules are different, though: one depends on food, the other does not. This guide explains both, using the NIH Office of Dietary Supplements (ODS), the ICMR-National Institute of Nutrition (ICMR-NIN) and published research.</p>
<h2>Vitamin D3 and B12 timing at a glance</h2>
<div class="tw"><table><thead><tr><th></th><th>{link("d3","Vitamin D3")}</th><th>{link("b12","Vitamin B12")}</th></tr></thead><tbody>
<tr><td>Type</td><td>Fat-soluble</td><td>Water-soluble</td></tr>
<tr><td>Best time</td><td>With a meal that contains fat</td><td>Any time that suits your routine</td></tr>
<tr><td>Needs food?</td><td>Yes, absorption is better with fat</td><td>No; supplement B12 is already in free form</td></tr>
<tr><td>Adult requirement (ICMR-NIN 2020)</td><td>600 IU/day</td><td>2.2 mcg/day</td></tr>
<tr><td>Upper limit</td><td>4,000 IU/day</td><td>None set</td></tr>
<tr><td>Medicines to note</td><td>Statins, orlistat, steroids, thiazide diuretics</td><td>Metformin, acid-reducing medicines</td></tr>
</tbody></table></div>
<h2>Best time to take vitamin D3: with your meal, not on an empty stomach</h2>
<p>Vitamin D is fat-soluble. The NIH states that the presence of fat in the gut enhances vitamin D absorption, although some is absorbed without it. So the rule is about the meal, not the clock: take vitamin D3 with breakfast, lunch or dinner, as long as the meal contains some fat (milk, curd, eggs, nuts, ghee or oil in cooking).</p>
<p>One often-quoted study supports taking it with your largest meal. In 2010, Mulligan and Licata asked 17 patients at a US bone clinic, who were not responding to vitamin D treatment, to take their usual dose with the largest meal of the day. After 2–3 months their blood vitamin D levels were on average about 50% higher. It was a small study without a control group, so treat it as a useful hint rather than proof, but it fits the fat-absorption mechanism.</p>
<p>In practice, the best meal is the one you eat every day. For many people that is breakfast, which makes the dose easy to remember.</p>
<h2>Best time to take vitamin B12: whenever you will remember it</h2>
<p>B12 in food is bound to protein and needs stomach acid to release it. The NIH explains that B12 in supplements is already in free form, so it does not need that step, which means you can take a B12 supplement with or without food. The NIH fact sheet does not recommend any time of day.</p>
<p>The morning is popular simply because it is easy to build into a routine. Large oral doses are standard because absorption through the normal route is limited: the NIH says only about 2% of a 500 mcg dose and 1.3% of a 1,000 mcg dose is absorbed, since the intrinsic factor pathway is saturated at about 1–2 mcg. No upper limit has been set. The NIH also states there is no evidence that absorption differs between supplement forms such as methylcobalamin and cyanocobalamin.</p>
<h2>Can you take vitamin D3 and B12 together?</h2>
<p>Yes. The NIH fact sheets for vitamin D and vitamin B12 list no interaction between them, and they are absorbed by different routes. Taking them together after breakfast covers both rules: the meal helps vitamin D, and B12 does not mind either way. Combining them also means one habit instead of two, which matters more for results than the exact hour.</p>
<h2>Morning or night?</h2>
<p>For both vitamins, the evidence we found is about food, not time of day. If your main meal is dinner, taking vitamin D3 then is fine. The one practical reason to prefer the morning is consistency: a breakfast routine is easier to keep than a late-night one.</p>
<h2>Who needs to be careful</h2>
<ul>
<li><strong>Vitamin D:</strong> keep total intake under 4,000 IU a day unless a doctor prescribes more. Too much raises blood calcium, which can cause nausea, vomiting, muscle weakness and kidney stones. Orlistat, statins, steroids and thiazide diuretics interact with vitamin D. If you were prescribed a weekly high-dose sachet, follow your doctor's schedule.</li>
<li><strong>Vitamin K2 with D3:</strong> no upper limit is set for vitamin K, but it can interact seriously with warfarin. Anyone on warfarin should not start K2 without their doctor.</li>
<li><strong>Vitamin B12:</strong> metformin and proton pump inhibitors can lower B12 levels. Vegetarians and older adults are at higher risk of low B12, because natural sources are animal foods and absorption from food falls with age.</li>
</ul>
<p>If you think you may be low in either vitamin, ask your doctor for a blood test rather than guessing a dose.</p>
<h2>How the Super Routine Day Pack fits</h2>
<p>The <a href="/day-pack/">Super Routine Day Pack</a> puts vitamin D3 and B12 in one sachet, taken after breakfast:</p>
{cards(DAY)}
<p>It contains 600 IU of vitamin D3 with K2, matching the ICMR-NIN adult requirement and far below the 4,000 IU limit, and 1 mg of B12 as methylcobalamin, which allows for low oral absorption. Breakfast provides the meal vitamin D needs, and zinc is taken after food to limit nausea. For the other morning nutrients and what to space apart, see the <a href="/science/best-supplements-to-take-in-the-morning/">best supplements to take in the morning</a>. Price and sachet questions are answered in the <a href="/faq/">Super Routine FAQ</a>.</p>
''',
 "faq": [
  ("Can I take vitamin D3 and B12 together?", "Yes. The NIH lists no interaction between them. Take them together after a meal that contains some fat, which helps vitamin D absorption; B12 absorbs with or without food."),
  ("Should vitamin B12 be taken on an empty stomach?", "It does not need to be. B12 in supplements is already in free form, so it does not depend on stomach acid to be released from food. Take it whenever you will remember it."),
  ("Is it better to take vitamin D in the morning or at night?", "Absorption depends on fat in the meal, not on the time. Take it with whichever meal you eat most consistently; for many people that is breakfast."),
  ("Should I take vitamin D3 with K2?", "Many products pair them. Vitamin K has no upper limit, but it interacts with warfarin, so anyone on warfarin should speak to their doctor first."),
 ],
 "sources": [S_D, S_MULLIGAN, S_B12, S_K, S_NIN],
},
# ---------------------------------------------------------------- MELATONIN AND MAGNESIUM TOGETHER
{
 "path": SCI + "melatonin-and-magnesium-together/", "crumb": "Melatonin and Magnesium Together", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-23", "about": "Taking melatonin and magnesium together for sleep",
 "blurb": "Is it safe to take melatonin and magnesium together, what the one combined trial found, how they differ, doses, timing and who should avoid the pair.",
 "title": "Melatonin and Magnesium Together for Sleep: Safety & Timing",
 "description": "Can you take melatonin and magnesium together? How they differ, what the evidence shows for sleep, safe doses, best timing and who should avoid them.",
 "h1": "Melatonin and magnesium together for sleep: is it safe, and does it help?",
 "answer": "Yes, most healthy adults can take <strong>melatonin and magnesium together</strong>: the NIH fact sheets list no interaction between them, and they work differently. Melatonin signals night to your body clock; magnesium supports normal nerve and muscle function. Keep supplemental magnesium under 350 mg a day, take melatonin 30–60 minutes before bed, and do not drive afterwards.",
 "facts": [("Interaction between them", "None listed by NIH"), ("Magnesium limit (supplements)", "350 mg/day"), ("Melatonin timing", "30–60 min before bed"), ("After taking", "No driving for 5 hours")],
 "body": f'''
<p>Melatonin and magnesium are two of the most common evening supplements, and many sleep products combine them. This guide explains what each one does, what the research on the pair shows (less than marketing suggests), and how to take them safely. It draws on the NIH National Center for Complementary and Integrative Health (NCCIH), the NIH Office of Dietary Supplements (ODS), Mayo Clinic and published trials.</p>
<h2>Melatonin vs magnesium: how they differ</h2>
<div class="tw"><table><thead><tr><th></th><th>{link("mel","Melatonin")}</th><th>{link("mg","Magnesium")}</th></tr></thead><tbody>
<tr><td>What it is</td><td>A hormone the brain makes in response to darkness</td><td>An essential mineral needed by hundreds of enzymes</td></tr>
<tr><td>What it does for sleep</td><td>Signals night to the body clock; best studied for sleep timing and jet lag</td><td>Supports normal nerve and muscle function; sleep evidence is mixed</td></tr>
<tr><td>Daily limit</td><td>No official limit; long-term safety data are lacking</td><td>350 mg/day from supplements (adults)</td></tr>
<tr><td>Common side effects</td><td>Headache, dizziness, nausea, sleepiness</td><td>Diarrhoea, nausea, cramping at high doses</td></tr>
<tr><td>Main cautions</td><td>Epilepsy, blood thinners, dementia, pregnancy</td><td>Kidney disease, some antibiotics, bisphosphonates</td></tr>
</tbody></table></div>
<h2>Is it safe to take melatonin and magnesium together?</h2>
<p>For most healthy adults, yes. The NIH fact sheets on magnesium and melatonin do not list an interaction between the two, and they act on different systems. The risks of the pair are the risks of each one on its own, so the safety rules below still apply.</p>
<p>The bigger risk is doubling up. Many "sleep blends" already contain melatonin, and some antacids and laxatives contain magnesium. Check every label so you are not taking two melatonin products, and count all supplemental magnesium towards the 350 mg limit. See <a href="/science/supplements-not-to-take-together/">supplements not to take together</a>.</p>
<h2>What the research shows for sleep</h2>
<h3>Melatonin</h3>
<p>The NCCIH says there is <strong>not enough strong evidence</strong> to recommend melatonin for chronic insomnia. It is better supported for sleep timing: in people with delayed sleep-wake phase disorder, a 2016 review found melatonin shortened the time to fall asleep by about 22 minutes compared with placebo. Reviews also found it may reduce jet lag symptoms after eastward flights. Short-term use appears safe for most people; long-term safety is not known.</p>
<h3>Magnesium</h3>
<p>The evidence for magnesium alone is weaker. A 2026 systematic review of 12 randomised trials found inconsistent results and rated the certainty of evidence low to very low. Its conclusion: current evidence does not support oral magnesium as a routine treatment for insomnia, though some adults may notice modest benefits. The American Cancer Society likewise describes the results as mixed, and notes that magnesium glycinate is a common choice because it is easily absorbed and gentle on the stomach.</p>
<h3>Melatonin and magnesium together</h3>
<p>We found one placebo-controlled trial of the combination. In 2011, Rondanelli and colleagues gave 43 long-term care residents in Italy (average age about 78) with primary insomnia either a supplement of <strong>5 mg melatonin, 225 mg magnesium and 11.25 mg zinc</strong>, or placebo, one hour before bed for 8 weeks. The supplement group had better sleep quality scores and longer total sleep time.</p>
<p>The limits matter. It was a small study in older adults in care, the supplement also contained zinc, and the design cannot show how much each ingredient contributed. It suggests the combination is reasonable to study further; it does not prove that the pair works better than melatonin alone for younger adults.</p>
<h2>How to take melatonin and magnesium together</h2>
<ul>
<li><strong>Magnesium:</strong> take it with dinner or in the evening. A meal reduces stomach upset. Glycinate and other chelated forms are less likely to loosen stools than oxide.</li>
<li><strong>Melatonin:</strong> take it 30–60 minutes before your planned bedtime. The Rondanelli trial used one hour before bed.</li>
<li><strong>Keep the dose modest.</strong> Mayo Clinic notes that over-the-counter products vary widely in how much melatonin they contain; the NCCIH reports that a 2017 study found most of 31 products did not match their label. Choose a product that states an exact dose.</li>
<li><strong>Do not drive or use machinery within five hours</strong> of taking melatonin (Mayo Clinic).</li>
<li>Use both alongside good sleep habits: a regular wake time, a dark room and less screen time late at night.</li>
</ul>
<h2>Who should not take melatonin and magnesium together</h2>
<ul>
<li><strong>Pregnant or breastfeeding women:</strong> melatonin has not been well studied in pregnancy or breastfeeding.</li>
<li><strong>People with epilepsy or taking blood thinners:</strong> the NCCIH says they need medical supervision to take melatonin.</li>
<li><strong>People with dementia:</strong> the American Academy of Sleep Medicine recommends against melatonin for them.</li>
<li><strong>People taking</strong> diabetes, blood pressure, seizure or immunosuppressant medicines, or birth control pills: Mayo Clinic lists these as possible melatonin interactions.</li>
<li><strong>People with kidney disease:</strong> the risk of magnesium build-up is higher when the kidneys clear it less well.</li>
<li><strong>Antibiotics and bone medicines:</strong> take tetracyclines or quinolones (such as doxycycline or ciprofloxacin) at least 2 hours before or 4–6 hours after magnesium, and keep bisphosphonates such as alendronate 2 hours apart from it.</li>
</ul>
<p>Persistent trouble sleeping deserves a doctor's visit. Supplements are not a substitute for diagnosing the cause.</p>
<h2>How the Super Routine Night Pack fits</h2>
<p>The <a href="/night-pack/">Super Routine Night Pack</a> puts melatonin and magnesium in one evening sachet, with two other nutrients:</p>
{cards(NIGHT)}
<p>The magnesium glycinate provides <strong>140 mg of elemental magnesium</strong>, well under the 350 mg supplemental limit, and the melatonin dose is 3 mg. The sachet also contains {link("ash","ashwagandha")}, which the NIH notes can cause drowsiness and may interact with sedatives, thyroid, diabetes and blood pressure medicines, so the safety list above applies to it too. Zinc is in the separate <a href="/day-pack/">Day Pack</a>, taken after breakfast, so the minerals are not taken together (see <a href="/science/zinc-and-magnesium-together/">zinc and magnesium together</a>). Do not add another melatonin product. For other evening options, read our guide to the <a href="/science/best-supplements-for-night/">best supplements to take at night</a>, and see the <a href="/faq/">Super Routine FAQ</a> for price and sachet details.</p>
''',
 "faq": [
  ("Can I take magnesium and melatonin together every night?", "Many adults do, and the NIH lists no interaction between them. Melatonin appears safe short term, but long-term safety is not known, so if you need help sleeping for more than a few weeks, see a doctor."),
  ("Which is better for sleep, melatonin or magnesium?", "They do different things. Melatonin has better evidence for sleep timing and jet lag; evidence for magnesium is mixed and of low certainty. Neither is recommended as a routine treatment for chronic insomnia."),
  ("When should I take magnesium and melatonin?", "Take magnesium with dinner or in the evening, and melatonin 30 to 60 minutes before bed. Do not drive or use machinery within five hours of melatonin."),
  ("Can I take magnesium glycinate, melatonin and ashwagandha together?", "They are often combined in the evening, but ashwagandha and melatonin can both cause drowsiness. Avoid alcohol and sedatives with them, and ask your doctor first if you take any regular medicine or are pregnant."),
 ],
 "sources": [S_MEL, S_MAYO_MEL, S_MG, S_ACS_MG, S_LOPRESTI, S_RONDANELLI, S_ASH],
},
# ---------------------------------------------------------------- BEST SUPPLEMENTS IN THE MORNING
{
 "path": SCI + "best-supplements-to-take-in-the-morning/", "crumb": "Best Supplements for the Morning", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-23", "about": "Supplements taken in the morning",
 "blurb": "Vitamin D, B12, iron, zinc, calcium and a multivitamin: which suit breakfast, which need spacing from tea, thyroid tablets or each other, and what to leave for the evening.",
 "title": "Best Supplements to Take in the Morning: Timing Guide",
 "description": "The best supplements to take in the morning: vitamin D with breakfast, B12, zinc, iron and calcium. Indian RDAs, spacing rules and what to keep for night.",
 "h1": "Best supplements to take in the morning: an honest timing guide",
 "answer": "The best supplements for the day are the ones you actually need, taken with breakfast: <strong>vitamin D</strong> (fat in the meal helps absorption), <strong>vitamin B12</strong> (important for vegetarians and older adults), and <strong>zinc</strong> or <strong>iron</strong> if your diet or doctor calls for them, with food to limit nausea. Keep iron apart from calcium, and leave melatonin for bedtime.",
 "facts": [("Vitamin D RDA (India)", "600 IU/day"), ("B12 RDA (India)", "2.2 mcg/day"), ("Take with food", "D, K, zinc, iron, calcium carbonate"), ("Not in the morning", "Melatonin")],
 "body": f'''
<p>Most lists of the "best supplements to take in the morning" are shopping lists. This guide asks which nutrients commonly fall short in Indian diets, and which of those are best taken with breakfast. The answers come from the ICMR-National Institute of Nutrition (ICMR-NIN) and the NIH Office of Dietary Supplements (ODS). Food comes first; a supplement only fills a gap.</p>
<h2>Best supplements for the day at a glance</h2>
<div class="tw"><table><thead><tr><th>Supplement</th><th>Why the morning works</th><th>Indian adult RDA (ICMR-NIN 2020)</th><th>Main caution</th></tr></thead><tbody>
<tr><td>{link("d3","Vitamin D3")}</td><td>Fat-soluble; fat in the meal enhances absorption</td><td>600 IU</td><td>Upper limit 4,000 IU/day; statins, orlistat</td></tr>
<tr><td>Vitamin K2</td><td>Fat-soluble; absorbed with dietary fat</td><td>No Indian RDA listed in the brief note; US AI 90–120 mcg</td><td>Warfarin</td></tr>
<tr><td>{link("b12","Vitamin B12")}</td><td>Fits a daily routine; no meal needed</td><td>2.2 mcg</td><td>Metformin, acid-reducing medicines</td></tr>
<tr><td>{link("zn","Zinc")}</td><td>After food, to limit nausea</td><td>17 mg men, 13 mg women</td><td>Upper limit 40 mg/day; antibiotics</td></tr>
<tr><td>Iron (only if needed)</td><td>With food to reduce stomach upset</td><td>19 mg men, 29 mg women</td><td>Thyroid medicine, calcium, children's safety</td></tr>
<tr><td>Calcium</td><td>Split doses of 500 mg or less, with meals</td><td>1,000 mg</td><td>Thyroid medicine, quinolone antibiotics</td></tr>
</tbody></table></div>
<p>The RDA figures above are the totals you need from food and supplements combined, not the dose a supplement should contain.</p>
<h2>1. Vitamin D: best with a breakfast that contains some fat</h2>
<p>For the full timing rules, including whether to combine it with B12, see <a href="/science/best-time-to-take-vitamin-d3-and-b12/">the best time to take vitamin D3 and B12</a>.</p>
<p>Vitamin D needs a meal, and breakfast is the most regular one. The NIH fact sheet states that the presence of fat in the gut enhances vitamin D absorption, although some is absorbed without it. ICMR-NIN sets the adult requirement at <strong>600 IU a day</strong>, the same figure the NIH uses for adults up to 70 (800 IU over 70).</p>
<p>The NIH lists people with darker skin, those who spend little time in the sun and older adults among the groups most at risk of low vitamin D. The adult upper limit is <strong>4,000 IU a day</strong>, and too much can raise blood calcium, with nausea, weakness and kidney stones. High vitamin D intakes may also reduce the effect of atorvastatin, lovastatin and simvastatin, and orlistat can lower vitamin D absorption. If your doctor prescribed a weekly high-dose sachet, follow that plan instead.</p>
<h2>2. Vitamin K2: a natural partner for vitamin D</h2>
<p>Vitamin K is also fat-soluble and is absorbed in the small intestine with dietary fat, so it suits the same breakfast. The NIH notes that MK-7, the form found in natto, is well absorbed and has a longer half-life than vitamin K1. No upper limit has been set because of its low potential for toxicity. The one serious warning is <strong>warfarin</strong>: people taking it need a consistent vitamin K intake, so do not start K2 without your doctor's agreement.</p>
<h2>3. Vitamin B12: the vegetarian essential</h2>
<p>B12 is found naturally only in animal foods, and the NIH says vegetarians who avoid meat have a higher risk of deficiency. Older adults are also at risk, because atrophic gastritis, which reduces B12 absorption from food, affects 8% to 9% of adults aged 65 and over. Long-term use of metformin, proton pump inhibitors such as omeprazole, or H2 blockers can lower B12 levels too.</p>
<p>Time of day is not critical for B12; the morning is simply easy to remember. Absorption of large oral doses is low (about 2% at 500 mcg, says the NIH), which is why supplements contain far more than the 2.2 mcg RDA; no upper limit has been set. The NIH also states there is no evidence that absorption differs between methylcobalamin and cyanocobalamin. See our {link("b12","vitamin B12 guide")}.</p>
<h2>4. Zinc: after breakfast, never on an empty stomach</h2>
<p>Zinc can cause nausea, which is why most people take it after a meal. Absorption from food varies widely, from about 5% to over 50%, depending on phytates, compounds in whole grains and legumes that bind zinc. The NIH notes that vegetarians usually have lower zinc intakes and levels, relevant to many Indian diets built on dal, roti and rice. The NIH suggests soaking beans, grains and seeds before cooking and eating fermented foods, such as idli and dosa batter, to improve zinc absorption.</p>
<p>Keep total zinc under <strong>40 mg a day</strong>; 50 mg or more for weeks can lower copper levels. Take quinolone or tetracycline antibiotics at least 2 hours before or 4–6 hours after zinc, and keep iron tablets of 25 mg or more away from it. More in our {link("zn","zinc picolinate guide")}.</p>
<h2>5. Iron: only if you need it, and timed carefully</h2>
<p>Take iron only if a doctor or blood test says you need it. The NIH says taking iron with food can reduce side effects such as nausea and constipation, which are more likely at 45 mg a day or more. Vitamin C enhances absorption of plant (non-heme) iron, while phytates and some plant polyphenols reduce it.</p>
<ul>
<li>Do not take iron within <strong>4 hours of levothyroxine</strong> (thyroid medicine), which many people take first thing in the morning.</li>
<li>Take calcium and iron at different times of day.</li>
<li>Keep iron supplements locked away from children: accidental iron overdose is a leading cause of fatal poisoning in children under 6.</li>
</ul>
<h2>6. Calcium: split it, and match the form to the meal</h2>
<p>Calcium absorbs best in doses of <strong>500 mg or less</strong>, so a 1,000 mg daily target is better split between breakfast and dinner. Calcium carbonate should be taken with a meal; calcium citrate can be taken with or without food. Levothyroxine should not be taken within 4 hours of calcium carbonate, and quinolone antibiotics need 2 hours either side.</p>
<h2>What about a multivitamin, omega-3 and ashwagandha?</h2>
<ul>
<li><strong>Multivitamin:</strong> many contain fat-soluble vitamins and minerals, so breakfast is a sensible time. Check that it does not double up on vitamin D, zinc or iron you already take.</li>
<li><strong>{link("ash","Ashwagandha")}:</strong> drowsiness is a reported side effect, which is one reason many people take it in the evening. It should be avoided in pregnancy and may interact with thyroid, diabetes, blood pressure and sedative medicines.</li>
</ul>
<h2>What not to take in the morning</h2>
<p><strong>Melatonin.</strong> It signals night to your body clock, can cause daytime drowsiness, and Mayo Clinic advises not driving or using machinery within five hours of taking it. It belongs at bedtime; see our guide to the <a href="/science/best-supplements-for-night/">best supplements to take at night</a>. Magnesium can be taken at any time, but many people keep it for the evening, and keeping it apart from zinc removes any question of competition (see <a href="/science/zinc-and-magnesium-together/">zinc and magnesium together</a>).</p>
<h2>How the Super Routine Day Pack fits</h2>
<p>We built the <a href="/day-pack/">Super Routine Day Pack</a> around the morning nutrients above that most adults can take without a prescription, in one sachet after breakfast:</p>
{cards(DAY)}
<p>In numbers: 600 IU of vitamin D3 matches the ICMR-NIN requirement, 12 mg of zinc is well under the 40 mg limit, and 1 mg of B12 allows for low oral absorption. There is <strong>no iron or calcium</strong>, because not everyone needs them and both interact with other nutrients and medicines; if you take them, space them as described above. Shilajit is a traditional Ayurvedic ingredient whose effects are not well defined, so we include a modest 250 mg of purified resin and make no promises about it. Evening nutrients, including melatonin, are in the separate <a href="/night-pack/">Night Pack</a>. Questions about price and sachets are answered in the <a href="/faq/">Super Routine FAQ</a>.</p>
<p>Ask your doctor or pharmacist before starting if you are pregnant, breastfeeding, under 18, take warfarin, thyroid medicine, statins, metformin or antibiotics, or have a kidney, liver or prostate condition.</p>
''',
 "faq": [
  ("Which vitamins should I take in the morning?", "Vitamin D and K2 are best with breakfast because fat in the meal helps absorption. B12, zinc and, if prescribed, iron also suit the morning, with food to limit nausea. Melatonin should be kept for bedtime."),
  ("Should I take vitamin D in the morning or at night?", "Absorption depends on having some fat in the meal, not on the clock. Most people take it with breakfast because it is the most regular meal; taking it with dinner also works."),
  ("Should I take iron in the morning?", "Only if you need iron. Taking it with food can reduce nausea and constipation, but keep it at least 4 hours from levothyroxine and take calcium at a different time of day."),
  ("Can I take all my morning supplements together?", "Most can, but iron and calcium are better taken at different times of day, iron of 25 mg or more should be kept away from zinc, and thyroid medicine needs a 4-hour gap from iron and calcium carbonate."),
 ],
 "sources": [S_NIN, S_D, S_K, S_B12, S_ZN, S_FE, S_CA, S_OM, S_ASH, S_MAYO_MEL, S_SHIL_W],
},
# ---------------------------------------------------------------- SUPER ROUTINE VS SEPARATE
{
 "path": SCI + "super-routine-vs-separate-supplements/", "crumb": "Super Routine vs Separate Supplements", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-23", "about": "Super Routine supplements compared with separate single-nutrient supplements",
 "blurb": "Super Routine price per day, what 8 separate bottles involve, how to compare doses on a label, and when separate supplements are the better choice.",
 "title": "Super Routine vs 8 Separate Supplements: Cost, Doses, Timing",
 "description": "Super Routine price vs buying 8 separate supplements: ₹40 a day for 2 sachets, how to work out your own cost per day, dose and form checks, and timing.",
 "h1": "Super Routine vs buying 8 separate supplements: cost, doses and timing",
 "answer": "The founding <strong>Super Routine price is ₹1,200 a month</strong>, or <strong>₹40 a day</strong> for two sachets and eight nutrients (₹5 per nutrient). Eight separate supplements cost less only if they average under ₹5 per daily serving, and you must match doses, forms and timing yourself. Separate products win if you need just one or two.",
 "facts": [("Super Routine price", "₹1,200/month (founding)"), ("Per day", "₹40 for 2 sachets"), ("Per nutrient", "₹5/day"), ("Sachets", "30 Day + 30 Night")],
 "body": f'''
<p>A fair question before joining any supplement subscription: could I just buy the ingredients separately? This page compares the two routes on cost, doses, forms and timing. We have not listed other brands' prices, because Indian supplement prices change weekly and vary by pack size and discount. Instead you will find a simple method to work out your own number with the products you are considering.</p>
<h2>What is in the Super Routine sachets</h2>
<div class="tw"><table><thead><tr><th>Sachet</th><th>Nutrient and form</th><th>Dose</th><th>What to check on a separate product</th></tr></thead><tbody>
<tr><td rowspan="4"><a href="/day-pack/">Day sachet</a><br>after breakfast</td><td>{link("d3","Vitamin D3 + K2")}</td><td>600 IU D3 + K2</td><td>IU per tablet; weekly high-dose sachets are a different regimen</td></tr>
<tr><td>{link("b12","Vitamin B12, methylcobalamin")}</td><td>1 mg</td><td>Form and mcg per tablet</td></tr>
<tr><td>{link("zn","Zinc picolinate")}</td><td>12 mg elemental</td><td>Elemental zinc, not compound weight</td></tr>
<tr><td>{link("shil","Purified Himalayan shilajit")}</td><td>250 mg</td><td>Purification and heavy-metal testing</td></tr>
<tr><td rowspan="4"><a href="/night-pack/">Night sachet</a><br>after dinner</td><td>{link("mg","Magnesium glycinate")}</td><td>1000 mg (140 mg elemental)</td><td>Elemental magnesium per serving</td></tr>
<tr><td>{link("ash","Ashwagandha KSM-66")}</td><td>300 mg</td><td>Root extract, named extract, mg per capsule</td></tr>
<tr><td>{link("om","Omega-3, rTG")}</td><td>750 mg</td><td>Form (rTG, TG or ethyl ester) and EPA + DHA</td></tr>
<tr><td>{link("mel","Melatonin")}</td><td>3 mg</td><td>Exact mg; avoid stacking two products</td></tr>
</tbody></table></div>
<h2>Super Routine price per day</h2>
<p>The founding Super Routine price is ₹1,200 a month for 30 Day and 30 Night sachets. That is:</p>
<ul>
<li><strong>₹40 a day</strong> for both sachets (₹1,200 ÷ 30)</li>
<li><strong>₹20 per sachet</strong></li>
<li><strong>₹5 per nutrient per day</strong> (₹40 ÷ 8)</li>
</ul>
<p>Super Routine is in pre-launch. The founding price applies to people on the founding list, which 255 people have joined so far. More detail is on the <a href="/faq/">Super Routine FAQ</a>.</p>
<h2>How to work out the cost of 8 separate supplements</h2>
<p>For each product you are considering, take the price you would actually pay and divide by the number of days it lasts at the dose you want:</p>
<div class="tw"><table><thead><tr><th>Step</th><th>Calculation</th></tr></thead><tbody>
<tr><td>1. Servings per pack</td><td>Tablets or capsules in the pack ÷ tablets you need per day</td></tr>
<tr><td>2. Cost per day</td><td>Pack price ÷ days from step 1</td></tr>
<tr><td>3. Total</td><td>Add the cost per day of all eight products</td></tr>
<tr><td>4. Monthly</td><td>Total per day × 30</td></tr>
<tr><td>5. Compare</td><td>Against ₹40 a day (₹1,200 a month)</td></tr>
</tbody></table></div>
<p>Two adjustments make the comparison honest. First, if a product's dose is double what you want, you might split it, which halves its cost per day; if it is half, you need two, which doubles it. Second, count the leftovers: buying eight packs at once means a large upfront spend, and packs of different sizes run out at different times.</p>
<h2>Doses: reading labels the right way</h2>
<p>Matching doses across eight bottles is harder than it looks, mainly because of minerals. A mineral compound is only partly the mineral itself, so a label that says "magnesium glycinate 1000 mg" is the whole compound; the elemental magnesium is about 140 mg. Always compare elemental amounts.</p>
<p>Check the totals against the upper limits too, especially if you already take a multivitamin:</p>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>Adult upper limit (NIH)</th><th>Super Routine</th></tr></thead><tbody>
<tr><td>Vitamin D</td><td>4,000 IU/day</td><td>600 IU</td></tr>
<tr><td>Zinc</td><td>40 mg/day</td><td>12 mg</td></tr>
<tr><td>Magnesium (supplements only)</td><td>350 mg/day</td><td>140 mg elemental</td></tr>
<tr><td>Vitamin B12 and vitamin K</td><td>No upper limit set</td><td>1 mg B12; K2 included</td></tr>
</tbody></table></div>
<h2>Forms: where separate products differ most</h2>
<ul>
<li><strong>Omega-3:</strong> the NIH says re-esterified triglycerides (rTG), natural triglycerides and free fatty acids have somewhat higher bioavailability than ethyl esters, although all forms raise blood EPA and DHA.</li>
<li><strong>Magnesium:</strong> forms that dissolve well in liquid are absorbed more completely, and oxide is among the forms most linked to diarrhoea. Glycinate is gentle on the stomach.</li>
<li><strong>Vitamin B12:</strong> to be fair, the NIH says there is no evidence that absorption differs by form. We use methylcobalamin, one of the active forms, but cyanocobalamin works too.</li>
<li><strong>Ashwagandha:</strong> the trials in the NIH summary used specific root extracts such as KSM-66 at 250–600 mg a day; a generic "ashwagandha powder" may not match.</li>
</ul>
<h2>Timing: two sachets vs eight bottles</h2>
<p>The other cost of separate supplements is organisation. Some nutrients suit the morning and some the evening: vitamin D and K are fat-soluble and absorb with a meal, melatonin belongs at bedtime, and very high zinc intakes can reduce magnesium absorption, which is one reason we keep zinc and magnesium in different sachets. With eight bottles you build that schedule yourself; with Super Routine it is one sachet after breakfast and one after dinner. Read <a href="/science/super-routine-day-and-night-supplements/">how the Super Routine day and night sachets work</a> for the full reasoning.</p>
<h2>When separate supplements are the better choice</h2>
<ul>
<li><strong>You need only one or two nutrients.</strong> If a blood test shows only low vitamin D or B12, a single product is cheaper and simpler.</li>
<li><strong>Your doctor prescribed a different dose,</strong> such as a weekly high-dose vitamin D sachet or iron.</li>
<li><strong>You cannot take one of our ingredients,</strong> for example melatonin because of epilepsy or blood thinners, ashwagandha because of pregnancy or a thyroid condition, or vitamin K because you take warfarin.</li>
<li><strong>You are vegetarian and want no fish oil.</strong> Our omega-3 is from fish; algal oil is the vegetarian alternative.</li>
</ul>
<p>If none of these apply and you would otherwise buy most of the eight, the two-sachet routine is usually simpler, and the price comparison above tells you whether it is cheaper for you. Compare also our guide to <a href="/science/supplements-not-to-take-together/">supplements not to take together</a>, and our honest guide to the <a href="/science/best-daily-supplements-india/">best daily supplements in India</a> if you are still deciding which nutrients you need.</p>
''',
 "faq": [
  ("How much does Super Routine cost?", "The founding Super Routine price is ₹1,200 a month for 30 Day and 30 Night sachets, which is ₹40 a day. Super Routine is in pre-launch; join the founding list on superroutine.in for that price."),
  ("Is it cheaper to buy supplements separately?", "Only if your average cost per daily serving across the eight products is below ₹5, or if you need just one or two of them. Work it out from the pack price and servings of the products you would buy."),
  ("How many Super Routine sachets do I take a day?", "Two: one Day sachet after breakfast and one Night sachet after dinner or 30–60 minutes before bed."),
  ("Can I take Super Routine sachets with my multivitamin?", "Check your multivitamin's vitamin D, zinc and magnesium so the totals stay under the upper limits, and do not add another melatonin product. Ask your doctor if you take any regular medicine."),
 ],
 "sources": [S_ZN, S_MG, S_D, S_K, S_B12, S_OM, S_ASH],
},
# ---------------------------------------------------------------- SUPER ROUTINE DAY AND NIGHT
{
 "path": SCI + "super-routine-day-and-night-supplements/", "crumb": "Super Routine Day and Night", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-23", "about": "Super Routine day and night supplements",
 "blurb": "Why the Day sachet goes after breakfast and the Night sachet after dinner: fat-soluble vitamins, melatonin timing, zinc and magnesium apart, and who should not take them.",
 "title": "Super Routine Day and Night Supplements: How 2 Sachets Work",
 "description": "How Super Routine day and night supplements work: what is in each sachet, why some nutrients suit morning and others evening, a daily schedule, safety.",
 "h1": "Super Routine day and night supplements: how the two sachets work",
 "answer": "<strong>Super Routine</strong> splits eight nutrients into two sachets by timing. The <strong>Day sachet</strong> (vitamin D3 + K2, B12, zinc, shilajit) is taken after breakfast, because vitamins D and K absorb best with a meal. The <strong>Night sachet</strong> (magnesium glycinate, ashwagandha, omega-3, melatonin) is taken after dinner, because melatonin belongs at bedtime. Splitting also keeps zinc and magnesium apart.",
 "facts": [("Day sachet", "After breakfast"), ("Night sachet", "After dinner / 30–60 min before bed"), ("Nutrients", "4 + 4"), ("Price", "₹1,200/month (founding)")],
 "body": f'''
<p>"Day and night supplements" simply means splitting a supplement routine by time of day, because a few nutrients work better, or are safer, at a particular time. Most of the evidence is about practical things: taking fat-soluble vitamins with a meal, keeping a sleep hormone away from the morning commute, and spacing nutrients that can compete. This page explains how the Super Routine day and night sachets apply those rules, and where timing matters less than marketing suggests.</p>
<h2>What is in the Super Routine day and night sachets</h2>
<div class="tw"><table><thead><tr><th>Sachet</th><th>Nutrient</th><th>Dose</th><th>Why that time</th></tr></thead><tbody>
<tr><td rowspan="4"><a href="/day-pack/">Day</a></td><td>{link("d3","Vitamin D3 + K2")}</td><td>600 IU + K2</td><td>Fat-soluble; absorbs with breakfast</td></tr>
<tr><td>{link("b12","Vitamin B12")}</td><td>1 mg methylcobalamin</td><td>Fits the morning routine</td></tr>
<tr><td>{link("zn","Zinc picolinate")}</td><td>12 mg</td><td>After food to limit nausea; apart from magnesium</td></tr>
<tr><td>{link("shil","Himalayan shilajit")}</td><td>250 mg purified</td><td>Kept with the morning routine</td></tr>
<tr><td rowspan="4"><a href="/night-pack/">Night</a></td><td>{link("mg","Magnesium glycinate")}</td><td>1000 mg (140 mg elemental)</td><td>Wind-down routine; apart from zinc</td></tr>
<tr><td>{link("ash","Ashwagandha KSM-66")}</td><td>300 mg</td><td>Studied for sleep; drowsiness is a side effect</td></tr>
<tr><td>{link("om","Omega-3 (rTG)")}</td><td>750 mg</td><td>Any time; taken with dinner</td></tr>
<tr><td>{link("mel","Melatonin")}</td><td>3 mg</td><td>Signals night to the body clock</td></tr>
</tbody></table></div>
<h2>Why the Day sachet goes after breakfast</h2>
<p><strong>Vitamins D and K need a meal.</strong> According to the NIH Office of Dietary Supplements, the presence of fat in the gut enhances vitamin D absorption, and vitamin K is absorbed in the small intestine along with dietary fat. Breakfast is the most regular meal for most people, which makes the routine easy to keep. Our 600 IU of vitamin D3 matches the ICMR-NIN adult requirement for Indians and is well below the 4,000 IU upper limit.</p>
<p><strong>Zinc is easier on a full stomach.</strong> Nausea is a known effect of too much zinc, and many people find even normal doses unsettling on an empty stomach. Our 12 mg is under a third of the 40 mg upper limit.</p>
<p><strong>B12 has no best time,</strong> but it is part of daily energy metabolism and sits naturally with the morning routine. The NIH notes that absorption of large oral doses is low (about 2% at 500 mcg), which is why supplements usually contain far more than the 2.2 mcg daily requirement, and no upper limit has been set.</p>
<h2>Why the Night sachet goes after dinner</h2>
<p><strong>Melatonin only makes sense at night.</strong> It is the hormone that tells the body clock it is night. Mayo Clinic lists daytime drowsiness among its common side effects and advises not driving or using machinery within five hours of a dose, which rules out the morning entirely.</p>
<p><strong>Ashwagandha fits the evening.</strong> The NIH summarises a 2021 meta-analysis of five studies (372 adults) that found a small but significant benefit for sleep at 250–600 mg a day over 6–12 weeks, with larger effects at 600 mg. Drowsiness is one of its reported side effects. Our 300 mg is within that studied range.</p>
<p><strong>Magnesium and omega-3 are flexible.</strong> The NIH does not tie magnesium absorption to time of day, and omega-3 can be taken whenever suits you. We put them in the Night sachet because the evening meal is a natural fit and it keeps magnesium away from the morning zinc.</p>
<h2>Why zinc and magnesium are in different sachets</h2>
<p>To be accurate: at normal doses most people can take zinc and magnesium together. The interaction the NIH describes involves very high zinc intakes of about 142 mg a day, far above our 12 mg. We split them anyway because minerals are absorbed in the same part of the gut, and putting them in different sachets removes the question completely. The full explanation is in <a href="/science/zinc-and-magnesium-together/">can you take zinc and magnesium together?</a></p>
<h2>A simple daily schedule</h2>
<div class="tw"><table><thead><tr><th>Time</th><th>What to do</th></tr></thead><tbody>
<tr><td>Breakfast (for example 8 am)</td><td>One Day sachet with water, with or after food</td></tr>
<tr><td>During the day</td><td>Keep iron, calcium, thyroid medicine and antibiotics spaced as your doctor advises</td></tr>
<tr><td>Dinner (for example 8:30 pm)</td><td>One Night sachet after the meal, or 30–60 minutes before bed</td></tr>
<tr><td>After the Night sachet</td><td>No driving; no other melatonin or sleep products</td></tr>
</tbody></table></div>
<p>Do not take both sachets at the same time, and do not take more than one of each in a day. If you miss a Day sachet at breakfast, take it with your next meal that day rather than at bedtime.</p>
<h2>Who should not take Super Routine day and night supplements</h2>
<ul>
<li>Anyone pregnant or breastfeeding, or under 18.</li>
<li>People taking <strong>warfarin</strong> or other blood thinners: vitamin K changes warfarin's effect, and melatonin may interact with medicines that slow clotting.</li>
<li>People with epilepsy or taking seizure medicines, diabetes or blood pressure medicines, immunosuppressants or birth control: Mayo Clinic lists these as possible melatonin interactions.</li>
<li>People taking thyroid medicine, sedatives, or diabetes or blood pressure medicines, or with a liver or thyroid condition: ashwagandha may interact or carry risks.</li>
<li>People on <strong>statins</strong> (high vitamin D intakes may reduce the effect of some), <strong>metformin</strong> or long-term acid-reducing medicines (which lower B12), or <strong>quinolone and tetracycline antibiotics</strong> (take them at least 2 hours before or 4–6 hours after zinc or magnesium).</li>
<li>People with kidney problems (magnesium toxicity risk rises) or kidney, liver or prostate conditions (WebMD advises discussing shilajit first).</li>
</ul>
<h2>Day and night sachets vs one multivitamin</h2>
<p>A once-a-day multivitamin cannot place melatonin at bedtime or keep minerals apart, and many do not contain omega-3 or ashwagandha. On the other hand, it may contain nutrients we leave out, such as iron, calcium and folate. If you are comparing costs and doses, read <a href="/science/super-routine-vs-separate-supplements/">Super Routine vs buying 8 separate supplements</a>. For the evidence on night-time options, see the <a href="/science/best-supplements-for-night/">best supplements to take at night</a>, and for the morning, the <a href="/science/best-supplements-to-take-in-the-morning/">best supplements to take in the morning</a>. The <a href="/">Super Routine home page</a> has the founding offer, and the <a href="/faq/">FAQ</a> covers price and delivery questions.</p>
''',
 "faq": [
  ("What are day and night supplements?", "They split a supplement routine by time of day: nutrients that absorb best with a meal or support the day go in the morning, and nutrients for the evening, such as melatonin, go at night."),
  ("Can I take the Super Routine day and night sachets at the same time?", "No. The Night sachet contains melatonin, which can cause drowsiness, so it belongs after dinner. Take the Day sachet after breakfast."),
  ("What if I forget the Day sachet?", "Take it with your next meal the same day, not at bedtime, and never take two Day sachets to catch up."),
  ("Is Super Routine a multivitamin?", "No. It is two sachets with eight specific nutrients at labelled doses, split between day and night. It does not contain iron, calcium or folate."),
 ],
 "sources": [S_D, S_K, S_B12, S_ZN, S_MG, S_OM, S_ASH, S_MAYO_MEL, S_SHIL_W, S_NIN],
},
# ---------------------------------------------------------------- BEST SUPPLEMENTS FOR NIGHT
{
 "path": SCI + "best-supplements-for-night/", "crumb": "Best Supplements for Night", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-22", "about": "Supplements taken at night",
 "blurb": "Melatonin, magnesium, ashwagandha, L-theanine, valerian and more: what the evidence says, what to avoid, and which nutrients simply suit the evening.",
 "title": "Best Supplements to Take at Night: An Honest Evidence Guide",
 "description": "The best supplements to take at night, ranked by evidence: melatonin, magnesium, ashwagandha, L-theanine, valerian. Doses, safety and who should avoid them.",
 "h1": "Best supplements to take at night: an honest evidence guide",
 "answer": "The best-supported supplements to take at night are <strong>melatonin</strong> (for jet lag and a late body clock), <strong>ashwagandha</strong> (small benefits for sleep quality in trials), <strong>L-theanine</strong> and <strong>magnesium</strong> (limited but promising evidence). Valerian and chamomile have weak evidence, and kava carries a liver risk. Start with sleep habits; supplements are a support, not a fix.",
 "facts": [("Strongest evidence", "Melatonin (jet lag, late body clock)"), ("Avoid", "Kava (liver injury reports)"), ("Mg upper limit", "350 mg/day (supplements)"), ("First-line for insomnia", "CBT-I, not supplements")],
 "body": f'''
<p>Search "best supplements for night" and you will find shopping lists. This guide is different: it ranks the common night-time supplements by what the research actually shows, using the NIH's National Center for Complementary and Integrative Health (NCCIH), the NIH Office of Dietary Supplements and recent meta-analyses. Some popular options do well. Some do not. One is a safety concern.</p>
<p>A quick word first. If you have had trouble sleeping for months, the recommended first step is not a supplement. NCCIH notes that the American College of Physicians strongly recommends cognitive behavioural therapy for insomnia (CBT-I) as the initial treatment for chronic insomnia. A consistent bedtime, a dark room and fewer late screens help any supplement work better.</p>
<h2>Best supplements to take at night: the evidence at a glance</h2>
<div class="tw"><table><thead><tr><th>Supplement</th><th>What the evidence says</th><th>Typical studied dose</th><th>Main caution</th></tr></thead><tbody>
<tr><td>{link("mel","Melatonin")}</td><td>Helps jet lag and a delayed body clock; weak for chronic insomnia</td><td>Ours is 3 mg, 1 hour or less before bed</td><td>Epilepsy, blood thinners, pregnancy, dementia</td></tr>
<tr><td>{link("ash","Ashwagandha")}</td><td>Small but significant benefit for sleep in a meta-analysis</td><td>250–600 mg/day root extract, 6–12 weeks</td><td>Pregnancy, thyroid medicine, liver problems</td></tr>
<tr><td>L-theanine</td><td>Small improvements in self-reported sleep quality and sleep onset</td><td>Varies by study</td><td>Few studies on pure L-theanine</td></tr>
<tr><td>{link("mg","Magnesium")}</td><td>Very little, low-quality research; may help sleep onset in older adults</td><td>Stay under 350 mg/day from supplements</td><td>Kidney disease, some antibiotics</td></tr>
<tr><td>Valerian</td><td>Inconsistent trial results; benefit not shown</td><td>Varies</td><td>Long-term safety uncertain</td></tr>
<tr><td>Chamomile</td><td>No conclusive trial evidence</td><td>Usually as tea</td><td>Ragweed allergy</td></tr>
<tr><td>Kava</td><td>Very little research for sleep</td><td>Not recommended</td><td>Linked to serious liver injury</td></tr>
</tbody></table></div>
<h2>1. Melatonin: best for jet lag and a late body clock</h2>
<p>Melatonin is the hormone that tells your body clock it is night. It is the most studied night-time supplement, but what it helps with is specific.</p>
<ul>
<li><strong>Delayed sleep timing:</strong> in a 2018 trial of 307 people cited by NCCIH, melatonin taken 1 hour before a set bedtime helped people fall asleep about 34 minutes earlier.</li>
<li><strong>Jet lag:</strong> research suggests it may help, from small studies of eastward and westward travel.</li>
<li><strong>Chronic insomnia:</strong> NCCIH says there is not enough strong evidence, and sleep medicine guidelines have recommended against it for that use.</li>
</ul>
<p>Short-term use appears to be safe for most people; long-term safety is not established. Mild side effects include headache, dizziness, nausea and sleepiness. People with epilepsy and those taking blood thinners need medical supervision, guidelines recommend against it in dementia, and there is little safety research in pregnancy or breastfeeding. Melatonin may stay active longer in older people and cause daytime drowsiness.</p>
<p>Label accuracy matters too. NCCIH reports that in a 2023 study, 22 of 25 melatonin gummies were inaccurately labelled, with 74% to 347% of the stated amount. Choose one clearly labelled product and never stack two.</p>
<h2>2. Ashwagandha: modest benefit after several weeks</h2>
<p>According to the NIH Office of Dietary Supplements, a 2021 meta-analysis of 5 studies (372 adults) found a small but significant benefit of ashwagandha over placebo for sleep. Doses were 250–600 mg a day of KSM-66 root extract (or 120 mg of another extract) for 6–12 weeks. Benefits were greater at 600 mg a day, with at least 8 weeks of use, and in people with insomnia.</p>
<p>It appears well tolerated for up to about 3 months; long-term safety is unknown. Avoid it in pregnancy and breastfeeding. Rare liver injury has been reported, small studies found changes in thyroid hormone levels, and it may interact with thyroid medicine, sedatives, diabetes and blood pressure medicines, and immunosuppressants. More in our {link("ash","ashwagandha KSM-66 guide")}.</p>
<h2>3. L-theanine: calm without sedation</h2>
<p>L-theanine is an amino acid found in tea. A 2025 meta-analysis in <em>Sleep Medicine Reviews</em> (19 articles, 897 participants) found it improved self-reported time to fall asleep, daytime dysfunction and overall sleep quality, though the effects were small and the authors noted a lack of studies on pure L-theanine. Promising, not proven.</p>
<h2>4. Magnesium: useful nutrient, unproven sleep aid</h2>
<p>Magnesium is often sold as a sleep supplement, but NCCIH says very little research exists: one review suggested it may help sleep onset in older adults, from low-quality studies, and another found conflicting results. Where magnesium earns its place is as a nutrient. Adults need 310–420 mg a day from food and supplements combined, and many people take it in the evening simply because it fits a wind-down routine.</p>
<p>Keep supplemental magnesium under <strong>350 mg a day</strong>; high doses often cause diarrhoea. Take tetracycline or quinolone antibiotics at least 2 hours before or 4–6 hours after magnesium, and separate bisphosphonates by 2 hours. People with kidney problems should not take it without medical advice. The glycinate form is gentle on the stomach; see {link("mg","magnesium glycinate explained")}. Thinking of combining it with melatonin? Read <a href="/science/melatonin-and-magnesium-together/">melatonin and magnesium together for sleep</a>.</p>
<h2>5. Valerian, chamomile and lavender</h2>
<p>These are traditional favourites with thin evidence. NCCIH says valerian trial results are inconsistent and its value for insomnia has not been shown. Chamomile has no conclusive trial evidence, and people allergic to ragweed may react to it. Lavender aromatherapy improved sleep quality in a review of 16 studies, but larger, more rigorous trials are needed. A cup of chamomile tea as part of a routine is fine; just do not expect it to do much on its own.</p>
<h2>Night supplements to avoid or use with care</h2>
<ul>
<li><strong>Kava:</strong> NCCIH says it has been linked to liver injury that is sometimes serious or even fatal. We do not recommend it.</li>
<li><strong>L-tryptophan and 5-HTP:</strong> data for insomnia are very limited, and L-tryptophan may cause serotonin toxicity with medicines that affect serotonin, such as some antidepressants.</li>
<li><strong>CBD:</strong> there is insufficient evidence for any sleep disorder, and it can cause liver injury and drug interactions.</li>
<li><strong>Multiple "sleep blends" at once:</strong> many contain melatonin, so doses add up. See <a href="/science/supplements-not-to-take-together/">supplements not to take together</a>.</li>
</ul>
<h2>Best vitamins to take before bed (that are not sleep aids)</h2>
<p>Not every night-time supplement is about sleep. {link("om","Omega-3")} (EPA and DHA) is a component of every cell membrane and can be taken at any time; taking it with dinner fits many routines. Its usual side effects are mild, such as an unpleasant taste or heartburn, but high doses may cause bleeding problems with warfarin or other anticoagulants, so tell your doctor if you take one.</p>
<h2>How the Super Routine Night Pack fits</h2>
<p>We built the <a href="/night-pack/">Night Pack</a> from the evening options with the most sensible evidence and safety profile, at clearly labelled doses, in one sachet taken after dinner or 30–60 minutes before bed:</p>
{cards(NIGHT)}
<p>To be clear about what that means: our 3 mg of melatonin is a common adult dose, best suited to resetting a late body clock; our 300 mg of ashwagandha sits inside the studied 250–600 mg range, though the larger trial benefits were seen at 600 mg; and our 140 mg of elemental magnesium is a nutrient top-up well under the 350 mg limit, not a sedative. There is no kava, valerian or proprietary blend. Morning nutrients such as vitamin D3, B12 and zinc are in the separate <a href="/day-pack/">Day Pack</a>, and our <a href="/">Super Routine home page</a> explains the full day and night system.</p>
<p>Do not take the Night Pack with another melatonin product, and do not drive after taking it. If you are pregnant, breastfeeding, under 18, have epilepsy or a liver, kidney or thyroid condition, or take blood thinners, sedatives or other regular medicines, ask your doctor or pharmacist first.</p>
''',
 "faq": [
  ("What is the best supplement to take at night for sleep?", "Melatonin has the clearest evidence, but mainly for jet lag and a late body clock. For general sleep quality, ashwagandha and L-theanine show small benefits in trials. For long-term insomnia, CBT-I is the recommended first step."),
  ("Is it good to take magnesium at night?", "Many people take magnesium in the evening because it fits a wind-down routine, and absorption does not depend on time of day. Evidence that it improves sleep is limited. Keep supplemental magnesium under 350 mg a day."),
  ("Can I take melatonin and ashwagandha together?", "They are often combined in the evening. Both can cause drowsiness, so do not add sedatives or alcohol, and ask your doctor first if you take any regular medicine, have a thyroid condition or are pregnant."),
  ("Which sleep supplements should I avoid?", "Avoid kava because of reports of serious liver injury, avoid L-tryptophan if you take medicines that affect serotonin, and do not take two products that both contain melatonin."),
 ],
 "sources": [S_MEL,
   ("NCCIH (NIH): Sleep disorders and complementary health approaches", "https://www.nccih.nih.gov/health/sleep-disorders-and-complementary-health-approaches"),
   S_ASH, S_MG,
   ("NIH Office of Dietary Supplements: Omega-3 fatty acids (consumer fact sheet)", "https://ods.od.nih.gov/factsheets/Omega3FattyAcids-Consumer/"),
   ("Bulman et al. (2025), Sleep Medicine Reviews: L-theanine and sleep outcomes, systematic review and meta-analysis", "https://doi.org/10.1016/j.smrv.2025.102076")],
},
# ---------------------------------------------------------------- 7 COMBINATIONS
{
 "path": SCI + "supplements-not-to-take-together/", "crumb": "Supplements Not to Take Together", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-21",
 "blurb": "Calcium and iron, iron and zinc, high-dose zinc, melatonin stacks, blood thinners and double-dosing: what to separate and by how long.",
 "title": "7 Supplements You Should Not Take Together (and What to Do)",
 "description": "A list of 7 supplement combinations to separate or avoid, with spacing times, upper limits and the medicines that interact with minerals.",
 "h1": "7 supplements you should not take together",
 "answer": "The main combinations to separate or avoid are <strong>calcium with iron</strong>, <strong>iron with zinc</strong>, <strong>high-dose zinc with copper or magnesium</strong>, <strong>melatonin with other sleep products</strong>, <strong>omega-3 or vitamin K with blood thinners</strong>, and <strong>two products with the same nutrient</strong>. Most can still be taken on the same day if you space them a few hours apart.",
 "facts": [("Most common clash", "Calcium + iron"), ("Zinc upper limit", "40 mg/day"), ("Mg upper limit", "350 mg/day (supplements)"), ("Vitamin D upper limit", "4,000 IU/day")],
 "body": f'''
<p>"Not together" rarely means "never". For most of the pairs below the problem is competition for absorption in the gut, which you solve by taking them at different times of day. A few are about safety, where the answer is to talk to your doctor first. Here is each combination, why it matters and what to do.</p>
<h2>Quick reference: which supplements not to take together</h2>
<div class="tw"><table><thead><tr><th>Combination</th><th>Why</th><th>What to do</th></tr></thead><tbody>
<tr><td>1. Calcium + iron</td><td>Calcium might reduce iron absorption</td><td>Take at different times of day</td></tr>
<tr><td>2. Iron (25 mg+) + zinc</td><td>Iron reduces zinc absorption</td><td>Take at different times of day</td></tr>
<tr><td>3. High-dose zinc + copper status</td><td>50 mg+ zinc for weeks inhibits copper absorption</td><td>Keep zinc under 40 mg a day</td></tr>
<tr><td>4. Very high-dose zinc + magnesium</td><td>142 mg zinc a day might reduce magnesium absorption</td><td>Normal doses are fine; splitting is optional</td></tr>
<tr><td>5. Melatonin + other sleep products</td><td>Stacked doses, uncertain label content</td><td>Use one melatonin product only</td></tr>
<tr><td>6. Omega-3 or vitamin K + blood thinners</td><td>Can change clotting tests (INR)</td><td>Only with your doctor's agreement</td></tr>
<tr><td>7. Two products with the same nutrient</td><td>Can push you over the upper limit</td><td>Add up every label</td></tr>
</tbody></table></div>
<h2>1. Calcium and iron</h2>
<p>This is the pairing most people have heard of. The NIH Office of Dietary Supplements says calcium <em>might</em> interfere with iron absorption, although the effect has not been definitively established, and experts suggest taking individual calcium and iron supplements at different times of the day. A simple routine is iron in the morning and calcium with dinner, or the other way round.</p>
<p>Calcium absorbs best in small amounts: absorption from supplements is highest at doses of 500 mg or less. If you take more, split it across meals rather than taking it all at once.</p>
<h2>2. Iron and zinc</h2>
<p>Iron tablets of <strong>25 mg of elemental iron or more</strong>, taken at the same time as zinc, can reduce zinc absorption. The iron added to fortified foods does not have a significant effect. If you have been prescribed iron, take it at a different time from any zinc supplement. With Super Routine, that means taking your iron away from the <a href="/day-pack/">Day Pack</a>, which contains {link("zn","12 mg of zinc")}.</p>
<h2>3. High-dose zinc and copper</h2>
<p>Zinc and copper share an absorption pathway. Doses of <strong>50 mg of zinc or more over a period of weeks</strong> can inhibit copper absorption and lead to low copper status. This is one reason the adult upper limit for zinc is 40 mg a day. Long courses of high-dose "immunity" zinc are the usual way people get there. Stay under 40 mg a day from all supplements combined unless a doctor has prescribed more.</p>
<h2>4. Very high-dose zinc and magnesium</h2>
<p>Very high zinc intakes from supplements, around <strong>142 mg a day</strong>, might interfere with magnesium absorption. That is more than three times the zinc upper limit. At ordinary doses the two are commonly taken together. We cover this in detail in <a href="/science/zinc-and-magnesium-together/">Can you take zinc and magnesium together?</a> Super Routine still keeps them apart, with zinc in the morning and {link("mg","magnesium glycinate")} at night, so the question never comes up.</p>
<h2>5. Melatonin and other sleep products</h2>
<p>Melatonin appears in many sleep gummies, drinks and "night" blends, so it is easy to take two products that both contain it. Label accuracy is a real issue: NCCIH reports that in a 2023 study of melatonin gummies, the actual amount ranged from <strong>74% to 347%</strong> of the labelled quantity. Stacking products multiplies that uncertainty.</p>
<p>Use one melatonin product only. The Super Routine <a href="/night-pack/">Night Pack</a> already contains {link("mel","3 mg of melatonin")}, so do not add a separate melatonin supplement. NCCIH advises anyone taking medicine to speak to their health care provider before using melatonin, and says people with epilepsy and those on blood thinners need medical supervision. {link("ash","Ashwagandha")} might also interact with sedative medicines, so if you take a prescribed sleeping tablet or sedative, ask your doctor before adding either.</p>
<h2>6. Omega-3 or vitamin K with blood thinners</h2>
<p>This one is a supplement-and-medicine pairing, but it is the most important on the list.</p>
<ul>
<li><strong>Vitamin K and warfarin:</strong> people on warfarin need a consistent vitamin K intake from food and supplements, because sudden changes can increase or decrease the drug's effect. Do not start a product with vitamin K2, such as {link("d3","our vitamin D3 + K2")}, without your doctor's approval.</li>
<li><strong>Omega-3 and anticoagulants:</strong> fish oil might prolong clotting time (raise INR). Most research found 3–6 g a day does not significantly affect anticoagulant status, but the NIH advises that people taking omega-3 with anticoagulants are monitored periodically. Tell your doctor before taking {link("om","omega-3")}.</li>
</ul>
<h2>7. Two products that contain the same nutrient</h2>
<p>The most common "combination" problem is not two different nutrients. It is the same nutrient from two products: a multivitamin, an immunity tablet and a separate zinc or vitamin D supplement. Vitamin D is the clearest example. The adult upper limit is <strong>4,000 IU a day</strong>, and according to the NIH, vitamin D toxicity is almost always the result of excessive intake from supplements. If your doctor has prescribed high-dose vitamin D, follow that plan and tell them about any other vitamin D you take.</p>
<div class="tw"><table><thead><tr><th>Nutrient</th><th>Adult upper limit</th><th>Super Routine dose</th></tr></thead><tbody>
<tr><td>Zinc</td><td>40 mg/day</td><td>12 mg</td></tr>
<tr><td>Magnesium (from supplements)</td><td>350 mg/day</td><td>140 mg elemental</td></tr>
<tr><td>Vitamin D</td><td>4,000 IU/day</td><td>600 IU</td></tr>
<tr><td>Iron</td><td>45 mg/day</td><td>None</td></tr>
<tr><td>Calcium</td><td>2,000–2,500 mg/day</td><td>None</td></tr>
</tbody></table></div>
<h2>Minerals and common medicines</h2>
<p>Minerals also bind to some medicines in the gut. These timings come from the NIH fact sheets:</p>
<ul>
<li><strong>Quinolone and tetracycline antibiotics</strong> (such as ciprofloxacin or doxycycline): take the antibiotic at least 2 hours before, or 4–6 hours after, zinc or magnesium. For calcium and quinolones, 2 hours before or after.</li>
<li><strong>Levothyroxine (thyroid medicine):</strong> do not take it within 4 hours of calcium carbonate or iron supplements.</li>
<li><strong>Bisphosphonates</strong> (such as alendronate): separate from magnesium by at least 2 hours.</li>
<li><strong>Levodopa:</strong> iron supplements reduce its absorption.</li>
</ul>
<h2>How Super Routine is built around these rules</h2>
<p>We designed the two packs so the clashes above do not happen inside the routine. Zinc is in the Day Pack and magnesium in the Night Pack. Neither pack contains iron or calcium, so neither competes with a prescribed iron or calcium tablet if you space them. Melatonin is only in the Night Pack, and every dose stays below its upper limit. See the full list on our <a href="/ingredients/">ingredients page</a>.</p>
''',
 "faq": [
  ("What vitamins should not be taken together?", "The main ones to separate are calcium and iron, iron (25 mg or more) and zinc, and high-dose zinc with copper or magnesium. Also avoid taking two products that both contain vitamin D, zinc or melatonin, because the doses add up."),
  ("Can you take iron and melatonin together?", "Neither the NIH iron fact sheet nor NCCIH's melatonin guidance lists an interaction between iron and melatonin. Many people take iron in the morning, with vitamin C to help absorption, and melatonin at bedtime, which keeps them apart anyway. Do space iron from calcium, zinc, levothyroxine and levodopa, and ask your doctor if you take any medicine."),
  ("How far apart should I take iron and calcium?", "Experts suggest taking them at different times of day, for example iron in the morning and calcium with dinner."),
  ("Can I take all my vitamins at once?", "Many can be taken together, but minerals that compete, such as iron with calcium or zinc, are better spaced out. Fat-soluble vitamins such as D and K absorb best with a meal."),
  ("Which supplements interact with blood thinners?", "Vitamin K can change the effect of warfarin, and fish oil can raise INR. Anyone on a blood thinner should ask their doctor before starting either."),
 ],
 "sources": [S_FE, S_CA, S_ZN, S_MG, S_K, S_OM, S_D, S_MEL, S_ASH],
},
# ---------------------------------------------------------------- ZINC + MAGNESIUM
{
 "path": SCI + "zinc-and-magnesium-together/", "crumb": "Zinc and Magnesium Together", "crumbs": SCI_CRUMB,
 "schema_type": "Article", "published": "2026-10-21",
 "blurb": "Yes at normal doses. The 142 mg zinc threshold, safe upper limits, the best time to take each, and the medicines to space them from.",
 "title": "Can You Take Zinc and Magnesium Together? Doses & Timing",
 "description": "Yes, at normal doses. We explain the 142 mg zinc threshold, safe upper limits, the best time to take zinc and magnesium, and medicines to space.",
 "h1": "Can you take zinc and magnesium together?",
 "answer": "<strong>Yes.</strong> For most healthy adults, zinc and magnesium can be taken together at normal doses. The interaction that has been measured involves very high zinc intakes of about <strong>142 mg a day</strong>, more than three times the 40 mg upper limit. Keep zinc under 40 mg, supplemental magnesium under 350 mg, and space both from certain antibiotics.",
 "facts": [("Together?", "Yes, at normal doses"), ("Problem dose", "Zinc ~142 mg/day"), ("Zinc upper limit", "40 mg/day"), ("Mg upper limit", "350 mg/day (supplements)")],
 "body": f'''
<h2>Why people worry about zinc and magnesium together</h2>
<p>Zinc and magnesium are both minerals absorbed in the small intestine, so it is reasonable to ask whether they compete. The NIH Office of Dietary Supplements gives a clear threshold: <strong>very high doses of zinc from supplements (142 mg a day) might interfere with magnesium absorption</strong>. Typical supplements contain 8–25 mg of zinc, nowhere near that level.</p>
<p>The two are also given together in research. In a 12-week randomised, placebo-controlled trial, 55 adults took 250 mg of magnesium and 30 mg of elemental zinc together every day, and the authors reported no adverse effects from the combination.</p>
<h2>What zinc and magnesium each do</h2>
<p>They are often sold together, but they do different jobs.</p>
<ul>
<li><strong>Zinc</strong> is a co-factor for hundreds of enzymes. It contributes to normal immune function, protein and DNA synthesis, wound healing and cell division. Whole grains, beans and nuts contain phytates, which bind zinc in the gut and reduce how much is absorbed, a point worth knowing for many Indian vegetarian diets.</li>
<li><strong>Magnesium</strong> is involved in more than 300 enzyme systems. It contributes to normal muscle and nerve function, protein synthesis and energy production.</li>
</ul>
<p>Because their roles do not overlap, there is no reason to choose one over the other. The question is only how much of each, and when.</p>
<h2>How much zinc and magnesium is safe to take together?</h2>
<p>Stay within the daily upper limits for both, counting every product you take.</p>
<div class="tw"><table><thead><tr><th></th><th>Zinc</th><th>Magnesium</th></tr></thead><tbody>
<tr><td>Adult RDA</td><td>11 mg men, 8 mg women</td><td>400–420 mg men, 310–320 mg women</td></tr>
<tr><td>Upper limit</td><td>40 mg/day (all sources)</td><td>350 mg/day from supplements and medicines only</td></tr>
<tr><td>Signs of too much</td><td>Nausea, dizziness, headache, stomach upset, vomiting, loss of appetite</td><td>Diarrhoea, nausea, abdominal cramps</td></tr>
<tr><td>In Super Routine</td><td>{link("zn","12 mg picolinate")} (Day Pack)</td><td>{link("mg","140 mg elemental, as glycinate")} (Night Pack)</td></tr>
</tbody></table></div>
<p>Two details are easy to miss. The magnesium upper limit counts only supplements and medicines, not magnesium from food. And on a label, "1000 mg magnesium glycinate" is the whole compound: the elemental magnesium is about 140 mg. Always compare elemental amounts.</p>
<h2>Watch for hidden zinc</h2>
<p>Most people who exceed the zinc limit do it by stacking products: a multivitamin, an immunity tablet and a separate zinc supplement. Some nasal sprays, homeopathic products and denture creams also contain zinc. Long-term intakes of <strong>50 mg of zinc a day or more</strong> can inhibit copper absorption, which is a separate reason to keep total zinc under 40 mg. Read more in <a href="/science/supplements-not-to-take-together/">7 supplements you should not take together</a>.</p>
<h2>Best time to take zinc and magnesium</h2>
<div class="tw"><table><thead><tr><th>Option</th><th>How</th><th>Suits</th></tr></thead><tbody>
<tr><td>Together</td><td>Both with a meal</td><td>The simplest routine. Fine at normal doses.</td></tr>
<tr><td>Split</td><td>Zinc after breakfast, magnesium in the evening</td><td>Anyone who wants to avoid any competition, or finds zinc hard on the stomach</td></tr>
</tbody></table></div>
<ul>
<li><strong>Zinc:</strong> can cause stomach upset and nausea, so many people take it after a meal. Keep it apart from iron supplements of 25 mg or more, which reduce zinc absorption.</li>
<li><strong>Magnesium:</strong> absorption does not depend on time of day. Many people take it in the evening as part of a wind-down routine. Forms that dissolve well, such as citrate, chloride and lactate, tend to be absorbed better than oxide. Glycinate is gentle on the stomach.</li>
</ul>
<h2>Should you split them anyway?</h2>
<p>You do not have to, but splitting has practical advantages. It removes any question of competition, it keeps a zinc-related upset stomach away from bedtime, and it fits how people already live: one routine in the morning and one in the evening. That is how Super Routine is built. The <a href="/day-pack/">Day Pack</a> holds zinc with vitamin D3 + K2, B12 and shilajit after breakfast. The <a href="/night-pack/">Night Pack</a> holds magnesium glycinate with ashwagandha, omega-3 and melatonin after dinner.</p>
<h2>Who should be careful</h2>
<ul>
<li><strong>Antibiotics</strong> (quinolones such as ciprofloxacin, tetracyclines such as doxycycline): take the antibiotic at least 2 hours before, or 4–6 hours after, zinc or magnesium.</li>
<li><strong>Penicillamine:</strong> take zinc at least 1 hour apart from it.</li>
<li><strong>Bisphosphonates</strong> (such as alendronate): separate from magnesium by at least 2 hours.</li>
<li><strong>Diuretics:</strong> thiazide diuretics increase zinc loss in urine, and loop and thiazide diuretics increase magnesium loss. Potassium-sparing diuretics reduce magnesium excretion. Ask your doctor before adding either mineral.</li>
<li><strong>Long-term proton pump inhibitors</strong> (usually more than a year) can lower magnesium levels.</li>
<li>If you are pregnant, breastfeeding, have a medical condition or take any regular medicine, check with your doctor or pharmacist first.</li>
</ul>
''',
 "faq": [
  ("Is it safe to take zinc and magnesium every day?", "For most healthy adults, yes, if total zinc stays under 40 mg a day and magnesium from supplements stays under 350 mg a day. Check with your doctor if you have a medical condition or take regular medicines."),
  ("Can I take zinc and magnesium at night?", "Yes. Magnesium is often taken in the evening. Some people find zinc unsettles the stomach, so if that happens, take zinc after breakfast instead."),
  ("What should you not take with zinc?", "Iron supplements of 25 mg or more, quinolone and tetracycline antibiotics, and penicillamine all need spacing from zinc. Long-term doses of 50 mg or more can lower copper levels."),
  ("Does zinc block magnesium absorption?", "Only at very high doses. The NIH notes that about 142 mg of zinc a day might interfere with magnesium absorption. Normal supplement doses have not been shown to do this."),
 ],
 "sources": [S_ZN, S_MG, S_FE, S_HAM],
},
]


def _sci_cards():
    return '<div class="cards">' + "".join(
        f'<a class="card" href="{a["path"]}"><strong>{a["h1"][0].upper() + a["h1"][1:]}</strong><span>{a["blurb"]}</span></a>'
        for a in SCIENCE) + "</div>"


SCIENCE_HUB = {
 "path": SCI, "crumb": "Science", "priority": "0.8", "schema_type": "CollectionPage",
 "title": "Super Routine Science: Supplement Timing & Safety Guides",
 "description": "Guides on supplement timing, which supplements to take together or apart, doses, upper limits and interactions, with sources.",
 "h1": "Super Routine science: supplement guides, explained simply",
 "answer": "Practical guides to taking supplements well: which ones go together, which to space apart, when to take them and how much is safe. Every article is written and reviewed by founder Shubham Pasalkar and links to its sources, mainly the NIH Office of Dietary Supplements and peer-reviewed studies.",
 "body": f'''
<h2>All articles</h2>
{_sci_cards()}
<h2>Ingredient guides</h2>
<p>For dose, form and timing of each Super Routine ingredient, see the <a href="/ingredients/">ingredients hub</a>, the <a href="/day-pack/">Day Pack</a> and the <a href="/night-pack/">Night Pack</a>.</p>
''',
 "sources": [],
}

from food_pages import FOOD_PAGES  # noqa: E402
from policies import POLICIES, PRESS  # noqa: E402

PAGES = PAGES + [SCIENCE_HUB] + FOOD_PAGES + SCIENCE + [POLICIES, PRESS]

# ================================================================ BRAND FAQ
FAQ_PAGE = {
 "path": "/faq/", "crumb": "FAQ", "priority": "0.9", "schema_type": "WebPage", "about": "Super Routine supplements",
 "title": "Super Routine FAQ: Price, Sachets, Day and Night Supplements",
 "description": "Super Routine FAQ: what is in the day and night sachets, the Super Routine price (₹1,200/month founding), how to take them and who should avoid them.",
 "h1": "Super Routine FAQ: price, sachets and day and night supplements",
 "answer": "<strong>Super Routine</strong> is an Indian day and night supplement system: one Day sachet after breakfast and one Night sachet after dinner, with eight essentials at clearly labelled doses. The founding <strong>Super Routine price is ₹1,200 a month</strong> for 30 Day and 30 Night sachets. It is in pre-launch, so you can join the founding waitlist now.",
 "facts": [("Price", "₹1,200/month (founding)"), ("Sachets", "30 Day + 30 Night"), ("Day", "After breakfast"), ("Night", "After dinner / before bed")],
 "body": f'''
<p>These are the questions people ask most about Super Routine supplements. If you searched for "superroutine" or "superoutine", you are in the right place: Super Routine is the brand, and superroutine.in is its only official website. Founded by Shubham Pasalkar. Still deciding which nutrients you need? Start with our honest guide to the <a href="/science/best-daily-supplements-india/">best daily supplements in India</a>.</p>
<h2>What is in the Super Routine day and night sachets?</h2>
<div class="tw"><table><thead><tr><th>Sachet</th><th>Nutrient</th><th>Dose</th><th>When</th></tr></thead><tbody>
<tr><td rowspan="4"><a href="/day-pack/">Day sachet</a></td><td>{link("d3","Vitamin D3 + K2")}</td><td>600 IU D3 + K2</td><td rowspan="4">After breakfast</td></tr>
<tr><td>{link("b12","Vitamin B12 (methylcobalamin)")}</td><td>1 mg</td></tr>
<tr><td>{link("zn","Zinc picolinate")}</td><td>12 mg</td></tr>
<tr><td>{link("shil","Purified Himalayan shilajit")}</td><td>250 mg</td></tr>
<tr><td rowspan="4"><a href="/night-pack/">Night sachet</a></td><td>{link("mg","Magnesium glycinate")}</td><td>1000 mg (140 mg elemental)</td><td rowspan="4">After dinner or 30–60 min before bed</td></tr>
<tr><td>{link("ash","Ashwagandha KSM-66")}</td><td>300 mg</td></tr>
<tr><td>{link("om","Omega-3 (rTG)")}</td><td>750 mg</td></tr>
<tr><td>{link("mel","Melatonin")}</td><td>3 mg</td></tr>
</tbody></table></div>
<p>Every dose is printed on the pack, with no proprietary blends. See the full <a href="/ingredients/">Super Routine ingredients list</a> and <a href="/science/super-routine-day-and-night-supplements/">how the Super Routine day and night sachets work</a>.</p>
<h2>Super Routine price</h2>
<p>The founding Super Routine price is <strong>₹1,200 a month</strong> for a full month of daily supplements: 30 Day sachets and 30 Night sachets. Super Routine is in pre-launch. Founding members get first access and the founding price when it launches; 255 people have already joined the founding list. <a href="/#join">Claim your founding spot</a>. To compare the Super Routine price with buying each nutrient separately, see <a href="/science/super-routine-vs-separate-supplements/">Super Routine vs 8 separate supplements</a>.</p>
<h2>How to take Super Routine daily supplements</h2>
<ul>
<li><strong>Morning:</strong> one Day sachet after breakfast, with water. Vitamin D3 and K2 are fat-soluble, so a meal helps.</li>
<li><strong>Evening:</strong> one Night sachet after dinner or 30–60 minutes before bed. It contains melatonin, so do not drive or operate machinery afterwards.</li>
<li>Take both every day, at about the same times. Do not take more than one of each sachet a day.</li>
</ul>
<h2>Why Super Routine is split into day and night</h2>
<p>Timing matters for some nutrients. Melatonin signals night to the body clock, so it belongs in the evening, and magnesium fits a wind-down routine. Zinc sits in the Day sachet and magnesium in the Night sachet so the two minerals are not taken together. Read more in <a href="/science/zinc-and-magnesium-together/">zinc and magnesium together</a> and our guide to the <a href="/science/best-supplements-for-night/">best supplements to take at night</a>.</p>
<h2>Who should not take Super Routine</h2>
<ul>
<li>Anyone pregnant or breastfeeding, or under 18.</li>
<li>People with epilepsy, or taking blood thinners such as warfarin: melatonin needs medical supervision, and high doses of omega-3 may cause bleeding problems with anticoagulants.</li>
<li>People taking thyroid medicine, sedatives, diabetes or blood pressure medicines, or immunosuppressants: ashwagandha may interact with them.</li>
<li>People with liver problems (rare liver injury has been reported with ashwagandha) or kidney disease (the risk of magnesium build-up is higher).</li>
<li>If you take antibiotics such as doxycycline or ciprofloxacin, take them at least 2 hours before, or 4–6 hours after, the Night sachet.</li>
</ul>
<p>If any of these apply, or you take any regular medicine, ask your doctor before starting.</p>
''',
 "faq": [
  ("What is Super Routine?", "Super Routine is an Indian day and night supplement system founded by Shubham Pasalkar. One Day sachet after breakfast and one Night sachet after dinner deliver eight essentials at clearly labelled doses."),
  ("What is the Super Routine price?", "The founding price is ₹1,200 a month for 30 Day and 30 Night sachets. Super Routine is in pre-launch; join the founding waitlist on superroutine.in to get first access at that price."),
  ("What is in Super Routine sachets?", "The Day sachet has vitamin D3 600 IU with K2, vitamin B12 1 mg, zinc picolinate 12 mg and purified shilajit 250 mg. The Night sachet has magnesium glycinate 1000 mg (140 mg elemental), ashwagandha KSM-66 300 mg, omega-3 rTG 750 mg and melatonin 3 mg."),
  ("Are Super Routine daily vitamins or supplements?", "Both. The Day sachet contains vitamins D3, K2 and B12 plus zinc and shilajit; the Night sachet contains magnesium, ashwagandha, omega-3 and melatonin. Together they are daily food supplements, not medicines."),
  ("When should I take Super Routine day and night sachets?", "Take the Day sachet after breakfast and the Night sachet after dinner or 30–60 minutes before bed, at about the same times each day."),
  ("Can I take Super Routine with other supplements?", "Do not add another melatonin product, and check that other supplements do not double up on vitamin D, zinc or magnesium. If you take any medicine, ask your doctor first."),
  ("Is SuperRoutine the same as Super Routine?", "Yes. SuperRoutine, Super Routine and superroutine.in are the same brand. superroutine.in is the only official website."),
 ],
 "sources": [S_MEL, S_ASH, S_MG,
   ("NIH Office of Dietary Supplements: Omega-3 fatty acids (consumer fact sheet)", "https://ods.od.nih.gov/factsheets/Omega3FattyAcids-Consumer/")],
}
PAGES = PAGES + [FAQ_PAGE]
