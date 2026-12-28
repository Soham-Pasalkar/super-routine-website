"""Policy and press pages. Terms set by the owner on 28 Dec 2026:
3-day return window, return shipping paid by us, delivery in 3 days, free delivery (home page).
Complaint contact: superroutineindia@gmail.com, +91 95299 66963."""

MAIL = '<a href="mailto:superroutineindia@gmail.com">superroutineindia@gmail.com</a>'
TEL = '<a href="tel:+919529966963">+91 95299 66963</a>'
WA = '<a href="https://wa.me/919529966963" rel="noopener">WhatsApp</a>'
SITE = "https://www.superroutine.in"

RETURN_POLICY = {
    "@type": "Organization", "@id": SITE + "/#org",
    "legalName": "Super Routine LLP", "email": "superroutineindia@gmail.com", "telephone": "+91-95299-66963",
    "address": {"@type": "PostalAddress", "streetAddress": "Shriram Society, Warje", "addressLocality": "Pune",
                "addressRegion": "Maharashtra", "addressCountry": "IN"},
    "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "email": "superroutineindia@gmail.com",
                     "telephone": "+91-95299-66963", "areaServed": "IN"},
    "hasMerchantReturnPolicy": {
        "@type": "MerchantReturnPolicy", "applicableCountry": "IN", "returnPolicyCountry": "IN",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow", "merchantReturnDays": 3,
        "returnMethod": "https://schema.org/ReturnByMail", "returnFees": "https://schema.org/FreeReturn",
        "refundType": "https://schema.org/FullRefund", "merchantReturnLink": SITE + "/policies/#returns"}}

