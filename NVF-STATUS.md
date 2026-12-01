# North Valley Fitness funnels: status and next steps

Last updated: 2026-12-01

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

## Call log

### 1 Dec 2026: Rich & Tom internal call

- The Black Friday offer is still **not live** (funnel page is up, but the Meta campaign is paused).
- Jon says he uploaded new funnel videos, but a check shows the files haven't changed (still the 1 Nov versions), so this is **not done**.
- Still waiting on the Black Friday ad creative.
- Only the Starter Pack is running. No word from Jon, Mike or the club managers.
- Jon is back this week; Rich has a call with him. Offer was due to end **14 Dec**: confirm whether it's extended given the late launch.
- Nothing needed from Tom.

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
