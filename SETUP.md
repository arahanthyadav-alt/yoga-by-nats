# Yoga by Nats — setup guide

Everything on the site works today. These optional steps switch on the extra features.
All settings live in one place: the `CONFIG` block near the top of the script in `index.html`.

## 1. Contact details (do this first)
In `CONFIG`, fill in:
- `whatsapp`: country code + number, digits only, e.g. `"919876543210"`
- `instagram`: handle without @
- `email`

## 2. Save every lead to a Google Sheet + send the 7-day plan email
1. Create a new Google Sheet called "Yoga by Nats leads".
2. In the sheet: **Extensions → Apps Script**. Delete what's there and paste in all of `leads.gs`.
3. At the top of the script, set `NATS_EMAIL` (and `WHATSAPP` if you like). Save.
4. Run `testPlanEmail` once, and approve the permissions it asks for. Check your inbox.
5. **Deploy → New deployment → Web app**. Execute as: **Me**. Who has access: **Anyone**. Deploy.
6. Copy the web app URL (ends in `/exec`) into `CONFIG.sheetUrl`.

The booking form then saves each lead to the "Leads" tab, emails Natasha, and offers visitors a free
7-day starter plan for their avatar by email.

## 3. Booking calendar (optional)
Create a free account at cal.com or calendly.com with a 20-minute "Free consultation" event.
Put the booking link in `CONFIG.calLink`. "See open slots" and "Pick a time" buttons appear.

## 4. Visitor stats (optional, free, no cookie banner needed)
Sign up at goatcounter.com, pick a code (e.g. `yogabynats`), and put it in `CONFIG.goatcounter`.
You'll see visits plus these events: quiz-start, quiz-result-<element>, share-link, save-card,
calendar-click, lead-submit.

## 5. Photos and testimonials
- Photo: add a file such as `photos/nats.webp` (portrait, about 1000×1250, under 200 KB) and set `CONFIG.photo`.
- Testimonials: add real quotes to `CONFIG.testimonials`, e.g.
  `[{quote:"My back pain is finally manageable.", name:"Priya", detail:"1:1 student, 6 months"}]`.
  The "What students say" section appears automatically.

## 6. Your own domain (optional)
1. Buy the domain (e.g. yogabynats.com) from any registrar.
2. In the GitHub repo: **Settings → Pages → Custom domain**, enter it and save. Tick "Enforce HTTPS".
3. At the registrar, add the DNS records GitHub shows you (four A records + a `www` CNAME to
   `arahanthyadav-alt.github.io`).
4. Replace `https://arahanthyadav-alt.github.io/yoga-by-nats/` with the new address in `index.html`,
   `a/*/index.html`, `robots.txt`, `sitemap.xml` and `leads.gs`.

## Share links
Each result has its own link, e.g. `/a/water/`, which shows that avatar's preview card on
WhatsApp and Instagram. People who open it are taken to the quiz and, when they finish,
see a "You + friend" comparison.