POLICIES = {
 "path": "/policies/", "crumb": "Policies", "priority": "0.5", "schema_type": "WebPage", "byline": False,
 "published": "2026-12-28", "modified": "2026-12-28", "merge_org": RETURN_POLICY,
 "title": "Super Routine Policies: Delivery, Returns, Refunds, Privacy",
 "description": "Super Routine delivery, returns, refunds, cancellation, complaints, privacy and terms. Free delivery in 3 days, 3-day returns, free return pickup.",
 "h1": "Super Routine policies",
 "inner": f'''
<p>Effective from 28 December 2026. These policies cover every order placed on superroutine.in. Super Routine launches in February 2027, so the order terms apply from the day orders open. The privacy policy applies now.</p>
<div class="facts"><div><small>Delivery</small><b>3 days, free across India</b></div><div><small>Returns</small><b>Within 3 days of delivery</b></div><div><small>Return shipping</small><b>We pay</b></div><div><small>Complaints</small><b>Reply within 48 hours</b></div></div>
<p><a href="#shipping">Shipping</a> · <a href="#returns">Returns and refunds</a> · <a href="#cancel">Cancellation</a> · <a href="#complaints">Complaints and contact</a> · <a href="#privacy">Privacy</a> · <a href="#terms">Terms</a></p>

<h2 id="shipping">Shipping and delivery</h2>
<ul>
<li><strong>Delivery time:</strong> 3 days from the day we confirm your order.</li>
<li><strong>Delivery charge:</strong> free across India.</li>
<li><strong>Delays:</strong> if a courier delay, weather or a remote PIN code will take longer, we tell you as soon as we know. If your order is late, you can cancel it or return it for a full refund.</li>
<li><strong>Address:</strong> please check your address, PIN code and mobile number before you pay. Contact us quickly if something is wrong, and we will correct it if the parcel has not shipped.</li>
<li><strong>Opened or damaged parcel:</strong> do not use the product. Take a photo and contact us the same day.</li>
</ul>

<h2 id="returns">Returns and refunds</h2>
<p><strong>You have 3 days from delivery to ask for a return.</strong> Send your order number to us by email or {WA}. We arrange the pickup and pay for return shipping.</p>
<div class="tw"><table><thead><tr><th>Reason</th><th>What we need</th><th>What you get</th></tr></thead><tbody>
<tr><td>Damaged, leaking, expired, wrong or missing item</td><td>Order number and a photo. Opened or unopened</td><td>Free replacement or full refund, your choice</td></tr>
<tr><td>Not as described, or a quality problem</td><td>Order number, batch number and a photo</td><td>Free replacement or full refund, your choice</td></tr>
<tr><td>You changed your mind</td><td>Box unopened, seal intact</td><td>Full refund</td></tr>
</tbody></table></div>
<ul>
<li><strong>Why the seal matters:</strong> this is a food product. We cannot take back an opened box for a change of mind, because nobody else can safely use it.</li>
<li><strong>Refund time:</strong> we send the refund to your original payment method within 7 working days of receiving the return. Your bank may take a few more days to show it.</li>
<li><strong>Problem found later?</strong> Tell us anyway. The 3-day window does not reduce your legal rights if a product is defective.</li>
</ul>

<h2 id="cancel">Cancellation</h2>
<ul>
<li>You can cancel free of charge at any time before your order ships. You get a full refund.</li>
<li>After it ships, use the return policy above.</li>
<li>If we cannot supply your order, we cancel it, tell you, and refund the full amount.</li>
</ul>

<h2 id="complaints">Complaints and contact</h2>
<div class="tw"><table><tbody>
<tr><td><strong>Business</strong></td><td>Super Routine LLP, Shriram Society, Warje, Pune, Maharashtra, India</td></tr>
<tr><td><strong>FSSAI licence</strong></td><td>11526996001416</td></tr>
<tr><td><strong>Grievance officer</strong></td><td>Shubham Pasalkar, Founder</td></tr>
<tr><td><strong>Email</strong></td><td>{MAIL}</td></tr>
<tr><td><strong>Phone and WhatsApp</strong></td><td>{TEL}</td></tr>
</tbody></table></div>
<ol>
<li>Send us your order number, what went wrong and a photo if it helps.</li>
<li>We confirm your complaint within <strong>48 hours</strong> and give you a reference number to track it.</li>
<li>We resolve it within <strong>one month</strong> of receiving it, and sooner wherever we can.</li>
</ol>
<p>Not satisfied? You can call the government's National Consumer Helpline on <strong>1915</strong> or file a complaint at <a href="https://consumerhelpline.gov.in/" rel="nofollow noopener" target="_blank">consumerhelpline.gov.in</a>.</p>
<p><strong>Felt unwell after using the product?</strong> Stop taking it and speak to a doctor first. Then tell us the batch number, so we can investigate.</p>

<h2 id="privacy">Privacy policy</h2>
<p>We collect little, and we do not sell your personal data.</p>
<div class="tw"><table><thead><tr><th>What we collect</th><th>Why</th></tr></thead><tbody>
<tr><td>Your name and mobile number, when you join the list</td><td>To message you on WhatsApp about the launch and your founding offer</td></tr>
<tr><td>The pack you were viewing, any answers you give in our survey, the date, the page and the site you came from</td><td>To plan stock and see which pages help people</td></tr>
<tr><td>Order details from launch: name, address, phone, email and what you bought</td><td>To deliver your order, handle returns and keep tax records</td></tr>
<tr><td>Messages you send us</td><td>To answer you</td></tr>
<tr><td>Pages you visit, your device type, rough location and how you found us, through Google Analytics and its cookies</td><td>To count visitors and see which pages help people. We do not send it your name or number</td></tr>
<tr><td>Page visits and sign-ups, through the Meta Pixel and its cookies</td><td>To measure and show our ads on Facebook and Instagram</td></tr>
</tbody></table></div>
<ul>
<li><strong>Who handles it for us:</strong> Google (our sign-up sheet, web fonts and Google Analytics), Vercel (website hosting), Meta (Pixel and WhatsApp) and, from launch, our courier and payment partners. They may store data outside India. We may also share data when the law requires it.</li>
<li><strong>Payment details:</strong> from launch, payments run through a payment partner. We do not store your card number, CVV or UPI PIN.</li>
<li><strong>Health information:</strong> our calculators run in your browser and send us nothing. Please do not send us medical reports.</li>
<li><strong>How long we keep it:</strong> sign-up details until you ask us to delete them or we no longer need them. Order records for as long as tax law requires.</li>
<li><strong>Cookies:</strong> you can block or delete them in your browser. The website still works. You can change your ad choices in your Facebook or Instagram settings.</li>
<li><strong>Children:</strong> this website and our products are for adults aged 18 and over.</li>
</ul>
<p><strong>Your choices:</strong> you can ask what data we hold, correct it, delete it, or stop our messages at any time. Email {MAIL} from any address and tell us your registered mobile number. We act on it within one month. Our grievance officer, named above, also handles privacy complaints.</p>

<h2 id="terms">Terms of use</h2>
<ul>
<li><strong>Food supplement, not medicine.</strong> Super Routine is not intended to diagnose, treat, cure or prevent any disease. Do not exceed the daily amount on the pack. Ask your doctor before use if you are pregnant, breastfeeding, have a medical condition or take any medicine. Not for anyone under 18.</li>
<li><strong>Our guides</strong> are general information, not medical advice.</li>
<li><strong>Prices</strong> are in Indian rupees and include taxes. You see the full amount before you pay.</li>
<li><strong>Joining the list</strong> is free and does not commit you to buy.</li>
<li><strong>Orders</strong> are for personal use. We may decline an order that looks like resale or fraud, and we refund any payment for it.</li>
<li><strong>Our content:</strong> you may quote our articles and charts if you name Super Routine and link to the page. Please ask before you copy a whole page, our logo or our photos.</li>
<li><strong>Law:</strong> Indian law applies, and the courts in Pune have jurisdiction. This does not take away your rights as a consumer, including the right to complain where you live.</li>
</ul>
<h2>Changes</h2>
<p>If we change a policy, we update this page and its date. Your order follows the policy that was in force on the day you placed it.</p>
''',
}

