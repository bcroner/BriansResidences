# The $10.0K room for rent, version 0.1

One furnished, lockable, quiet private room in a home where the host lives, plus everything needed to rent it out fairly.

| | |
|---|---|
| Upfront, with 8% tax on goods | **$8,515**, leaving $1,485 as an opening reserve |
| Upfront at list prices | $8,593 |
| Added monthly cost to the host | **$401**, against a $3,333 ceiling |
| **Cost rent** | **$590 a month** |
| Average market rent for a room | $756 (San Antonio) to $1,543 (New York) |
| Reference room | 12 × 11 ft, one resident |

**These are planning numbers.** Only 27% of the upfront money has a price source. The rest is allowances to replace with quotes. Everything is in [`data/tier-10k.json`](../data/tier-10k.json); change it there, then run `python3 tools/tier.py`.

## 1. Before spending anything

Any "no" here stops the project or changes it.

| Check | Why |
|---|---|
| **Are you allowed to?** | Owners: check zoning, homeowner-association rules, mortgage and insurance. Renters: get the landlord's written consent first. |
| **Do you have a Housing Choice (Section 8) voucher?** | Then you cannot be the host: a voucher household [must not sublease or let the unit](https://www.ecfr.gov/current/title-24/subtitle-B/chapter-IX/part-982/subpart-L). |
| **Is it legally a bedroom?** | See section 2. A room without a proper escape window is not rentable at any price. |
| **Will your insurer cover it?** | Ask in writing. Ordinary homeowners policies often [limit or exclude paying guests](https://www.erieinsurance.com/home-insurance/home-sharing). |
| **Was the home built before 1978?** | Federal lead-paint disclosure rules may apply. |

A resident *with* a voucher may be possible. HUD's shared-housing rules let [an owner live in the home and still contract with the housing authority](https://webarchive.library.unt.edu/web/20090807192419/http://edocket.access.gpo.gov/cfr_2003/aprqtr/pdf/24cfr982.615.pdf), as long as the resident is not a relative. The assistance is based on [the room's share of the home](https://www.ecfr.gov/current/title-24/subtitle-B/chapter-IX/part-982/subpart-M/subject-group-ECFRf3ee2079ab97617).

## 2. The room

![Plan of the reference room](img/room.svg)

| Requirement | Common code value | Reference room |
|---|---|---|
| Floor area | [70 sq ft](https://www.minneapolismn.gov/media/-www-content-assets/documents/Attic-bedrooms-1-2-family-dwellings.pdf) | 132 sq ft |
| Shortest side | 7 ft | 11 ft |
| Escape window, clear opening | [5.7 sq ft, at least 20 in wide and 24 in high](https://www.bloomingtonmn.gov/sites/default/files/53megress.pdf) | 5.83 sq ft, 35 × 24 in |
| Window sill above floor | 44 in at most | 36 in |
| Smoke alarms | [In the room and just outside it](https://Austintexas.gov/sites/default/files/files/Development_Services/RES_ResidentialTechnicalReviewHandout.pdf) | Both |

Local code decides, and older homes may be judged by different rules. The checker also confirms that nothing overlaps, the door swings freely, and a 36 in wide path runs from the door to the window.

**Design rules**

- **The door** locks from inside and always opens from inside without a key or code. A solid-core door with a full seal does the most for quiet.
- **The window** stays clear of furniture. No bars or locks that need a key.
- **Tall furniture** is anchored to the wall.
- **No cameras or microphones** in the room, the bathroom, or the hall outside them. The keypad lock's entry history is off, or shared equally with the resident.
- **Heating and cooling** can be controlled from inside the room.

## 3. Upfront budget

| Group | Cost | Includes |
|---|---|---|
| Safe and legal | $1,820 | Safety check, attorney review, registration, electrical repairs, alarms, extinguisher |
| Private and quiet | $1,161 | [Solid-core door, installed](https://www.coohom.com/article/room-door-price-guide-what-to-expect-and-how-to-save), [seal](https://www.homeadvisor.com/cost/walls-and-ceilings/soundproof-a-room), [keypad lever](https://www.basketprice.com/p/schlage-encode-smart-wifi-lock-lever-handle-century-trim-b0bw4vyhlh) |
| Comfort | $2,550 | Heating and cooling, paint, curtains, lights, rug |
| Furniture | $1,938 | [Bed](https://www.ikea.com/us/en/p/malm-bed-frame-white-luroey-s89069779/), [mattress](https://www.ikea.com/us/en/p/malm-bed-frame-white-90249478/), [dresser](https://awedeco.com/ikea-bedroom-ideas/), wardrobe, desk, chair, bedding |
| Sharing the home | $500 | Small refrigerator, lockable pantry shelf, separate Wi-Fi network |
| Finding a resident | $150 | Listing and screening report |
| Sales tax | $396 | |
| **Total** | **$8,515** | |
| **Opening reserve** | **$1,485** | More than three months of added costs with nobody in the room |

**Not included:** adding a window, a bathroom, or a wall. If the room needs any of those, it probably will not fit this tier. If it already has good heating and cooling, $1,836 comes back.

**The IKEA bed is marked "last chance."** Expect to substitute.

## 4. Rent

**Cost rent is $590.** It covers the added monthly costs, one empty month a year, and the upfront money over five years. It does **not** include the host's own mortgage or rent, income tax, or time.

| Added monthly cost | |
|---|---|
| Extra electricity, gas, water, trash | $120 |
| Replacing furniture and equipment as it wears out | $86 |
| Cleaning and shared supplies | $60 |
| Insurance increase | $60 |
| Repairs | $50 |
| Share of internet | $25 |
| **Total** | **$401** |

The insurance figure is a stand-in: 25% of the [average homeowners premium](https://www.insurance.com/home-and-renters-insurance/coverage/homeowners-vs-landlord-insurance.html), the usual gap for a full landlord policy.

What the market pays, from [SpareRoom's third-quarter 2026 index](https://www.spareroom.com/content/info-statistics/us-rental-index-q3-2026):

| Metro area | Average room rent | Left after costs and empty months | Upfront money back in | Yearly income for rent to be 30% |
|---|---|---|---|---|
| New York | $1,543 | $1,019 | 8 months | $61,720 |
| San Francisco Bay Area | $1,380 | $869 | 10 months | $55,200 |
| Los Angeles, San Diego | $1,327 | $820 | 10 months | $53,080 |
| Seattle | $1,078 | $591 | 14 months | $43,120 |
| Chicago | $1,026 | $543 | 16 months | $41,040 |
| Dallas | $908 | $435 | 20 months | $36,320 |
| San Antonio | $756 | $295 | 29 months | $30,240 |

These are asking rents, not signed ones, and the index found them above the average renter's budget in all 26 metros it covers. At cost rent, a resident needs about $23,600 a year for rent to be 30% of income.

**The host chooses a rent between the two [proposed].** Below cost rent, the host is subsidizing the room. Check for local rent limits.

## 5. Finding a resident fairly

1. **Write the rules first.** Set the same income, reference and history standards for everyone, before the first inquiry.
2. **Advertise the room, not the person you want.** Some owner-occupied homes are exempt from parts of the federal Fair Housing Act, but [discriminatory advertising is not exempt](https://www.nolo.com/legal-encyclopedia/does-the-federal-fair-housing-act-apply-your-rental-property.html). An exempt landlord [can still be liable for race discrimination](https://probonodeskmanual.loyno.edu/book/export/html/940), and state law is often stricter.
3. **Show the room and the shared spaces.** Everyone who lives in the home meets the applicant. It is a home for both sides.
4. **Screen with permission.** If a background or credit report counts against someone in any way, federal law requires [an adverse action notice](https://ftc.gov/business-guidance/resources/using-consumer-reports-what-landlords-need-know).
5. **A person decides,** and keeps a short note of the reason.
6. **Take no money before a signed agreement.**

## 6. The agreement

Have a local attorney review it. It should cover:

- Names, room, start date, length, rent, due date, and what the rent includes
- Deposit: amount, where it is kept, how and when it comes back
- Shared spaces, kitchen shelves, bathroom, laundry, parking
- Quiet hours, guests, overnight stays, smoking, pets, cleaning
- **Privacy:** when the host may enter, with how much notice, and emergencies
- Repairs: how to report, how fast each kind is fixed
- How either side ends it, and how disagreements are handled

**Example: California**

| Topic | Rule |
|---|---|
| Deposit | [One month's rent; some small landlords may take two](https://www.oag.ca.gov/system/files/media/Know-Your-Rights-Security-Deposits-English.pdf). Returned [within 21 days](https://landlordstudio.com/california-landlord-tenant-laws). |
| One lodger in the owner's home | A [simpler ending process](https://selfhelp.courts.ca.gov/eviction/lodgers) with written notice: at least 7 days, and at least as long as the rent period. |
| Two or more lodgers | The simple process does not apply. |

The simple process also requires that the host **kept the right to enter the room**, which pulls against a strong privacy promise. The attorney should word that clause. Never change locks, remove belongings or cut off utilities to make someone leave.

## 7. Running it

| When | What |
|---|---|
| Move-in day | Dated photos of everything, signed by both; alarms tested; escape window opened by the resident; codes and contacts handed over |
| First week | Ask what is not working |
| Monthly | Rent receipt, test alarms, ten-minute talk about the shared spaces |
| Yearly | Service heating and cooling, review rent and insurance, check anchors and seals |
| Move-out | Walk through together, new photos, itemized deposit return, new door code |

| Repair | Respond | Fix **[proposed]** |
|---|---|---|
| Danger: gas, fire, no lock, no heat in cold weather, sewage | At once | Same day, or pay for another place to stay |
| Daily life: hot water, refrigerator, toilet, internet | Same day | 3 days |
| Everything else | 2 days | 30 days |

**Money:** use a separate account, keep the deposit apart, and save every receipt. Rent is taxable income, and shared expenses are [divided by a reasonable method such as floor area](https://www.irs.gov/pub/irs-pdf/p527.pdf).

**Software, level 0 [proposed]:** reminders, receipts, a repair log and a shared calendar on a phone the host already owns. No robot at this tier: a machine moving through someone's home needs the resident's real consent.

## 8. Version 0.1 is accepted when

- [ ] A real room passes every check in section 2, measured on site.
- [ ] Every allowance is replaced by a quote and the total is at or under $10,000.
- [ ] The insurer has confirmed coverage in writing.
- [ ] A local attorney has reviewed the agreement.
- [ ] A resident has lived there three months, and both sides would do it again.

## 9. Questions for the owner

1. **Which city?** It decides rent, permits, deposit and notice rules.
2. **Is the host an owner or a renter?** This draft assumes an owner who lives there.
3. **Cost rent, market rent, or between?** In Los Angeles that is $590 against $1,327.
4. **How is rent paid?** If NOMGR, should residents also be able to pay in ordinary ways? This draft assumes ordinary dollars.
5. **Furnished or unfurnished?** Unfurnished saves about $2,093 upfront.
6. **Is there a real room to use** as the first test?

*This is a planning document, not legal, tax or financial advice.*
