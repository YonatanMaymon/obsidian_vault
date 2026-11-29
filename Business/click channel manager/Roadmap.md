## Vision and problem

Build a simple Hebrew booking and channel manager made for Israeli zimmers, and prove it on Villetta Mattat Galilee before selling it.

Today most zimmer owners run bookings by phone, WhatsApp and a diary, update each portal by hand, or use iCal links and English-language tools like Smoobu. Nothing is built around how zimmers work in Israel.

What the product offers that others don't:

- A Hebrew, mobile-first interface simple enough for a non-technical owner
- Connections to the Israeli zimmer portals, not only Booking.com and Airbnb
- Israeli payments (Cardcom, PayPlus, Bit) and automatic tax invoices
- Local rules built in: weekend and holiday pricing, two-night Friday minimum, add-ons like jacuzzi or breakfast, WhatsApp confirmations

Each phase ends with a gate; if a gate isn't met, stay in that phase and fix the problem before spending more time or money.

## Phase 0: Validation (weeks 1–4)

Confirm owners have the problem and would pay, before writing code.

- [ ] Interview 15–20 zimmer owners: how they take and track bookings, what goes wrong, what they pay today
- [ ] Ask whether they would pay a monthly fee, and how much
- [ ] Talk to 2–3 Israeli zimmer portals (start with hapisga): would they allow a connection, and how?
- [ ] List what owners use today and what they dislike about it
- [ ] Write down the 5 features owners ask for most

**Gate to Phase 1:** at least 8 owners say they would pay, and one clear top problem stands out.

## Phase 1: MVP (months 2–4)

A working Hebrew system that can replace Smoobu for one zimmer, built with Claude Code and synced by iCal only.

| Feature | What it does | Difficulty |
| --- | --- | --- |
| Owner login and units | Owner signs in, adds units, photos, capacity | Easy |
| Hebrew calendar | Month view of all units, mobile first, manual bookings and blocked dates | Easy |
| Prices and rules | Weekday, weekend and holiday prices, minimum nights, add-ons | Medium |
| iCal sync | Import and export calendars with portals, Booking.com, Airbnb | Medium |
| Booking widget | Embeddable widget for the owner's own website | Medium |
| Payments | Cardcom or PayPlus hosted payment page, deposit or full payment | Medium |
| Invoices | Automatic receipt or tax invoice through an Israeli invoicing service API | Medium |
| Guest messages | Email, SMS or WhatsApp confirmation and reminder | Medium |

Left out on purpose: direct API connections to Booking.com and Airbnb, reports, multi-user teams.

**Gate to Phase 2:** every feature above works end to end on a test zimmer with no double bookings over two weeks of testing.

## Phase 2: Own use and pilot (months 5–7)

Run Villetta on the system first, then give it free to 3–5 owners.

1. Move Villetta from Smoobu to the new system, keeping Smoobu as a backup for the first month
2. Fix every problem found in a full month of real bookings
3. Onboard 3–5 friendly owners for free, in exchange for weekly feedback
4. Sit with each owner during setup and note where they get stuck
5. Track: double bookings, time saved per week, features they keep asking for

**Gate to Phase 3:** a full month with no double bookings across all pilot zimmers, and at least 3 owners say they would pay.

## Phase 3: Launch and paid customers (months 8–12)

Turn pilot owners into paying customers and reach the first 30 zimmers.

- [ ] Set pricing: a monthly fee per unit, with a free trial month
- [ ] Register the business and set up billing for subscriptions
- [ ] Build a simple Hebrew landing page with pilot owners' quotes (with their permission)
- [ ] Market where owners are: zimmer owner Facebook groups, regional tourism associations, word of mouth
- [ ] Offer a referral discount for owners who bring another owner
- [ ] Set up support: WhatsApp line, response time you can actually keep
- [ ] Daily backups and uptime monitoring

**Gate to Phase 4:** 30 paying zimmers, monthly churn under 5%.

## Phase 4: Direct integrations (year 2)

Replace iCal with real two-way connections, starting with the Israeli portals, which are the main advantage over international tools.

1. **Israeli portals first.** Use the customer base from Phase 3 as leverage: a portal gains more listings with live availability. Agree on an API or a custom feed with each one.
2. **Booking.com Connectivity Partner program.** Apply once there are enough properties; expect technical certification and a review process.
3. **Airbnb.** Their partner program is selective; apply only after Booking.com is in place.
4. **Extras owners asked for in the pilot:** reports, dynamic pricing, a guest app, multi-user access.

Until these connections exist, iCal stays the default.

## Risks

The biggest risks are business ones, not code.

| Risk | Why it matters | How to handle it |
| --- | --- | --- |
| Portals refuse to connect | Removes the main advantage over Smoobu and others | Ask in Phase 0; if all refuse, compete on Hebrew, payments and invoices instead |
| Owners won't pay | Many have 1–3 units and pay little today | Price per unit, keep it low, prove time saved in the pilot |
| Double bookings | One bug costs an owner money and trust | Test on Villetta first, keep a backup calendar during pilot, alert on sync failures |
| Hard to reach owners | Spread out, not tech-oriented | Facebook groups, tourism associations, referrals, personal visits |
| Data and payment security | Guest personal data, card payments | Hosted payment pages only, never store card numbers, regular backups |
| Support load | Owners call on Friday afternoons | Simple design, WhatsApp help videos, clear support hours |
| A portal builds its own tool | Competes for the same owners | Move fast, offer to partner rather than compete |

## Working with Claude Code

Build in small, testable pieces, one feature at a time, and test each on real data before moving on.

1. **Start with a written spec.** For each feature, describe in plain words what the owner sees and does. Claude Code works best from clear instructions.
2. **Use standard, well-known tools** that Claude Code handles well: a common web framework, a hosted database, and hosting with automatic backups.
3. **One feature per session.** Ask Claude Code to build it, explain it, and write tests for it. Don't move on until it works.
4. **Keep everything in GitHub** so every change can be undone.
5. **Test iCal sync hardest.** Create fake bookings on each channel and check they block dates everywhere.
6. **Never handle card numbers yourself.** Use the payment provider's hosted page and tokens.
7. **Get a security review before real guests use it,** from Claude Code and, if possible, a freelance developer for a few hours.

If you haven't coded before, budget extra time in Phase 1 to learn the basics alongside Claude Code.