PRESS = {
 "path": "/press/", "crumb": "Press", "priority": "0.5", "schema_type": "WebPage", "byline": False,
 "published": "2026-12-28", "modified": "2026-12-28",
 "title": "Super Routine Press Kit: Facts, Logo and Free Nutrition Data",
 "description": "Press kit for Super Routine, the Pune day and night supplement brand: quick facts, founder, logo files, and Indian nutrition charts you can cite for free.",
 "h1": "Super Routine press kit",
 "inner": f'''
<div class="answer"><p>For journalists, bloggers, dietitians and teachers. Use anything on this page for free. Please credit <strong>Super Routine</strong> with a link to the page you used.</p></div>
<h2>About Super Routine in 50 words</h2>
<p>Super Routine is a Pune-based supplement brand founded by Shubham Pasalkar. It puts 25 nutrients into two daily sachets: a Day Pack for the morning and a Night Pack for the evening. Every form and dose is printed on the pack, with no proprietary blends. Launch is planned for February 2027.</p>
<h2>Quick facts</h2>
<div class="tw"><table><tbody>
<tr><td><strong>Company</strong></td><td>Super Routine LLP, Warje, Pune, Maharashtra</td></tr>
<tr><td><strong>Founder</strong></td><td>Shubham Pasalkar</td></tr>
<tr><td><strong>Product</strong></td><td>25 nutrients in one <a href="/day-pack/">Day sachet</a> and one <a href="/night-pack/">Night sachet</a></td></tr>
<tr><td><strong>Price</strong></td><td>₹1,489 for one month</td></tr>
<tr><td><strong>Launch</strong></td><td>February 2027, sold on superroutine.in</td></tr>
<tr><td><strong>FSSAI licence</strong></td><td>11526996001416</td></tr>
</tbody></table></div>
<h2>Free nutrition data and tools you can cite</h2>
<p>We built these from official Indian data. Every figure links to its source.</p>
<div class="cards">
<a class="card" href="/science/indian-food-nutrient-calculator/"><strong>Indian food nutrient calculator</strong><span>Protein, magnesium, zinc, iron, calcium and more in everyday Indian foods.</span></a>
<a class="card" href="/science/indian-rda-chart/"><strong>Indian RDA chart</strong><span>Daily vitamin and mineral needs for men and women. Prints on one page.</span></a>
<a class="card" href="/science/magnesium-rich-foods-india/"><strong>Magnesium in Indian foods</strong><span>Everyday foods ranked by magnesium.</span></a>
<a class="card" href="/science/supplement-label-calculator/"><strong>Supplement label calculator</strong><span>Vitamin D units, elemental magnesium and cost per day.</span></a>
</div>
<h2>Topics our founder can comment on</h2>
<ul>
<li>How to read a supplement label in India, and what "elemental" means</li>
<li>Common gaps in Indian vegetarian diets: vitamin B12, zinc and omega-3</li>
<li>Which supplements to take together, and which to keep apart</li>
<li>Building a supplement brand from Pune</li>
</ul>
<h2>Logo files</h2>
<ul>
<li><a href="/assets/logo-navy.png" download>Navy logo (PNG)</a>, for light backgrounds</li>
<li><a href="/assets/logo-white.png" download>White logo (PNG)</a>, for dark backgrounds</li>
<li><a href="/assets/logo-square.png" download>Square logo (PNG)</a>, for profile pictures</li>
</ul>
<p>Please do not change the colours or use the logo to suggest that we endorse a product.</p>
<h2>Contact</h2>
<p>Email {MAIL} or message {TEL} on {WA}. Tell us your publication and deadline.</p>
''',
}
