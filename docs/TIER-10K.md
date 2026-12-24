# The $10.0K room for rent, version 0.1

One furnished, lockable, quiet private room in an Irvine, California home where the owner lives, plus everything needed to rent it out fairly.

| | |
|---|---|
| Upfront, with 7.75% tax on goods | **$7,653**, leaving $2,347 as an opening reserve |
| Upfront at list prices | $7,732 |
| Added monthly cost to the host | **$420**, against a $3,333 ceiling |
| Rent that covers those costs | $595 a month |
| **Proposed rent [proposed]** | **$1,100 a month** |
| Irvine room ads, shared bathroom | $1,000 to $1,500 |
| Median Irvine studio apartment | [$2,652](https://www.padmapper.com/apartments/irvine-ca) |
| Reference room | 12 × 11 ft, one resident |

**These are planning numbers.** Only 31% of the upfront money has a price source. The rest is allowances to replace with quotes. Everything is in [`data/tier-10k.json`](../data/tier-10k.json); change it there, then run `python3 tools/tier.py`.

## 1. Before spending anything

Any "no" here stops the project or changes it.

| Check | Why |
|---|---|
| **Is this the only room you will rent?** | Irvine calls a home with [two or more rental agreements](https://cityofirvine.org/code-enforcement-community-development/boarding-houses) a boarding house. Those are prohibited in many places and need a conditional use permit elsewhere. **One room, one agreement.** |
| **Will the resident stay more than 30 days?** | Irvine [bans residential rentals of fewer than 31 days](https://www.guestable.com/blog/short-term-rental-regulations-in-the-city-of-irvine/), single bedrooms included. |
| **What do the association's rules say?** | Most Irvine homes are in a homeowners association, [often two](https://how2hoa.com/california-hoa/irvine/). Read the rental, parking and occupancy rules first. |
| **Do you own the home and live in it?** | This draft assumes so. A renter needs the landlord's written consent, and may not get California's owner-and-lodger rules. |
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
| Safe and legal | $2,048 | Safety check, attorney review, [city business license](https://theoceanwebsite.com/business-guides/doing-business-in-irvine/), association registration, electrical repairs and permit, alarms, extinguisher |
| Private and quiet | $1,161 | [Solid-core door, installed](https://www.coohom.com/article/room-door-price-guide-what-to-expect-and-how-to-save), [seal](https://www.homeadvisor.com/cost/walls-and-ceilings/soundproof-a-room), [keypad lever](https://www.basketprice.com/p/schlage-encode-smart-wifi-lock-lever-handle-century-trim-b0bw4vyhlh) |
| Comfort | $1,550 | Portable heating and cooling, paint, curtains, lights, rug |
| Furniture | $1,938 | [Bed](https://www.ikea.com/us/en/p/malm-bed-frame-white-luroey-s89069779/), [mattress](https://www.ikea.com/us/en/p/malm-bed-frame-white-90249478/), [dresser](https://awedeco.com/ikea-bedroom-ideas/), wardrobe, desk, chair, bedding |
| Sharing the home | $500 | Small refrigerator, lockable pantry shelf, separate Wi-Fi network |
| Finding a resident | $150 | Listing and screening report |
| Sales tax | $306 | |
| **Total** | **$7,653** | |
| **Opening reserve** | **$2,347** | More than five months of added costs with nobody in the room |

**Permits.** The city's [exempt list](https://cityofirvine.gov/node/2186) includes painting, same-size doors, and portable heating and cooling units. That is why this budget uses a portable unit instead of a wall-mounted heat pump. New outlets or wiring are not on the list, so plan on an electrical permit.

**Business license.** Whether one rented room needs it is unclear: [one local guide](https://ocgoodlife.com/thinking-of-renting-out-property-in-irvine-heres-what-you-need-to-know/) says casual "supplemental income" does not. It is budgeted here. Ask the city: (949) 724-6308.

**Not included:** adding a window, a bathroom, or a wall. If the room needs any of those, it probably will not fit this tier.

**The IKEA bed is marked "last chance."** Expect to substitute.

## 4. Rent

| Added monthly cost | |
|---|---|
| Extra electricity, gas, water, trash | $150 |
| Replacing furniture and equipment as it wears out | $75 |
| Cleaning and shared supplies | $60 |
| Insurance increase | $60 |
| Repairs | $50 |
| Share of internet | $25 |
| **Total** | **$420** |

Electricity in Irvine is expensive: Southern California Edison's average home rate is [34.5¢ per kWh](https://www.sce.com/save-money/rates-financing/sce-rate-advisory). The insurance figure is a stand-in: 25% of the [average homeowners premium](https://www.insurance.com/home-and-renters-insurance/coverage/homeowners-vs-landlord-insurance.html), the usual gap for a full landlord policy.

| Rent | Left after costs and empty months | Upfront money back in | Yearly income for rent to be 30% |
|---|---|---|---|
| **$595**, covers added costs | $128, which repays the setup | 5 years | $23,796 |
| **$1,100**, proposed | $592 | 13 months | $44,000 |
| **$1,400**, middle of the ads | $868 | 9 months | $56,000 |
| $2,652, median studio, for comparison | | | $106,080 |

The room figures come from six [Craigslist](https://orangecounty.craigslist.org/search/roo?query=irvine) and [Roomies](https://www.roomies.com/rooms/irvine-ca) ads. That is a small sample of asking rents, so check again before listing. A studio is a whole private home and a room is not, so the two are not equal products.

**Why $1,100 [proposed]:** it is near the bottom of the room ads and 41% of a studio's rent, saving a resident about $18,600 a year against a studio.

**Work out your own full cost before going lower,** with `python3 tools/host.py --home-cost 5000 --share 0.15` and your own numbers. The $595 leaves out the host's mortgage, property tax, association dues and time. A room that uses 15% of a home with $5,000 of monthly housing cost adds $750, for a full cost near $1,410 with empty months counted. In that case even $1,100 is below full cost. See section 2 of [SPEC.md](SPEC.md) for why that can matter legally.

**Rent increases.** Irvine has no rent control of its own. California's cap is [8.7% in Orange County](https://www.fastevictionservice.com/blog/ab-1482-rent-caps-have-changed-what-california-landlords-need-to-know-for-2026-27/) through July 2027. Sharing a kitchen with the owner [does not by itself exempt a room from the cap](https://buildmylease.com/blog/california-ab-1482-explained/), so follow it unless the attorney says otherwise.

## 5. Finding a resident fairly

1. **Write the rules first.** Set the same income, reference and history standards for everyone, before the first inquiry.
2. **Advertise the room, not the person you want.** Some owner-occupied homes are exempt from parts of the federal Fair Housing Act, but [discriminatory advertising is not exempt](https://www.nolo.com/legal-encyclopedia/does-the-federal-fair-housing-act-apply-your-rental-property.html). An exempt landlord [can still be liable for race discrimination](https://probonodeskmanual.loyno.edu/book/export/html/940), and California has its own rules. An owner renting to one roomer has [a narrow state exemption](https://law.justia.com/codes/california/code-gov/title-2/division-3/part-2-8/chapter-4/section-12927/), but it still requires following the advertising rules. **[Proposed]:** do not use it. Treat every applicant equally, including those with housing vouchers.
3. **Show the room and the shared spaces.** Everyone who lives in the home meets the applicant. It is a home for both sides.
4. **Screen with permission.** If a background or credit report counts against someone in any way, federal law requires [an adverse action notice](https://ftc.gov/business-guidance/resources/using-consumer-reports-what-landlords-need-know).
5. **A person decides,** and keeps a short note of the reason.
6. **Take no money before a signed agreement.**

## 6. The agreement

A draft, with the listing, selection and move-in forms, is in the [host kit](host-kit/README.md). A local attorney must review it before use. It covers:

- Names, room, start date, length, rent, due date, and what the rent includes
- Deposit: amount, where it is kept, how and when it comes back
- Shared spaces, kitchen shelves, bathroom, laundry, parking
- Quiet hours, guests, overnight stays, smoking, pets, cleaning
- **Privacy:** when the host may enter, with how much notice, and emergencies
- Repairs: how to report, how fast each kind is fixed
- How either side ends it, and how disagreements are handled

**California rules**

| Topic | Rule |
|---|---|
| Length | At least 31 days, to stay clear of Irvine's short-term ban. Month to month after that. |
| Deposit | [One month's rent; some small landlords may take two](https://www.oag.ca.gov/system/files/media/Know-Your-Rights-Security-Deposits-English.pdf). Returned [within 21 days](https://landlordstudio.com/california-landlord-tenant-laws). |
| One lodger in the owner's home | A [simpler ending process](https://selfhelp.courts.ca.gov/eviction/lodgers) with written notice: at least 7 days, and at least as long as the rent period. |
| Two or more lodgers | The simple process does not apply, and Irvine may treat the home as a boarding house. |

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

1. **Is $1,100 the right rent?** What does the home cost each month in mortgage, tax and dues?
2. **Which village and association?** Their rules can end the project before the city's do.
3. **Offer NOMGR as a way to pay?** It can be one choice, but California requires [another that is neither cash nor electronic](https://law.justia.com/codes/california/code-civ/division-3/part-4/title-5/chapter-2/section-1947-3/), such as a check.
4. **Furnished or unfurnished?** Unfurnished saves about $2,088 upfront.
5. **Is there a real room to use** as the first test?

*This is a planning document, not legal, tax or financial advice. Several city rules here come from guides rather than the code itself; confirm them with Irvine Planning before spending money.*
