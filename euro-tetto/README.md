# Euro Tetto

EURO TETTO S.R.L. (CUI 45421905), Boldești-Scăeni, Prahova: metal roof tiles, metal fences, gutters, roof and fence installation; authorised Caretta distributor. Website https://eurotetto.eu/, Facebook page "Euro Tetto" (103983255618115). Added on 24 Nov 2026.

**Before publishing:**
- Phone numbers are written as `[TELEFON]` (his customer number, from his site) and `[TELEFON_TOMA]` (Toma's number, on the lead form) because this repo is public. [TELEFON] is used below (confirmed on his site). The site also shows [TELEFON_2] once; confirm with him.
- Area: **all of Romania** (Toma, 25 Nov 2026). Budget: **15 lei/day** (Toma, 25 Nov 2026).
- Overlap: Acoperișul tău perfect and HRL also target all of Romania. Split by type of work: Euro Tetto ads are about metal tiles, fences and gutters (new work), not leaks or repairs.
- Phone on the lead form (ending text and call button): **Toma's number, `[TELEFON_TOMA]`** (Toma, 25 Nov 2026), so leads reach Toma first. The page, Instagram and WhatsApp links keep his own [TELEFON].
- Images: Toma confirmed (24 Nov 2026) that the photos from eurotetto.eu may be used in the ads.
- Claims: only what his site says ("distribuitor autorizat Caretta", "livrare rapidă", "garanție extinsă").

## Brand

Files are in `brand/`. `sursa-brand.html` is the source; render it with Playwright (screenshot of `#logo .logo`, `#logoalb .logo`, `#profil`, `#coperta`).

| File | Use |
|---|---|
| `profil-1080.png` | Profile picture on Facebook, Instagram and WhatsApp Business (1080×1080, safe for the round crop) |
| `coperta-facebook-1640x624.png` | Facebook cover (text kept in the centre for the mobile crop) |
| `logo.png` / `logo-alb.png` | Logo for light / dark backgrounds, transparent |
| `simbol.svg` / `simbol-fundal-inchis.svg` | The symbol alone, as a vector |

**The symbol:** a roof line over a fence: his two products in one mark. Drawn as shapes, so the SVGs need no font.

**Colours:** graphite `#1F2A33`; brick red `#A3241C` on light backgrounds, `#E0533F` on dark ones; white. **Font:** Archivo (Black 900 for "EURO TETTO", Bold 700 for "ACOPERIȘURI · GARDURI").

## Facebook page (new, made by Toma)

**Created 25 Nov 2026: "Euro Tetto", page ID 1412430991961574.** Toma is the only admin; the page is visible to the ad tools.

He asked Toma (24 Nov 2026) to make a fresh Facebook page and Instagram account. His old page "Euro Tetto" (103983255618115) stays as it is; ask him later whether to keep it, hide it or let it be.

**Create it:** from Toma's Facebook profile → **Pagini → Creați o pagină nouă**. Then add the page to the business partner's Business Suite, so it can be used with ad account 1448702690687230. Once he has a Facebook account of his own, add him as admin too, so the page is also his.

| Field | Text |
|---|---|
| Page name | Euro Tetto |
| Category | Roofing Service (*Serviciu de acoperișuri*), plus Building Materials Store and Contractor |
| Username | `eurotetto` (if taken: `eurotetto.ro`, then `eurotetto.prahova`) |
| Bio (max 101 characters; this one is 98) | `Țiglă metalică, garduri metalice și jgheaburi, cu montaj. Distribuitor autorizat Caretta. Prahova.` |
| Address | Showroom on DN1A, Boldești-Scăeni, Prahova (ask him for the exact number) |
| Phone | [TELEFON] |
| Website | https://eurotetto.eu/ |
| Email | contact@eurotetto.eu |
| Button | Send WhatsApp message (*Trimiteți mesaj pe WhatsApp*), number [TELEFON] |

**Details / About:**
```
Euro Tetto: țiglă metalică, garduri metalice și sisteme de jgheaburi, cu montaj.

Ce facem:
• Țiglă metalică pentru acoperiș
• Garduri metalice
• Sisteme de jgheaburi și burlane
• Montaj acoperiș și gard

Distribuitor autorizat Caretta.
Showroom: DN1A, Boldești-Scăeni, Prahova.

Cereți o ofertă pe WhatsApp: wa.me/[TELEFON]
```

## Instagram (new, made by Toma)

1. In the Instagram app: **Creați un cont nou**. Use an email Toma controls for now (Instagram sends a code), or contact@eurotetto.eu if he passes on the code. Change it to his email when you hand it over.
2. Settings → **Tip de cont și instrumente → Treceți la un cont profesional → Afacere**, category **Roofing Service**.
3. Link it to the new page: Business Suite → Settings → **Conturi Instagram → Conectați**.
4. Check that it appears for the ad account (Claude can check with the ads tools).

| Field | Text |
|---|---|
| Name | Euro Tetto |
| Username | **`eurotetto.ro`** (created 25 Nov 2026; `eurotetto` and `euro.tetto` were taken) |
| Category | Roofing Service |
| Profile picture | his logo (ask him for it) |
| Link | `https://wa.me/[TELEFON]`, titled `Cereți ofertă pe WhatsApp` (second link: `https://eurotetto.eu/`) |

**Bio** (max 150 characters; this one is 134):
```
🏠 Țiglă metalică · Garduri metalice · Jgheaburi
🔧 Montaj acoperiș și gard
✅ Distribuitor autorizat Caretta
📍 Boldești-Scăeni, Prahova
```

## Meta lead form (Instant Form)

Built from `../playbooks/meta-lead-form.md`. Create it in **business.facebook.com → All tools → Instant forms → Create form**, on the **Euro Tetto** page (Toma can do it once the page is shared with his business partner). Accept the Lead Ads Terms if Meta asks.

| Setting | Value |
|---|---|
| Form name | `Euro Tetto · Ofertă rapidă` |
| Type | **More volume** (*Volum mai mare*) |
| Intro | Off. If Meta insists: ad image + headline `Ofertă gratuită în 5 secunde`, no description |
| Language | Romanian |
| Sharing | Restricted |

**Questions description:**
```
✅ Gratuit și fără obligații
✅ Numele și telefonul sunt deja completate
👉 Alegeți o variantă și apăsați Trimiteți
```

**Questions:**
1. Multiple choice, `Cu ce vă putem ajuta?`:
   - `Acoperiș nou sau înlocuire`
   - `Gard metalic`
   - `Acoperiș și gard`
   - `Jgheaburi și burlane`
2. Prefill: **Full name**, **Phone number**, **City** (*Oraș*). He works nationally, so the town matters; it is prefilled, so it costs no typing. Nothing else.

**Privacy policy:** text `Politica de confidențialitate`, link `https://ctoma0915-bit.github.io/Business-grower/euro-tetto/confidentialitate/`

**Ending screen:**
- Headline: `Gata! Am primit cererea ✅`
- Description: `Vă sunăm noi în cel mai scurt timp, de pe [TELEFON_TOMA]. Nu mai trebuie să faceți nimic.`
  (Switch to "astăzi" only if he really calls the same day.)
- Button: **Call business**, text `Sunați-ne acum`, number `[TELEFON_TOMA]`

**Form ID: 2967181710302655** (published by Toma, 25 Nov 2026).

**Ad text ending** (same promise as the form):
```
👉 Apăsați „Obțineți ofertă”: numele și telefonul se completează singure. Durează 5 secunde, gratuit și fără obligații.
```

## Ads

Images are in `reclame/` (1080×1350; `sursa.html` regenerates them). The photos are from eurotetto.eu (Caretta product images); Toma confirmed on 24 Nov 2026 that they may be used. Replace them with his own job photos when he sends some.

| # | Image | Photo | Headline on image |
|---|---|---|---|
| 1 | `reclama-1-acoperis-si-gard.png` | Roof tiles and fence panels | Acoperiș și gard, de la același furnizor. |
| 2 | `reclama-2-asortate.png` | Brown roof, horizontal fence | Gardul și acoperișul, în aceeași culoare. |
| 3 | `reclama-3-acoperis-nou.png` | Red roof | Acoperiș nou din țiglă metalică. |
| 4 | `reclama-4-montaj.png` | Dark roof, vertical fence | De la acoperiș până la gard. |

**In Meta (25 Nov 2026): published and ACTIVE on 25 Nov 2026 with Toma's OK; ads were in Meta's review ("in process") right after publishing.**
- Campaign `Euro Tetto · Formular · Toată țara` (120249832161660133): Leads, 15 lei/day at campaign level.
- Ad set `Euro Tetto · România · Formular` (120249832163070133): all of Romania, 25+, Advantage+ audience and placements, optimized for leads on the form, page 1412430991961574 + Instagram `eurotetto.ro`.
- Ads (button "Obțineți ofertă" → form 2967181710302655): ET 1 Acoperiș și gard (120249832176240133), ET 2 Asortate (120249832176480133), ET 3 Acoperiș nou (120249832176750133), ET 4 Montaj (120249832177020133).
- Check cost per request after 3 days; pause weak ads, never delete them.
- 28 Nov 2026: ET 5 Țiglă metalică (120249894897160133) and ET 6 Gard metalic (120249894897220133) added as **drafts** in the same ad set (not published, no spend). Images `reclame/reclama-5-tigla-metalica.png` and `reclama-6-gard-metalic.png`. Publish only with Toma's OK.
- 28 Nov 2026 check: no delivery errors, no rejected ads. ET 1: 42.54 lei, 3 leads (14.18 lei/lead); ET 3: 7.59 lei, 0; ET 4: 1.69 lei, 0; ET 2: 0.70 lei, 0. None meets the pause rule.
- Social media kits: `social-media.md`.

**New form (3 Dec 2026): `Euro Tetto · Ofertă confirmată`, ID 1895108291520774.** Higher intent; questions: job type, timing, building (owner / new build / firm / for someone else); prefill name, phone, city.
- Drafts on the new form (not published, no spend): ET 1b (120249965152590133), ET 2b (120249965152700133), ET 3b (120249965152890133), ET 4b (120249965152980133). ET 5 and ET 6 drafts switched to the new form. Ad text last line: "…alegeți 3 răspunsuri și trimiteți. Gratuit și fără obligații."
- Plan with Toma's OK: publish the b-ads, then pause ET 1–4 once the b-ads deliver (never delete). Budget unchanged.

**Area (3 Dec 2026, Toma):** only Brașov, Buzău, Ialomița, București, Ilfov, Prahova and Dâmbovița. Ad set targeting set to these 7 counties, Meta location expansion off. This replaces the earlier "whole country".
- 3 Dec 2026: ET 1b–4b published with Toma's OK (in Meta review). Next: pause ET 1–4 once the b-ads deliver. ET 5 and ET 6 stay drafts.
- 3 Dec 2026 (evening): ET 1b–4b approved and delivering, so ET 1–4 were paused (not deleted), as Toma approved. All leads now go through form 1895108291520774.
