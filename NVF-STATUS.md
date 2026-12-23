# North Valley Fitness funnels: status and next steps

Last updated: 2026-12-04

## Key contacts and lead email addresses
- Stockton club: stockton@northvalleyfitness.com
- Manteca club: manteca@northvalleyfitness.com
- Modesto club: modesto@northvalleyfitness.com
- Mike (owner): mike@northvalleyfitness.com
- Jon (marketing contact, spelled "Jon"): jonathon@northvalleyfitness.com
- Every lead email goes from leads@elevate-pages.com to the club the person picked, CC Mike, Jon and Rich (rich@elevate-digital-solutions.com). Set in src/clients/nvf.ts (Tommy0550/nvf).

## How Rich tracks actions

- A daily Slack sweep runs every weekday at 08:12 UK from Rich's Gibbon session. It reads all client channels and Outlook meetings, suggests replies, and keeps the to-do lists.
- **NVF actions live in `Gibbon-EU-UK/context/all-clients-todo.md`** (branch `claude/festive-fermi-umdmnk`). When an action is given or confirmed done in an NVF chat, remind Rich to add or tick it there.
- **Never post in Slack on Rich's behalf.** Draft messages only.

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

## Christmas offer (live 4 Dec 2026, replaces Black Friday)

- **Approved by Mike by email, 3 Dec 2026:** "aligned on the updated holiday promo but it will be live until December 31."
- Same deal: 12 months for the price of 10, paid in full (Basic $499 / Lifestyle $699), membership starts the day they buy.
- Funnel switched to Christmas wording on 4 Dec, with "Offer ends December 31" and a live countdown (ends 31 Dec 23:59 California time). Still at `/nvf-bf/` so existing links work.
- Lead emails and Zenoti notes now say **"Christmas membership"**.
- Videos still hidden. Waiting on Jon's Christmas landing video, thank-you video and Meta ads, which he sends in Slack and Rich uploads.
- Free PT session: **assumed OK** (Rich, 4 Dec). Mike hasn't objected and it was already part of the offer.
- **Christmas styling (live 4 Dec):** sticky red promo bar ("Lock in your 2027 gym membership: 12 months for the price of 10. Our Christmas gift to you. Merry Christmas!") with Santa and a countdown; Santa's sleigh, snow and trees on the first section; tinsel between sections, on both the landing and thank-you pages. Set by `season` in `nvf-bf.ts`. Remove it after Christmas.
- Page wording: "Christmas special" and "Lock in your 2027 membership" (not "Christmas membership"). Lead emails still say "Christmas membership" (`offer.leadName`).
- Start date is spelled out everywhere: **the 12 months start the day they pay** (buy tomorrow, starts tomorrow).
- **To check with Jon:** the club cards on both funnels list Pool, Recovery room, Turf and Group classes at **all three** clubs (from Tom's setup), but Jon says amenities differ by club. Correct `nvf.ts` once he sends the list.

### Christmas Meta ad copy (approved by Rich, use when Jon's ads arrive)

**Primary text**
> 🎄 CHRISTMAS at North Valley Fitness 🎄
> Get 12 months for the price of 10. That's 2 months FREE.
> ✅ Basic $499 or Lifestyle $699, paid in full
> ✅ All 3 clubs: Manteca, Modesto & Stockton
> ✅ Start training the day you join
> ⏰ Ends December 31
> Claim yours in 60 seconds. Nothing to pay online, we'll call you. 👇

**Headlines:** 12 Months for the Price of 10 · Christmas Offer: 2 Months Free · A Full Year From $499 · Ends Dec 31: Claim Yours

**Description:** Basic $499 · Lifestyle $699 · Ends Dec 31

### Filming formats
- **Meta ads:** filmed **upright** (vertical) on a phone.
- **Funnel page videos (landing and thank-you):** filmed **landscape** (sideways).
- Jon sends files in Slack and Rich uploads them (names `bf-landing` / `bf-thanks`).

## Black Friday offer (confirmed by Mike, Nov 2026, superseded by the Christmas offer)

- 12 months for the price of 10, paid in full: Basic $499, Lifestyle $699.
- Membership starts the day they buy. No free time until January.
- Funnel videos hidden and Meta campaign paused until Jon re-records the videos.
- End date: 14 December 2026 (Mike told Jon; Jon confirmed to Rich on 3 Nov). Awaiting Mike's confirmation given the pause; not yet shown on the page.

## Club amenities (from Jon, 8 Dec 2026)

**Amenities and classes vary by club AND by membership level. Confirm tier access before claiming any amenity in ads or on the funnel.**

| Club | Amenities and classes |
|---|---|
| **Stockton** | Indoor pool, indoor turf, bootcamp, spin, yoga, hot yoga, hot stretch, personal training, saunas, Jacuzzi, massage chairs |
| **Modesto** | Recovery center, compression boots, massage chairs, cold plunges, red light therapy, saunas, posing room, boxing, Zumba, bootcamp |
| **Manteca** | Bootcamp, stretch classes |

- Club cards fixed 9 Dec. Tier access confirmed by Mike (see Membership levels below).

## Membership levels and Starter Pack terms (Mike, 9 Dec 2026)

- **Starter Pack:** $20 + $5 card fee. The **$20 is applied to membership** if they join. Includes 5 days at **all 3 clubs**, classes, a **30-minute session with a trainer** and **1 recovery session at Modesto**. Name stays "Starter Pack" (not "VIP Starter Pass", not $25).
- **Basic ($499 Christmas):** **home club only.**
- **Lifestyle ($699 Christmas):** all 3 clubs, pool, dry sauna, classes, and access to a coach for nutrition and programming.
- **Not included in either:** cold plunge, red light therapy, infrared saunas.
- Both funnels updated and live 9 Dec (club cards now show real per-club amenities; Basic vs Lifestyle FAQ added).
- **Never say "all three clubs" for Basic** in ads, scripts or funnels.

## Account learnings

- **Get offers signed off by Mike in writing before building anything.** The Black Friday offer was agreed with Jon, launched, then changed by Mike, which meant a pause, hidden videos and a re-shoot.
- **Keep prices and dates out of videos where possible.** Put them in the ad text and on the page instead, so an offer change doesn't mean new videos.
- **One missing creative can stall a whole campaign.** Black Friday had no image ads to fall back on, so the pause lost days of the offer window.
- **Budget:** target spend is **$3,000/month**. Budget was split between Black Friday and the Starter Pack, so the Black Friday pause meant **November underspent by about $500**. Starter Pack budget has been raised to get back near target, so expect a lift in Starter Pack leads.
- **Cost per lead is rising: about $12 → $14 (late Nov) → about $20 (early Dec 2026).** Likely creative fatigue: the same 1-2 Starter Pack videos are shown repeatedly across the radius around the clubs. Fresh, varied creative is the fix.
- **Starter Pack sign-ups have gone up since the funnels launched.** It's easier than navigating the website or coming into the club: enter details, get a call. Next focus: getting trial members to **stay** after the 5 days.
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

### 3 Dec 2026: Rich & Jon call (Teams failed, no recording; from Rich's memory)

**Club differences (Jon), details to confirm:**
- Stockton is the biggest club in its area, with less competition nearby.
- Of Modesto and Manteca, one is surrounded by competing gyms and the other much less so. **Which one: TBC.**
- Amenities differ by club: one club has almost none, another has several. A pool, red light therapy and saunas are only at some clubs. Rich thinks Stockton may have the most. **Exact list per club: TBC from Jon.**
- Members can use all 3 clubs, so amenities at any club are a selling point for everyone.

**Trading:** clubs have been quiet, but Starter Packs are going OK and numbers are up since the funnels launched.

**Starter Pack creative (requested from Jon / the team):**
- "Why wait for the new year? Start today." / "Beat the New Year rush."
- Test drive: "You wouldn't buy a car without a test drive. Why sign a yearly contract or pay monthly dues without trying the gym for 5 days?"
- Gym confidence: people on social say they don't feel confident or comfortable going to a gym. (Hook ideas also in Rich's F5 bot reports.)
- Club tours showing each club's features and amenities.
- Positive member and community comments as static ads or within ads.
- "What made you choose NVF / what do you like most?" member videos (as done before).
- Transformations: PTs interview clients about their results.
- **Transformation programme idea:** at a PT client's first session, record goals, weigh-in and photos from 4 angles (face cropped or blurred if they prefer), with check-ins every 2-4 weeks, kept private. When they reach their goal, offer e.g. a free month in exchange for using their story and photos. Positioning: "Not just a gym, a community of transformation. Our members get results." This makes price comparisons irrelevant.
- **Caution:** Meta's ad rules restrict before-and-after images (especially for weight loss), so use before/after photos on organic social and the funnel page, and use stories and testimonials in paid ads. Get written consent from every member featured.

