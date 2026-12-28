"""Schools page (/pages/schools/). Prices are deliberately NOT published: schools get them in a quote."""


def schools_body(email):
    book = "/images/products/bilingual-learning-word-e-book"
    hero2 = "/images/products/preschool-workbook-spanish-and-english-audio-in-both-languages"
    poster = "/images/products/bilingual-alphabet-poster-interactive"
    numbers = "/images/products/bilingual-talking-numbers"
    packs = [
        (f"{book}/8.jpg", "Our pick for classrooms", "Talking Workbook Pack",
         "5 or more bilingual workbooks. Choose the Word E-Book, the Preschool Hero, or a mix.", "Talking Workbook Pack"),
        (f"{poster}/1.jpg", "For the wall", "Alphabet Poster Pack",
         "5 or more talking alphabet posters, one for each classroom.", "Alphabet Poster Pack"),
        (f"{numbers}/1.jpg", "One per classroom", "Classroom Starter Kit",
         "Alphabet poster, Numbers &amp; Shapes poster and a bilingual sound book.", "Classroom Starter Kit"),
        ("/images/products/english-spanish-flash-cards-for-kids-bilingual-flash-cards-1/1.jpg", "One per classroom", "Classroom Full Kit",
         "Everything in the Starter Kit, plus talking flash cards and the Word E-Book.", "Classroom Full Kit"),
    ]
    cards = "".join(f"""<article class="card">
  <a class="card-img" href="#quote" data-pack="{val}"><img src="{img}" alt="{title}" loading="lazy" width="600" height="600"></a>
  <div class="card-body"><span class="eyebrow">{tag}</span><h3 class="pack-title">{title}</h3><p class="pack-text">{text}</p>
  <div class="card-actions"><a class="btn btn-block" href="#quote" data-pack="{val}">Get a quote</a></div></div>
</article>""" for img, tag, title, text, val in packs)
    options = "".join(f"<option>{p[4]}</option>" for p in packs) + "<option>A mix / not sure yet</option>"
    faqs = [
        ("Do you accept purchase orders?", "Yes. Email us your PO and we check it against your quote before we ship. Public schools and districts can pay 30 days after delivery, once we have verified the PO. Private schools and daycares pay before shipping."),
        ("What paperwork can you send?", "A formal quote and a W-9. If your office needs something else to set us up as a vendor, tell us in the form."),
        ("Is shipping included?", "Yes. The quote total includes standard shipping to one address in the contiguous United States."),
        ("Can we pay with Title III or other program funds?", "Your district decides what each fund can cover. Bilingual classroom materials may be eligible. We can describe the products on the quote in the way your office needs."),
        ("Are you tax-exempt friendly?", "Yes. Send us your exemption certificate with the PO."),
        ("Can we see one first?", "Yes. Tick the sample box in the form. We have a limited number of free samples for schools."),
    ]
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)
    return f"""
<section class="hero"><div class="wrap hero-grid school-hero">
  <div>
    <span class="kicker">For schools and districts</span>
    <h1>Talking workbooks for bilingual classrooms</h1>
    <p class="lede">Children press, listen, write and wipe clean, in Spanish and English. No tablet and no Wi-Fi needed.</p>
    <div class="hero-actions"><a class="btn btn-lg" href="#quote">Get a school quote</a><a class="btn btn-ghost btn-lg" href="#packs">See classroom packs</a></div>
    <p class="note">Purchase orders accepted. Shipping included in your quote.</p>
  </div>
  <img class="school-hero-img" src="{book}/8.jpg" alt="Gufino Bilingual Learning Word E-Book with markers and eraser, closed and open" width="800" height="800">
</div></section>

<section class="section"><div class="wrap story">
  <img src="{hero2}/2.jpg" alt="A child writing in the Preschool Hero workbook with an adult" loading="lazy" width="800" height="800">
  <div>
    <h2>Made for practice, again and again</h2>
    <ul class="checks">
      <li>More than 150 words, 10 songs and a quiz mode</li>
      <li>One button switches between Spanish and English</li>
      <li>Handwriting pages wipe clean for the next student</li>
      <li>Markers, eraser and 3 AAA batteries included</li>
      <li>Volume control, and it switches itself off when not in use</li>
      <li>For ages 3 and up: a good fit for PreK and kindergarten centers</li>
    </ul>
  </div>
</div></section>

<section class="section alt" id="packs"><div class="wrap">
  <div class="section-head"><h2>Classroom packs</h2></div>
  <div class="grid pack-grid">{cards}</div>
</div></section>

<section class="section"><div class="wrap">
  <h2>How ordering works</h2>
  <ol class="steps">
    <li><strong>Ask for a quote</strong><span>Tell us what you need and where it goes.</span></li>
    <li><strong>Get your quote</strong><span>We email a PDF quote and W-9 within one business day.</span></li>
    <li><strong>Send your PO</strong><span>Your quote stays valid for 60 days while it gets approved.</span></li>
    <li><strong>Receive your order</strong><span>We ship it, then send the invoice.</span></li>
  </ol>
</div></section>

<section class="section alt" id="quote"><div class="wrap quote-wrap">
  <div>
    <h2>Get a school quote</h2>
    <p>Fill this in, or email <a href="mailto:{email}">{email}</a> with the same details. <em>¡Hablamos español!</em></p>
  </div>
  <form class="quote-form" id="school-quote" data-email="{email}">
    <label>Your name<input name="Name" autocomplete="name" required></label>
    <label>Work email<input name="Email" type="email" autocomplete="email" required></label>
    <label>School or district<input name="School" autocomplete="organization" required></label>
    <label>City and state<input name="City and state" required></label>
    <label>What do you need?<select name="Pack" id="pack">{options}</select></label>
    <label>How many?<input name="Quantity" type="number" min="1" inputmode="numeric" required></label>
    <label class="full">Anything else? (optional)<textarea name="Notes" rows="3"></textarea></label>
    <label class="full check"><input type="checkbox" name="Sample" value="Yes"> We'd like to see a sample first</label>
    <button class="btn btn-lg full" type="submit">Prepare my request</button>
    <p class="note full" id="quote-msg" role="status">This opens your email app with the request ready to send.</p>
  </form>
</div></section>

<section class="section"><div class="wrap prose">
  <h2>Questions from purchasing offices</h2>
  <div class="faq">{faq}</div>
</div></section>
<script>
(function(){{
  var f=document.getElementById("school-quote"),p=document.getElementById("pack");
  document.querySelectorAll("[data-pack]").forEach(function(a){{a.addEventListener("click",function(){{p.value=a.dataset.pack;}});}});
  f.addEventListener("submit",function(e){{
    e.preventDefault();
    var b=[];new FormData(f).forEach(function(v,k){{if(v)b.push(k+": "+v);}});
    location.href="mailto:"+f.dataset.email+"?subject="+encodeURIComponent("School quote request: "+f.elements["School"].value)+"&body="+encodeURIComponent(b.join("\\n"));
    document.getElementById("quote-msg").textContent="If your email app didn't open, send these details to "+f.dataset.email+".";
  }});
}})();
</script>"""
