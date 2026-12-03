# North Valley Fitness funnels: status and next steps

Last updated: 2026-12-03

## Where the real build is

- Code: `Tommy0550/nvf` (this repo is an early mock-up and is no longer used).
- Hosting: Cloudflare Worker `nvf`; every push to `main` of `Tommy0550/nvf` deploys.
- Starter Pack: `src/clients/nvf.ts`, preview https://nvf.elevate-pages.com
- Black Friday: `src/clients/nvf-bf.ts`, preview https://nvf-bf.elevate-pages.com
- Videos: Cloudflare R2 bucket `nvf`. Upload page: https://nvf-bf.elevate-pages.com/upload
  (Black Friday files named `bf-landing` and `bf-thanks`).
- Leads: Zenoti guest + note + 24h opportunity, and an email to the club (cc Mike, Jonathon, Rich).

## People (spelling)

- **Jon** (spelled J-O-N, never "John"): NVF team member who records the funnel and ad videos.
- **Mike**: NVF owner / decision maker on offers.

## Black Friday offer (confirmed by Mike, Nov 2026)

- 12 months for the price of 10, paid in full: Basic $499, Lifestyle $699.
- Membership starts the day they buy. No free time until January.
- Funnel videos hidden and Meta campaign paused until Jon re-records the videos.
- End date: 14 December 2026 (Mike told Jon; Jon confirmed to Rich on 3 Nov). Awaiting Mike's confirmation given the pause; not yet shown on the page.

## Account learnings

- **Get offers signed off by Mike in writing before building anything.** The Black Friday offer was agreed with Jon, launched, then changed by Mike, which meant a pause, hidden videos and a re-shoot.
- **Keep prices and dates out of videos where possible.** Put them in the ad text and on the page instead, so an offer change doesn't mean new videos.
- **One missing creative can stall a whole campaign.** Black Friday had no image ads to fall back on, so the pause lost days of the offer window.
- **Budget:** target spend is **$3,000/month**. Budget was split between Black Friday and the Starter Pack, so the Black Friday pause meant **November underspent by about $500**. Starter Pack budget has been raised to get back near target, so expect a lift in Starter Pack leads.
- **Cost per lead** is around **$14** across the board (late Nov 2026).
- **Video uploads:** files must be named exactly `bf-landing` / `bf-thanks` on the Black Friday upload page. Check uploads by file size and recording date: the old 1 Nov files are 42,699,193 and 33,037,974 bytes.
- **Starter Pack needs more creative variety.** Only 1-2 club-agnostic videos so far. Plan: club-specific ads, a "test drive" angle (joining without trying is like buying a car without a test drive), club features, member testimonials, hooks from real DMs/comments, and "why NVF is better" angles, all ending with the $20 / 5 days / 3 clubs / free PT call to action.
- **We're being compared on price (Dec 2026).** Many Facebook Messenger DMs compare the $20 Starter Pack with Planet Fitness and other gyms: "for $20 a month I get every Planet Fitness nationwide." A $20 headline invites a like-for-like price comparison, and people may read it as a monthly fee rather than a 5-day trial. Move the message away from price and towards **try before you buy**, the **amenities other gyms don't have**, the **free PT session** and the **3 local clubs**. Make it clear on the ads and funnel that it's a **5-day trial**, not a monthly price. Need from Jon: each club's standout amenities, and a standard reply for these DMs. Don't name competitors in ads.
- **Frontline feedback matters:** keep asking the clubs whether they're reaching leads, what leads say, and how many buy, so the ads and funnel can be adjusted.

## Call log

### 1 Dec 2026: Rich & Tom internal call

- The Black Friday offer is still **not live** (funnel page is up, but the Meta campaign is paused).
- Jon says he uploaded new funnel videos, but a check shows the files haven't changed (still the 1 Nov versions), so this is **not done**.
- Still waiting on the Black Friday ad creative.
- Only the Starter Pack is running. No word from Jon, Mike or the club managers.
- Jon is back this week; Rich has a call with him. Offer was due to end **14 Dec**: confirm whether it's extended given the late launch.
- Nothing needed from Tom.

### 3 Dec 2026: Rich & Jon call (planned)

- Jon back from Bali. Agenda: offer change recap, funnel videos (still the old 1 Nov files as of 3 Dec), ad creatives, proposal to pivot Black Friday to a **Christmas offer running to 31 Dec**, budget update, club follow-up and feedback.

## Who has Cloudflare access

- Tom (on holiday).
- **Jane** can get into the Cloudflare account that holds `elevate-pages.com`.

## Go-live checklist

Done (Nov 2026): both funnels are live on join.northvalleyfitness.com.

1. [x] NVF adds the DNS record: `CNAME join -> clients.elevate-pages.com` (DNS only / grey cloud).
2. [x] **Rich sends Jane the instructions below** (can be done before or after step 1).
3. [x] Hostname shows Active in Cloudflare.
4. [x] Test both funnels on the real domain with a TEST lead:
   - https://join.northvalleyfitness.com (Starter Pack)
   - https://join.northvalleyfitness.com/nvf-bf (Black Friday)
5. [x] Point the Meta ads at the live addresses.

## Instructions to send Jane

> Hi Jane, thanks for helping with this. It takes about 2 minutes:
>
> 1. Log in at https://dash.cloudflare.com and click **elevate-pages.com**.
> 2. In the left menu, click **SSL/TLS**, then **Custom Hostnames**.
> 3. If `join.northvalleyfitness.com` is already listed, you're done. Just tell me its status.
> 4. If not, click **Add Custom Hostname**, type `join.northvalleyfitness.com`, leave everything else as it is and click **Add**.
> 5. If Cloudflare asks you to enable "Cloudflare for SaaS" first, or asks to set a "fallback origin", stop and send me a screenshot.
>
> Once North Valley's DNS record is in, the status turns **Active** on its own. Please send me a screenshot of that page when you're done. Thanks!

## Open items

- Black Friday: confirm the free PT session, the offer end date, and whether the form should ask Basic or Lifestyle.
- Meta ad creatives from NVF.
- NVF to confirm every lead in the leak spreadsheet has been called.
- Where the team finds leads in Zenoti: guest check-in, searched by the lead's email (found on the Jon call). Opportunities search is the backup.