**Christmas offer proposal (needs Mike's written sign-off):**
- Rebrand the paused Black Friday funnel as a **Christmas offer**, running to **24 Dec** or the last staffed day before Christmas.
- Jon re-records with a Santa hat: new landing video, new thank-you video, new Meta ads.
- Mike to confirm the offer and T&Cs by email before anything goes live.

**Budget:** November spend was just over **$2,500** against the **$3,000** target, because of the Black Friday pause. Starter Pack budget increased to compensate.

**Standing out (ideas for Mike and Jon):**
- PT-led content, special classes, member bonuses, perks outside the gym, member meetups, VIP events, a monthly members' hike followed by drinks.
- Bring back amenity content.
- **Hyrox:** Jon raised possibly working with Hyrox. Rich's view: it's a first-mover game, so do it before the competition does.

**Questions for the clubs:** how are they getting on with leads, what do leads say on the phone, roughly how many buy, and how many stay after the 5 days?

**Follow-up (3 Dec):** Rich emailed Mike and Jon the summary: Christmas offer sign-off request (to 24 Dec or last staffed day), fresh Starter Pack ads, standing out from Planet Fitness, budget, and questions for the front desk teams. **Waiting on:** Mike's sign-off (offer, end date, T&Cs) and Jon's amenities list per club.

**Rich off Thu 10 and Fri 11 Dec, back Mon 14 Dec.** Urgent items go to the NVF marketing Slack channel, where Tom covers.

### 7 Dec 2026: Monday check-in

- Christmas funnel videos: **still the old 1 Nov files** (42,699,193 / 33,037,974 bytes). Nothing new uploaded, so videos stay hidden.
- Waiting on Rich: whether Jon has sent the Christmas ad videos, funnel videos, new Starter Pack ads and amenities list in Slack.
- Rich off Thu 10 and Fri 11 Dec; anything needed by Wed 9th.
- Jon sent scripts: 5 Christmas ads, 3 Starter Pack ads, landing and thank-you videos. Rich sent back the agreed edits: add the Dec 31 end date and "starts the day you join", "Christmas special" not "Christmas membership", "all three clubs", and the funnel scripts approved as written.
- **Watch out:** Jon's Starter Pack scripts said **"VIP Starter Pass, $25, credited to the joining fee"**. Rich believes it's still **$20**; Jon asked to fix the scripts, or get Mike's written confirmation if $25 is real (in which case the funnel needs updating). Check the videos say $20 before they run.

### 7 Dec 2026: Christmas ads updated

- Rich has changed the Meta campaign from Black Friday to **Christmas**: new primary text and headlines matching Mike's offer (12 for 10, starts the day they pay, ends Dec 31). Ads point at https://join.northvalleyfitness.com/nvf-bf/ (URL unchanged).
- **Only thing left:** Jon's Christmas funnel videos. When they arrive, upload as `bf-landing` / `bf-thanks`, then remove `hidden: true` in `nvf-bf.ts`.

### 8 Dec 2026: Rich & Tom internal call

- Rich emailed Jon on 7 Dec. Still waiting on the Christmas funnel videos.
- The Meta Christmas campaigns are **built and in drafts**, so NVF is basically ready to go.
- If Jon sends the videos on Thu 10 or Fri 11 Dec (Rich off), add them to the funnel straight away.
- At launch, **move budget from the Starter Pack to the Christmas campaigns**, then launch.

**Actions**
- **Jon:** send the Christmas funnel videos (landscape: landing + thank-you).
- **On receipt (owner TBC; presumably Tom while Rich is away):**
  1. Upload at nvf-bf.elevate-pages.com/upload as `bf-landing` (landing) and `bf-thanks` (thank-you).
  2. Switch the videos on: remove `hidden: true` from both videos in `src/clients/nvf-bf.ts` (Tommy0550/nvf) and push to `main`. A Claude session can do this step.
  3. Check https://join.northvalleyfitness.com/nvf-bf/ and /nvf-bf/thanks/ show the new videos.
  4. Move Starter Pack budget to the Christmas campaigns, then launch them from drafts.

### 9 Dec 2026: performance flag

- Only the **Starter Pack** campaign is running; the Christmas campaign is still off (waiting on Jon's videos).
- Starter Pack **cost per result ~$28** (was ~$12, then ~$20). Likely causes: creative fatigue, plus a growing number of Meta comments and Messenger chats comparing our $20 trial with Planet Fitness's $20 monthly membership.
- Actions: reply to comments ("5-day trial, not a monthly fee; your $20 goes towards membership"), add a "this isn't a $20/month membership" primary text, and make Jon's new Starter Pack videos urgent too. Rich to share comments/DMs (Meta Business Suite → Inbox) for theme analysis.

### 9 Dec 2026: ad comments flagged to NVF

- Rich emailed Mike and Jon (cc Tom) and posted in the NVF Slack, with screenshots of the Starter Pack ad comments: unanswered questions (location, monthly cost, child care, basketball), price comparisons (Planet Fitness, Crunch), complaints (Manteca cleanliness and equipment, rags not paper towels, management, trainer changes), and abusive/offensive comments (incl. one about Hispanic members).
- Positioned as found while investigating CPL ~$12 → ~$28. **Comment and DM management sits with NVF's team, not Elevate.** We suggested reply scripts, hiding rules, a daily check, and content (club walkthroughs, meet the trainers, member stories, cleaning).
- Raised Manteca cleanliness with Mike as an operations issue.
- Recovery session at Modesto **is** part of the 5-day Starter Pack (Mike, 9 Dec).
- Waiting on: NVF replies, Jon's Christmas and Starter Pack videos.

### 11 Dec 2026: ad structure plan

- If Meta cost per lead is still trending towards **~$30** on Mon 14 Dec, Rich will restructure **both** the Christmas and Starter Pack campaigns: **one video per ad** (individual ads in each ad set) instead of multi-media ads with several videos in one ad. That shows which video actually performs. Reminder set for Mon 14 Dec, 10am UK.

### 14 Dec 2026: Monday check

- Christmas funnel videos: **still the old 1 Nov files**, nothing new uploaded. No new Starter Pack videos either.
- Meta cost per lead still rising on **both** campaigns (per Rich). Orbit Deck's NVF board is the monthly Zenoti import only, with no Meta CPL.
- **Correction (Rich, 14 Dec):** the **Christmas Meta ads are filmed and live**, launched by Ricky on Fri 11 Dec and driving traffic to the Christmas funnel. The **Starter Pack Meta ads are live** too.
- **Still needed from Jon: the FUNNEL videos for BOTH funnels** (landing + thank-you, landscape):
  - Christmas: upload as `bf-landing` / `bf-thanks` at nvf-bf.elevate-pages.com/upload, then remove `hidden: true` in `nvf-bf.ts`.
  - Starter Pack: new versions reflecting the updated offer ($20 + $5 card fee, $20 towards membership, 30-min PT, recovery session at Modesto). Upload at nvf.elevate-pages.com/upload, then point `video.landing.src` / `video.thanks.src` in `nvf.ts` at the new files.
- Rich chasing Jon (Slack, and email cc Mike) for an ETA. Next: split ad sets into single-video ads.
- **Update (14 Dec):** the Starter Pack funnel **already has videos** (Tom's original Oct videos, landing + thank-you). So **only the Christmas funnel videos are outstanding**. Starter Pack funnel videos only need re-recording if they say something now out of date.
- Removed the caption line under all funnel videos (e.g. "Jon on what happens next"), live 14 Dec.

### 16 Dec 2026: Christmas funnel videos live

- Jon's Christmas videos received (recorded 15 Dec): landing 53s, thank-you 49s, landscape 1280x720.
- They were HEVC (won't play in Chrome or on many Android phones), so they were converted to H.264 MP4 and uploaded via the upload API to `nvf-bf/library/` as `bf-landing.mp4` / `bf-thanks.mp4`.
- `hidden: true` removed in `nvf-bf.ts`; live and checked playing on both Christmas pages, 16 Dec.
- **All funnel videos are now in place** (Christmas + Starter Pack).
- Tip for next time: iPhone videos are often HEVC. Convert to H.264 MP4 before uploading.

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

## 17 Dec 2026: check-in deck and to-do updates

- **Deck for tonight's call (Jon, maybe Mike):** 10 slides, PDF copy in `NVF-Jon-call-check-in-2026-12-17.pdf`. Numbers from the weekly Zenoti manual-input board (cleanest board; December sales not entered yet).
- **Done / resolved:**
  - Christmas funnel videos live (16 Dec); Jon knows.
  - Christmas Meta ads launched by Ricky (11 Dec).
  - Christmas ad sets split: each now has 3 single-video ads (Rich added Jon's 2 new ones, 17 Dec).
  - "Free until January" earlier sign-ups: Mike won't honour it. Closed.
  - Ad comments: Jon is replying to and hiding them.
- **Still open:**
  - Split the Starter Pack campaign into single-video ads (Rich).
  - Club feedback on leads (contact rate, what leads say, sales, stay-on).
  - Manteca cleanliness/equipment: no email reply expected from Mike, raised on tonight's agenda instead.
  - Add December sales to the weekly board.
  - January offer plan; 31 Dec switch-off of Christmas ads and styling.

## 17 Dec 2026: call with Mike (first ~13 min) and Jon

### Jon's actions (top priority)
1. Film and send the new Starter Pack ads (scripts written; filming 17–18 Dec), incl. the "nervous about the gym / don't want to train in front of people" angle.
2. Film a "Has your gym just closed?" ad (Crunch Stockton has closed). Rich runs it as an awareness ad (~$5/day for 7 days) to the Starter Pack funnel.
3. Send Rich the Reps & Resolutions event details: which clubs (Manteca + Stockton), dates, times, what's on.
4. Ask the managers if Zenoti can email a payment link (for leads who don't pick up). Jon has messaged them.
5. Get lead feedback from the managers: common questions/objections, complaints, are more or fewer people buying.
6. New Year offer: get Mike's decision before 31 Dec (idea: membership + PT bundle for accountability).
7. Keep replying to and hiding ad comments daily (now using Meta, not just the phone).
8. Creative ideas to film when possible: club tour ("better than you remember": towels, amenities, recovery session); Modesto posing room (humour + privacy angle); "no paper towels again?" comedy sketch; over-50s / insurance members (Silver Sneakers, Wellhub) with a short PT session.
9. Future funnel videos: list the amenities on screen ("offer stack"), not just "check out our amenities".

### Rich's actions
- 18 Dec: pull Zenoti data (CSV) for the full year: Starter Packs per month and Starter Pack → membership conversion, by club; compare with Mike's figures and seasonality.
- Launch the Crunch-closure awareness ad when Jon's video arrives (~$5/day, 7 days).
- Add Jon's new Starter Pack ads as single-video ads when they arrive.
- Plan ad angles and an over-50s ad set (possibly an awareness "pop into a club" version).
- Consider a small always-on awareness budget test.
- Starter Pack "shy" funnel: clone the Starter Pack funnel with nervous-beginner messaging, once avatar and messaging are agreed (Claude can build it).
- 31 Dec: stop the Christmas ads and move 100% of that budget to the Starter Pack, unless a New Year offer replaces it. Remove the Christmas styling.
- Send the recap email (Mike, Jon) and the Slack action points to Jon.
- Calls: Wed 30 Dec (same time), then back to bi-weekly from Wed 14 Jan.

### Mike's points
- Feels Starter Pack volume is ~25% lower since the funnels (mid-year clubs had 70–80 a month each).
- Starter Pack → membership conversion has dropped: Stockton was 52–53%, now 30–40%; other clubs were 30–40%, now lower.
- His seasonality: January huge; February strong (short month); March–June strong; July–September weak; October–January building. So December shouldn't be quiet.
- Thinks both paper towels and microfibre towels are already on the floor (cleanliness complaints may be old).
- Wants the 30 Dec call and the recap; may pull Zenoti numbers himself.

### Learnings and context
- Performance: Starter Pack cost per lead now ~$32–36 (was ~$12). Christmas: only 3 leads in December, ~$95 each (Black Friday first week was ~$16).
- Leads often don't answer: the clubs call during working hours. Voicemails and Zenoti texts help only so much.
- Competition: Crunch Stockton has closed (members calling about rates). In-Shape has indoor/outdoor pools, courts, bring-a-friend, cheaper trials and enrolment. NVF prices are going up about $5.
- Insurance memberships (Silver Sneakers, Wellhub) are a big part of the base: an over-50s angle.
- Events: Reps & Resolutions New Year kick-off at Manteca and Stockton, early January (date to confirm). Vendors (~10), raffle, PTs. Ideas: pull-up or dead-hang contest (with waiver, prize such as a free month), PTs offering mini plans.
- Positioning: "not just a gym, a health club". Stack the amenities so $20 isn't compared like-for-like with Planet Fitness.
- 17 Dec (later): recap email sent to Mike and Jon. Slack version for the NVF marketing channel drafted.
- **Rich's plan for Fri 18 Dec:** 10:00 results check (cost per lead and leads since videos went live); Zenoti full-year pull and analysis; split the Starter Pack ad set into single-video ads; add Jon's new ads / Crunch ad if they've arrived; draft over-50s ad angles.

## Action plan (set 18 Dec 2026, runs to 14 Jan)

**Goal:** bring cost per lead back down (now ~$32–36 Starter Pack, ~$95 Christmas) with fresh creative and cleaner comments, and go into January with a clear offer.

### 1. This week (Fri 18 Dec)
- Rich: results check since the Christmas funnel videos went live.
- Rich: Zenoti full-year export (Starter Packs/month and Starter Pack → membership conversion, by club). Claude analyses it against Mike's figures and seasonality.
- Rich: split the Starter Pack ad set into single-video ads.
- Rich: draft over-50s ad angles and the ad set plan.
- Rich: chase Jon for the videos, event details and the payment-link answer.

### 2. Before Christmas (21–24 Dec)
- Rich: add December sales to the weekly board (Mon 21).
- Rich: launch Jon's new Starter Pack ads (single-video) and the Crunch "gym closed?" awareness ad (~$5/day, 7 days) as they land.
- Rich: share the Zenoti analysis with Mike and Jon before the 30 Dec call.
- Jon: new ads, Crunch video, Reps & Resolutions details, payment-link answer, manager lead feedback.
- Mike: New Year offer yes/no (and what, e.g. membership + PT bundle).

### 3. Between Christmas and New Year (28–31 Dec)
- If a New Year offer is agreed: Claude turns the Christmas funnel into the New Year offer (copy, countdown, styling), and Rich builds the ads, ready for 1 Jan.
- Wed 30 Dec: call with Mike and Jon (Zenoti analysis, New Year offer, creative, events).
- Thu 31 Dec: stop the Christmas ads; move the budget to the Starter Pack (or the New Year offer). Claude removes the Christmas styling and countdown.

### 4. Early January (1–14 Jan)
- Run the New Year push (Starter Pack, plus the New Year offer if agreed).
- Reps & Resolutions events (Manteca, Stockton, date TBC): ads only if they drive people into the clubs.
- Build the "Starter Pack shy" funnel once the messaging is agreed. Test the over-50s ad set and a small awareness budget.
- Wed 14 Jan: bi-weekly call. Review cost per lead and Starter Pack sales vs December.

## 18 Dec 2026 updates
- Jon has made 2 "Has your gym just closed?" (Crunch) videos. Rich is adding them as an awareness ad, live by end of day 18 Dec. Copy: Crunch primary text + headlines (in chat 18 Dec).
- Still needed from Jon: new Starter Pack ads for creative variety; Reps & Resolutions details; payment-link answer.
- Confirmed: the $20 "Day Pass" in Sales-Accrual IS the Starter Pass. Price expected to rise to $25 in the New Year: confirm date and whether the $5 card fee stays, then update the funnel and ads.
- Zenoti exports: Rich has no download option. Pressed "Email" on Sales-Accrual and Memberships ("RF Starter Pass" view); asked Zenoti support. Mike responds to email rather than Slack.
- Orbit Deck "NVF - Black Friday Leads" board has had no data since the Christmas switch. Needs relinking to the Christmas campaign.
- Starter Pack CPL from Orbit: 8–15 Dec ~$46 (14 leads/$643); 16–17 Dec ~$18 (7 leads/$123). Too early to call. Modesto 2 leads in 10 days.
- Over-50s hooks drafted for Jon (Meta rule: no copy implying age, health or insecurity; the targeting does that).

## 18 Dec 2026: Zenoti full-year analysis (1 Jan – 17 Dec 2026)
Source: Sales-Accrual export (all 3 clubs) and Memberships export, pulled by Rich 18 Dec. Conversion = Starter Pass buyer buying a paid membership (core, premium or PIF; not insurance) within 30 days, matched by member name (approximate).
- **Starter Pass volume:** ~36.5/week Jan–9 Nov vs ~39/week since the funnels (10 Nov–17 Dec), about +7%. Monthly totals: Aug 226 (peak, ConvertBox launch); Sep 161, Oct 161, Nov 163; Dec on pace for ~160. Mike's "down ~25%" matches the drop from the **August peak**, which happened **before** the funnels. The volume has been flat since September.
- Per club, ~70–80 a month only happened in August (Manteca 77, Modesto 65, Stockton 83); most months were 50–65. **Manteca has dropped in December** (15 in 17 days).
- Weekly since the funnels: 32, 45, 50, 28, 27, then 40 in the 5 days to 17 Dec (recovering).
- **Conversion to membership (30 days):** ~25–28% all year (Stockton ~30–35% in the first half; never near 52% in this data). Funnel's first week (10–17 Nov): **35%**, higher than before. Later cohorts don't have a full 30 days yet. Mike's 52–53% is probably a different definition: ask him.
- **New paid memberships:** Jan 449, Jun 470 (peak); then Jul 393, Aug 417, Sep 385, **Oct 332, Nov 318 (lowest)**; Dec on pace for ~400. The autumn dip started in October, before the funnels. In 2026, July–September wasn't the weakest stretch.
- **Day Pass is a separate $20 item** (2,264 sales, "Trial Guest Passes") alongside "Starter Pass" (1,844). Rich was told Day Pass = Starter Pass; confirm with Mike.

## 18 Dec 2026 (afternoon)
- **"Has your gym closed?" ad set LIVE** (Crunch Stockton closure): Jon's 2 videos, 11 km radius around the Stockton club, $10/day, ends 18 Jan 2027, sends traffic to the Starter Pack funnel. A test; December may come in slightly over the $3,000 budget. Judge it on Starter Pack leads and sales from the Stockton area, plus front-desk "my gym closed" walk-ins. The ad doesn't name Crunch. If the Starter Pass goes to $25 on 1 Jan, update the copy.
- Sent: Mike data email and Slack; Jon follow-up and over-50s Slack.
- **Amenities section LIVE** on both funnel landing pages (18 Dec, "More than a gym. Here's what's waiting."). Careful wording: badges only on what's confirmed (Starter Pack: classes, free PT, 1 Modesto recovery session; Christmas: Lifestyle = pool, classes). Waiting on Mike and Jon to confirm Starter Pass amenity access before going live.
- Still open: split Starter Pack ad set into single-video ads; Orbit Christmas leads board.
- Amenities email and Slack (with preview images) sent to Mike and Jon. Waiting on their answers to adjust the badges. $25 Starter Pass price: follow up before or on the 30 Dec call.

## 18 Dec 2026 (evening): Jon's update in Slack
- **Starter Pack ($20):** 5 consecutive days of unlimited access to all 3 clubs, **including all available amenities**, plus a free PT session; the $20 goes towards enrolment if they join. (Mike, 9 Dec: plus a $5 card fee and 1 recovery session at Modesto. Both kept.)
- **Basic:** home club, gym equipment and **select group classes** (they vary by club).
- **Lifestyle:** all 3 clubs plus standard amenities: **pool, saunas, Jacuzzi, massage chairs**, and classes where available. (Mike: plus a nutrition and programming coach.)
- **Lifestyle Plus (new to us):** Modesto only. Recovery lounge with red light sauna, cold plunge and compression boots. **Not part of the Christmas offer.**
- **Funnels updated and live:** Starter Pack amenity cards are all marked "Included" (recovery stays at "1 session included"). Christmas cards: Lifestyle badges on the pool, saunas and Jacuzzi, and massage chairs; classes are "Lifestyle · select for Basic"; the recovery centre is tagged "Lifestyle Plus"; the FAQ and small print are rewritten to match.
- **Reps & Resolutions:** **Mon 4 Jan 2027, 4–6:30 PM.** Local vendors and a raffle for members. Which club(s), and is it open to non-members? Ask Jon.
- **Crunch walk-ins:** Jon is briefing the front desks to log them.
- **New Starter Pack creatives:** a couple of videos due by end of 18 Dec, with more variations to follow.
- **Payment links:** Jon is checking with the managers; unsure Zenoti allows it.
- **Lead feedback:** the biggest problem is getting leads to answer the phone.
- **New Year offer:** no confirmation yet (Mike). Jon defers Zenoti and conversion data to Mike.

## Scorecard definitions (set 21 Dec 2026): board "NVF Performance – Weekly"
New Orbit board built by Mission Control on 21 Dec: 7 sections, 42 metrics. The old "Zenoti Manual Input Weekly Club" board is kept as an archive and is no longer filled in. Its "Club sales" figures came from the Zenoti Memberships screen, which only holds Starter Passes and PT packages, not gym memberships.
- **Source:** Zenoti **Sales-Accrual** export, all 3 clubs, by Sale Date. Weeks run Monday to Sunday. Figures come from `scripts/nvf_weekly.py` (definitions are in the script header).
- **Total Revenue** = every row, ex tax (new sales + recurring dues; membership items only, as exported). **New Members / New Member Revenue** = Sale Type "Sale", Core / Premium / Core PIF / Premium PIF. **Starter Passes** = item "Starter Pass". **Paid in Full Sales** = Core and Premium PIF. **New Insurance Members** and **New PT Revenue** are kept separate. **Starter Pass to Member %** = joined within 30 days, matched by name, filled 30 days late.
- **Meta** (linked in Orbit, NVF ad account): Marketing Spend = whole account; Starter Pack = campaign name contains "starter"; Promotions = campaign name contains "promo" or "christmas". **Every future promotion campaign must include "Promo" in its name.**
- **First Meta spend in the NVF ad account: 23 Dec 2025** ($268 in Dec 2025, $2,492 in Jan 2026). Ask Mike whether there was any paid marketing before that.
- **Monday routine:** Rich exports the Sales-Accrual for last Mon–Sun and drops it in a session. The script gives the values plus a Mission Control prompt. Rich pastes the prompt into Mission Control. Conversion and membership base are filled monthly.
- **Backfill:** 2026 prompts generated 21 Dec (weeks 12 Jan – 7 Dec 2026). Still needed: Sales-Accrual exports for Jan–Jun 2024, Jul–Dec 2024, Jan–Jun 2025, Jul–Dec 2025, plus 18–20 Dec 2026.
- Weekly Total Revenue is lumpy because dues bill mostly on the 1st, 15th and 28th. Compare months, or 4-week averages, for trends.

## Zenoti history check (21 Dec 2026)
- 2025 Sales-Accrual export (Membership + Package, all clubs): 6,708 rows, all "Sale", all created by "admin support", invoice prefixes IMAM/IMCN/IMFC/IMFA/IRFC/MPB = records imported when NVF moved onto Zenoti. $7.6k total for the year (almost all $0). No Starter Pass items, no recurring dues.
- Conclusion: NVF went live on Zenoti around 1 Jan 2026. 2025 Zenoti data is NOT real sales and must not go on the scorecard. 2025 figures have to come from the previous system (ask Mike).
- Imports also spill into 2026: 465 imported Sale rows dated 1–19 Jan 2026 (204 are paid memberships). On the board, week of 12 Jan has 17 of its 81 new members as imports and week of 19 Jan has 3 of 103. Revenue impact is tiny ($1.8k across all imports). From 26 Jan onwards the data is clean.

## 2026 performance read (21 Dec 2026, Zenoti Sales-Accrual excl. imports + Meta spend)
| Month | Total rev | New paid members | New member rev | Starter Passes | PIF | Meta spend | $/new member |
|---|---|---|---|---|---|---|---|
| Jan* | 218k | 245 | 15.8k | 91 | 32 | 2,492 | 10.2 |
| Feb | 356k | 337 | 24.4k | 176 | 59 | 3,094 | 9.2 |
| Mar | 355k | 385 | 25.2k | 162 | 64 | 3,254 | 8.5 |
| Apr | 355k | 337 | 23.7k | 167 | 49 | 2,738 | 8.1 |
| May | 357k | 388 | 27.3k | 137 | 97 | 3,576 | 9.2 |
| Jun | 357k | 397 | 25.8k | 161 | 159 | 2,877 | 7.2 |
| Jul | 348k | 376 | 22.9k | 151 | 88 | 3,038 | 8.1 |
| Aug | 359k | 415 | 26.0k | 226 | 55 | 3,060 | 7.4 |
| Sep | 364k | 385 | 32.0k | 161 | 61 | 2,937 | 7.6 |
| Oct | 354k | 332 | 22.9k | 161 | 47 | 3,045 | 9.2 |
| Nov | 358k | 318 | 31.1k | 163 | 60 | 2,531 | 8.0 |
| Dec (1–17) | 183k | 219 | 24.5k | 88 | 64 | 2,024 (to 20th) | 9.2 |
*Jan = first month on Zenoti, partial.
- Revenue flat ~$355k/month Feb–Nov. Not declining.
- New members dipped Oct/Nov (332/318), Dec on pace ~400. Starter Passes steady ~160/month; Aug (226) was the outlier Mike measured against.
- New member revenue highest in Nov ($31k) and Dec on pace for ~$45k (PIF/Christmas).
- 2026 shows summer (Jun–Aug) as the strongest new-member period and Oct–Nov weakest: opposite of Mike's usual pattern. One year only.
- Starter Pass to Member % ~25–33% most months; early-Nov weeks very low (Manteca 4.6%, Stockton 8.8%) but small sample and name-matching can miss phone sales. Recheck with full data.
- Weekly Zenoti pull reminder: Mondays 08:55 UK (trig_01PYwhrndF6EQcsUwJ3Gjtg4).

## 30 Dec deck findings (21 Dec 2026)
- Deck: https://claude.ai/artifact/Xykwe1QZFdvABRFJLNQkwA (v1 built; refresh after the 28 Dec Zenoti pull).
- Christmas offer in Zenoti = "Holiday Basic 12 Month PIF" (39) + "Holiday Lifestyle 12 Month PIF" (11): 50 sales, $26.3k since 16 Nov. Jon to confirm.
- Starter Pass -> member within 30 days: 26.3% for 2026 (matched on member code or full name; same result both ways). 1-16 Nov 19%.
- Retention of monthly joiners Feb-Jul: 89/85/77/71/65/61% at months 1-6. Rough LTV $600-650. Estimate until Zenoti cancellation report.
- August Starter Pass spike (226): spend, reach and price same as July; all 3 clubs rose. Cause unknown, ask Mike/Jon.
- Meta reach fell 424k (Aug) -> 178k (Nov) after the move to lead-form campaigns: a possible clue to the autumn dip in new members.
- Spend vs results: no clear link, because spend stayed within $2.5-3.6k. A 6-8 week higher-spend test is proposed.

## Rules for client decks (from Rich, 21 Dec 2026)
- Everything in a deck is visible to the client, speaker notes included. No internal coaching notes ("Mike may ask...", "don't argue..."). Write every note as if Mike is reading it.
- Always show the workings: how each figure is calculated and where it comes from. Put the method in small print on the slide.
- "Cost per new member" is BLENDED: total Meta spend / all new paid members (Feb-Nov 2026: $30,150 / 3,670 = $8.20). Always label it blended and keep it separate from funnel cost per lead ($28-36 in Dec).
- Insight sources for ads are wider than the F5 Bot/Reddit report: front-desk conversations, chats with members, exit surveys, ad comments and DMs.
- Cancellations: Rich has asked Zenoti which report they recommend. Don't describe it as "Zenoti sending a report".
- Ask NVF whether they have a cancellation/exit survey and whether we can see the answers.

## 2026 review sent to Mike (21 Dec 2026)
- Rich recorded a Loom walkthrough of the deck and emailed Mike (CC Jon) a summary. No PDF attached.
- The email asked about: 2025 figures; how the 52-53% conversion is measured; August/October local causes and what Modesto does differently; exit surveys; $25 Starter Pack date; New Year offer details; Holiday PIF items; weekly club feedback; OK for the ad spend test ($3k -> $5k/month for 6-8 weeks, ~$2k extra a month); keep the 30 Dec call or move it to January.
- Corrections made in the email (vs the video): the spend test costs extra; the Nov conversion dip overlaps the funnel launch, so no claim either way; January is low because it was the first Zenoti month.
- Check before using in ads: whether NVF provides towels.

## Jon's amenity answers (email, 21 Dec 2026)
- Starter Pack: unlimited access to everything during the trial.
- Modesto recovery amenities: Lifestyle Plus only (the tier above Lifestyle). Compression boots are $15 a session.
- Stockton: Jacuzzi and massage chairs included.
- Basic: home club and gym equipment, no pool or sauna.
- Funnels updated 22 Dec: compression boots not mentioned at all (Rich: a $15 price makes the offer look weaker); Christmas page lists massage chairs at Stockton only (Modesto's may be part of the Lifestyle Plus recovery area, to confirm).

## Lead check and new ads (22 Dec 2026)
- Lead emails are working: Rich's inbox matched Meta for 16-22 Dec (19 Starter Pack, 3 Christmas). Starter Pack ~$24/lead last 7 days; Christmas ~$71/lead over 7-22 Dec.
- Jon sent two more ad videos in Slack; Rich added them. New ads are live in all three locations: about five ads per ad set, except the Stockton "Has your gym closed?" ad set. Cost per lead improving again over the last few days.
- To watch: Christmas cost per lead by ~27 Dec (if still over $60, move its budget to the Starter Pack); clubs calling leads within 24 hours over Christmas.

## Zenoti push failing (found 22 Dec 2026)
- Every funnel lead since ~10 Nov (about 139 emails, Starter Pack, Black Friday and Christmas) failed to create a Zenoti guest: "Zenoti POST /guests (HTTP 400, code 502): referral_source is mandatory". The lead emails still went out with all details and "please add them by hand".
- Lead emails land in Rich's Outlook folder "$20 Starter Pack Leads" (a rule; 138 unread). Christmas lead emails go to the Inbox.
- Fix: set zenoti.referralSourceId in src/clients/nvf.ts (Tommy0550/nvf), which adds referral.referral_source.id to the guest body. We need the ID of the referral source to use (e.g. "Facebook"/"Online"). Zenoti's API endpoints for listing referral sources weren't found (tried 10). Ask Mike/Jon or Zenoti support for the name and ID.
- Check route added: https://join.northvalleyfitness.com/api/zenoti/nvf/referral-sources (read-only).
- Ask the clubs whether they've been adding these leads to Zenoti by hand.
- Timeline (checked 22 Dec): Zenoti worked until 10 Nov 18:47 UTC (Adrian Victoriano got a guest + opportunity ID). First failure 10 Nov 23:50 UTC (Dimario Quintana). Every lead since then has failed, about 135–140 real leads across Starter Pack, Black Friday and Christmas. No funnel code was deployed 9–12 Nov, so the change most likely happened on NVF's Zenoti side (a setting that made referral source mandatory). Not confirmed.
- Email delivery: each lead email is one message to the club plus CC Mike, Jon and Rich. Rich has received every one. Stockton replied "done" to a lead email on 23 Nov, so Stockton receives them. There's no direct proof yet for Manteca or Modesto. A Resend dashboard check (Tom's login) or a confirmation from the clubs would settle it.

## Rich & Tom internal call, Tue 22 Dec 2026 (AM)
**URGENT: lead notification fault (Zenoti)**
- It felt unusually quiet on Starter Pack lead emails for the last few days or week, so Rich and Claude dug in.
- What we found (correcting the call notes): the lead emails ARE being sent on every signup (one email to the club, CC Mike, Jon and Rich). Rich's copies were going into his Outlook folder "$20 Starter Pack Leads". The real fault is Zenoti: since 10 Nov (~3:50pm Pacific), Zenoti has rejected every funnel lead ("referral_source is mandatory"), about 135–140 people across Starter Pack, Black Friday and Christmas. None of them are in Zenoti guest check-in unless added by hand.
- Proven that emails land: Rich (all) and Stockton (replied 23 Nov). Not proven: Manteca, Modesto, Mike, Jon.
- Why it matters: the email is now the only route to the clubs. If it's missed and nobody checks guest registrations, people aren't called, no payment is taken, nothing converts. This may explain part of the recent dip (not proven).
- Mike most likely doesn't know. The team hasn't been told yet.
- Fix: either Mike gives us a referral source (plus its ID) and we add it to the funnel (one-line change), or NVF switches "referral source mandatory" off in Zenoti. Backlog: add the missed leads by hand or call them from the emails. We may be able to re-send them to Zenoti automatically after the fix (test on one first).
- Message to NVF framing: "we noticed it's been quiet on lead notifications, did a deep dive, here's what we found and the fix".

**Performance context**
- Mike was unhappy on the last call about results since the funnel.
- Rich's 29-minute Loom: 2026 performance (revenue roughly flat at ~$355k/month, August spike, dip towards year end), corrections, and what needs to change.
- All of Jon's new creatives are live. Watch for the Starter Pack cost per lead to come down. Jon's new files reviewed (done).

**To-dos**
Rich:
- [ ] Diagnose and fix the Zenoti lead fault. ASAP.
- [ ] Check whether the clubs (Manteca, Modesto) plus Mike and Jon receive the lead emails; if not, whether they check guest registrations.
- [ ] Message Mike and the team: what we found, the impact, the fix, and calling back missed leads since 10 Nov.
- [ ] Watch the Starter Pack cost per lead now Jon's new creatives are live.
- [ ] 31 Dec: stop the Christmas ads and remove the funnel's Christmas styling and countdown (reminder set).
Tom:
- [ ] Help with the Zenoti fix if he can (he has the Resend login, which could confirm delivery to each club).

## Decision (Rich, 22 Dec 2026): leave the Zenoti fix until the new year
- For now we rely on the lead emails (club + Mike, Jon, Rich). No funnel change before the new year.
- Rich's own copies are fine: an Outlook rule files them in "$20 Starter Pack Leads".
- Still to confirm: that Manteca, Modesto, Mike and Jon see the emails (only Stockton proven), and that the clubs know funnel leads are not in Zenoti guest check-in, so they work from the emails.
- New year: automate it fully (emails + Zenoti) by adding the Zenoti referral source ID (from Mike or Zenoti support). Then decide whether to back-fill the ~135–140 leads since 10 Nov.

## 22 Dec 2026: pre-Christmas email sent
- Rich emailed Mike and all three clubs (CC Tom): confirm each club receives the Christmas and Starter Pack lead emails (check spam); work from the emails because funnel leads aren't in Zenoti; call back recent leads; referral source needed for the new year fix.
- Waiting on: replies from each club and Mike.

## Rich & Jane 1:1, 23 Dec 2026
- Christmas offer page is live with an auto-set sticky countdown timer (same format as VM).
- Funnel revamped this week.
- Since then: a couple more Christmas offer leads, and cost per lead has come down a little.
- For the record: the NVF performance dip earlier in 2026 was named in the year-end review as one of the biggest challenges and learning curves of the year.
