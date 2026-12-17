# Search log: agent B (independent verification, primary-records-first)

Searcher: verification agent B. All searches run 2026-12-16 (UTC). Tools: WebSearch (standard mode unless noted), WebFetch, SEC EDGAR full-text search (efts.sec.gov via WebFetch; direct curl to efts.sec.gov was blocked by the sandbox proxy).
Source type key: P = primary (filing, company's own statement/press release/blog, campaign page, company product page); S = secondary (press, tracker, encyclopaedia).

## 0. Setup
- Read /home/claude/verify/spec.json (22 robots, scope rule). No other researcher files opened.
- curl https://efts.sec.gov/LATEST/search-index?q="1X Technologies"&forms=D -> blocked by proxy (403). Switched to WebFetch for EDGAR.
- WebFetch efts.sec.gov q="Jibo" forms=D -> Jibo, Inc. CIK 0001630875: Form D 2015-01-21; D/A 2015-07-20; D 2015-12-08; D 2016-11-10. Fairhaven Jibo Co-Investment Fund L.P. Form D 2014-12-18. (P)

## 1. Jibo (Jibo, Inc.)
- WebSearch: "Jibo Indiegogo campaign launch July 2014 seed funding $2.29 million" -> TNW, TechCrunch, Robohub, Indiegogo links.
- WebFetch indiegogo.com/projects/jibo-the-world-s-first-social-robot-for-the-home -> metadata only ("Friendly, helpful and intelligent"); no dates rendered. (P, thin)
- WebFetch thenextweb.com 2014-07-16 article -> published 16 Jul 2014, campaign live, $100k goal; "also has VC investors" (unnamed). (S)
- WebFetch techcrunch.com/2014/07/17/jibo -> campaign live, $356k raised by 17 Jul; ~$500 unit. (S)
- WebFetch techcrunch.com/2015/01/21 -> Series A $25.3M (Jan 2015, after campaign); CRV "lead seed investor"; Fairhaven, Osage prior investors. (S)
- WebSearch: "Jibo seed round 2014 CRV Fairhaven ..." ; WebFetch globalventuring.com 2015-01-21 -> seed from CRV, Fairhaven, Osage in June 2014, amount undisclosed. (S)
- WebFetch dealroom.co/companies/jibo -> no seed amount listed. (S tracker)
- WebSearch: "Jibo seed $2.29 ..." ; WebFetch cbinsights.com/company/jibo/financials -> first investor date 5 Jun 2014 "Seed VC", no amount. (S tracker)
- EDGAR full-text (forms=D, q="Jibo") -> earliest Jibo, Inc. Form D 2015-01-21 (after campaign); no pre-campaign Form D found. (P)

## 2. NEO (1X Technologies AS, Norway; formerly Halodi Robotics)
- EDGAR full-text q="1X Technologies" forms=D -> 0 hits (Norwegian company; no US Form D found). (P, negative)
- WebSearch: "1X NEO preorder opens October 2025 $20,000 deposit expert mode teleoperation" -> BusinessWire, Engadget, Notebookcheck, 1x.tech/discover/neo-home-robot.
- WebFetch businesswire.com/news/home/20251027434628 (1X press release, 27 Oct 2025) -> Early Access $20,000, $499/mo; orders at 1x.tech/order; ships 2026; "schedule a 1X Expert to guide it". (P)
- WebFetch 1x.tech/discover/neo-home-robot -> dated 28 Oct 2025; same Expert wording, no explicit "remote/teleoperation" word. (P)
- WebFetch engadget.com 29 Oct 2025 -> $200 deposit; CEO Bernt Bornich: teleoperators do much of the work at first; owner approval, blurring, no-go zones. (S)
- WebSearch: "1X Technologies Series B $100 million EQT Ventures January 2024 press release" -> EQT, Bloomberg (11 Jan 2024), TechCrunch 11 Jan 2024.
- WebFetch eqtgroup.com thinq page -> $100M Series B led by EQT Ventures; "with $25M Series A previous March ~ $125M raised". (P investor statement)
- WebSearch: "Halodi Robotics funding round seed 2021 2022 NOK million investors 1X"; WebFetch svrobo.org/?p=21224 -> Halodi $10.1M Series A (Valinor, ADT Commercial, Hatteland), undated in page (2021 per URL/slug in other sources). (S)
- WebSearch: "1X.tech blog Series A2 $23.5 million OpenAI Startup Fund March 2023"; WebFetch 1x.tech/discover/1x-rasies-23-5m-in-series-a2-funding-led-by-open-ai -> $23.5M A2 led by OpenAI Startup Fund, dateline 23 Mar 2023. (P)
- WebFetch research.contrary.com/company/1X -> A2 Mar 2023 $23.5M; B Jan 2024 $100M; total ~$136.5M; no 2025 close reported; Nov 2024 NEO Beta cooking video was teleoperated. (S)

## 3-4. Isaac 0 / Isaac 1 (Weave Robotics, Inc., San Francisco)
- WebSearch: "Weave Robotics Isaac robot reservation deposit 2024 $59,000 remote operation"; "Weave Robotics "Isaac 0" laundry folding robot launch price funding".
- EDGAR full-text q="Weave Robotics" forms=D -> 0 hits. (P, negative)
- WebFetch therobotreport.com (17 Jul 2026) -> Isaac 1 $7,999 or $449/mo, deliveries fall 2026, remote teleop "only when needed"; Isaac 0 = stationary folder sold in SF area. (S)
- WebFetch thenextweb.com (3 Jul 2026) -> Isaac 1 unveiled Wed 1 Jul 2026; teleoperation for tricky tasks; YC-backed. (S)
- WebFetch sacra.com/c/weave-robotics -> $500K pre-seed Oct 2024 led by YC (+Pioneer Fund, Collide, Nexus, Summit); Isaac 0 $7,999/$450mo; remote specialist 5-10 s interventions. (S tracker)
- WebFetch automate.org (A3, 18 Jul 2025) -> ~30 people had ordered original Isaac; delivery hoped by end-2025; YC S24. (S)
- WebFetch automate.org (A3, 19 Feb 2026) -> Isaac 0 delivered ~6 weeks into 2026; Bay Area $8,000/$450mo; specialist takes over arms 5-10 s. (S)
- WebFetch ycombinator.com/companies/weave-robotics -> S24, founded 2024, founders Kaan Dogrusoz, Evan Wineland. (P-ish, YC directory)
- WebFetch newatlas.com (21 Feb 2026) -> Isaac 0 preorders Bay Area, $250 refundable deposit; "blend of autonomy and teleoperation". (S)
- WebFetch weaverobotics.com (live, Dec 2026) -> Isaac 0 "shipping across California today"; Isaac 1 first shipments fall 2026. (P)
- WebFetch aol.com (Mashable syndication) -> Isaac 0 may be "taken over remotely by a human". (S)
- WebFetch web.archive.org -> SITE_BLOCKED for WebFetch; switched to built-in browser (own tab tab-1).
- Wayback CDX weaverobotics.com 2024-2025 -> 2024-08-22 (301), 2024-09-27 (redirect to unrelated parked domain), first real snapshots 2025-04/05.
- Wayback raw 20250519142943 weaverobotics.com -> original mobile "Isaac": "sold out our first batch of reservations", shipping 2025; links "Isaac Reservation Agreement". (P archived)
- Wayback raw 20250913171224 and 20251011222805 -> still the ORIGINAL mobile Isaac ("We're making Isaac"), no Isaac 0 content. NB the spec's launch_snapshot for "Isaac 0" (20251011222805) describes the original Isaac, not the Isaac 0 laundry folder. (P archived)
- Wayback raw 20251209165441 -> Isaac "shipping to first customers in 2026"; business form; still no Isaac 0. (P archived)
- WebSearch (extended): ""Weave Robotics" Isaac "personal robot" reservations 2024 OR "early 2025" announced" -> Garry Tan X post (status 1832116682518823165) "Weave is taking pre-orders... I just pre-ordered mine"; decoded snowflake timestamp = 2024-09-06 18:00 UTC. (S, but YC CEO's own post)
- WebFetch butler-association.jp (9 Sep 2024) -> original Isaac $59,000 or $1,385/mo x48; $1,000 reservation deposit; first 30 units, ship fall 2025. (S)
- WebFetch aiwiki.ai/wiki/weave_robotics/raw -> Isaac 0 announced 11 Feb 2026 at $9,999 then $7,999; $250 deposit; CoreNest Capital investment announced 22 Nov 2024 (no amount). (S, wiki)
- WebFetch weaverobotics.com/isaac-1 -> pre-order with fully refundable $250 deposit; $7,999 or $449/mo; "teleoperation assistance when needed" ON the product page. (P)
- WebFetch techradar (2 Jul 2026) -> Isaac 1 on pre-order with $250 deposit. (S)
- WebSearch: "Weave Robotics raises seed round 2025 OR 2026 million investors laundry robot" -> trackers only (seedtable, sacra, dealroom).
- WebFetch app.dealroom.co/companies/weave_robotics -> Aug 2024 YC $125k seed; rest paywalled. (S tracker)

## 5. Clone Alpha (Clone Inc / DE, "Clone Robotics", Wroclaw PL / New York)
- WebSearch: "Clone Robotics Clone Alpha preorder 279 units 2025 price deposit"; "Clone Robotics funding pre-seed seed round investors Wroclaw humanoid".
- WebFetch clonerobotics.com (live) -> "Reserve" links to /pre-order; "android companion... for individuals and businesses". (P)
- Browser (tab-1) clonerobotics.com/pre-order, viewed 2026-12-16 -> still reads "Pre-orders available in 2025"; lists home skills (laundry, dishwasher, sandwiches...); NO price, NO deposit or checkout form. (P)
- WebFetch humanoidsdaily.com (27 Mar 2025) -> pre-orders for 279 units "set to open in 2025"; no deposits reported. (S)
- WebFetch aiwiki.ai/wiki/clone_robotics/raw -> ~$17M total (unverified), $640k angel/VC early round, Republic Crowd SAFE; investors listed; no deposit info. (S wiki)
- WebFetch crowdability.com/deals/clone -> Republic Reg CF, $30M cap, $464,143 committed of $1.24M target. (S)
- WebFetch republic.com/clone -> Clone Incorporated (DE); "has raised $640,000" from angels/VCs; campaign WITHDRAWN, investments refunded. (P campaign page)
- EDGAR full-text q="Clone Robotics" -> 0 hits; q="Clone Incorporated" -> Clone Inc /DE, CIK 0001958550, Form C filed 2023-02-24. (P)

## 6. Retriever (Labrador Systems, Inc., Los Angeles)
- EDGAR full-text q="Labrador Systems" forms=D -> Labrador Systems, Inc. CIK 0001790541, Form D filed 2020-02-14 (acc. 0001790541-20-000002). (P)
- WebFetch sec.gov/Archives/edgar/data/1790541/000179054120000002/primary_doc.xml -> equity; date of first sale 2019-09-24; offering $2,500,000; sold $2,349,999; 9 investors; signed 2019-10-08. (P)
- WebSearch: "Labrador Systems Retriever CES 2022 reservations $250 deposit early adopter price"; "Labrador Systems funding seed round Amazon Alexa Fund iRobot Ventures Series A".
- WebFetch prnewswire 301453169 (company release, 4 Jan 2022) -> early reservations open with refundable deposit; $1,500 upfront + $99-149/mo x36; "live more independently". (P)
- WebFetch prnewswire 301453173 (company release, 4 Jan 2022) -> additional $3.1M seed co-led by Amazon Alexa Fund and iRobot Ventures; SOSV returning; Grep VC. Same day as reservation launch. (P)
- WebFetch businesswire 20191015005138 ($2M pre-seed, Oct 2019) -> page returned unrelated content (fetch failure); title in search results only. (S title)
- WebFetch dot.la (5 Jan 2022) -> $5.5M total incl. $3.1M. (S)
- Wayback CDX labradorsystems.com/reserve* -> first capture 20220105022638.
- Wayback raw 20220105022638 labradorsystems.com/reserve/ -> "Early Reservation Program... $250 Refundable Deposit", home users, contiguous US; Retriever from $1,499 + $149/mo x36. (P archived)
- WebFetch labradorsystems.com (live, Dec 2026) -> "Reserve Now" link still present, no price; partners: PT/rehab, home health, senior living; newest dated news 4 Jan 2022. (P)
- WebSearch: "Labrador Systems Retriever 2025 2026 shipping customers senior living status" -> only Nov 2022 first-customer news (TechCrunch 3 Nov 2022, PRWeb). No 2024-2026 sales news found. (S)

## 7. temi (Robotemi Global Ltd; spun out of Roboteam, Israel)
- WebSearch: "temi robot preorder 2018 $1,499 Robotemi funding raised investors".
- WebFetch roboticstomorrow.com (1 Oct 2018, company release "announce the presale") -> presale $1,499 at robotemi.com and b8ta stores, US; deliveries before Christmas 2018. (P release via trade site)
- WebFetch voicebot.ai (27 Feb 2020) -> $15M Series B led by Joy Capital; ~$36M total incl. $21M end-2018. (S)
- WebFetch globes.co.il (16 Oct 2018) -> "Temi raised $58 million" (undated; likely conflates parent); ~600 units built. (S)
- WebFetch globalventuring.com (28 Dec 2018) -> $21M round led by John Wu "appears to be the first separate round for Temi"; parent Roboteam raised $12M (2015) and $50M Series B (Sep 2016). (S)
- WebFetch venturebeat.com (19 Dec 2018) -> $21M Series B for temi led by John Wu, Generali, Ogawa. (S)
- WebFetch geeky-gadgets.com (6 Sep 2017) -> "preorders open" at $1,500 (no deposit terms). (S)
- Wayback CDX robotemi.com 2017-2018; raw 20170804231535 -> "Coming soon", sign-up only; raw 20180504002522 -> full product page with "join our early adopters program" (EAP), no price in text. (P archived)
- WebFetch robotemi.com (live, Dec 2026) -> Buy/GET TEMI, $3,999; markets healthcare, hospitality, retail, enterprise; no statement about company-staff remote operation. (P)

## 8. Posha (Posha, formerly Nymble / Nymble Labs, Bengaluru & San Francisco)
- WebSearch: "Posha robot chef preorder 2024 funding seed Series A Nosh Robotics".
- WebFetch techcrunch.com 6 May 2025 -> $1,750 DTC; launched Jan 2025, first batch sold out; $8M Series A led by Accel with Xeed, Waterbridge, Binny Bansal. (S)
- WebSearch: "Nymble Labs kitchen robot funding seed raised Waterbridge Xeed 2020 2021 2022".
- WebFetch thespoon.tech (23 Jul 2025) -> $1,750 retail, $1,500 preorder. (S)
- WebFetch wiki mirror Posha_(company) (Wikipedia 2026-03 dump) -> founded 2017; seed/angel rounds 2019-2023 undisclosed; CES 2024 as Nymble; May 2025 rename + $8M A. (S)
- WebFetch thespoon.tech (27 Feb 2019) -> Nymble Labs pre-Series A, undisclosed, WaterBridge, Binny Bansal, 021 Capital. (S)
- WebSearch: "Nymble countertop cooking robot pre-order 2024 price US launch reservation".
- WebFetch livingetc.com (6 Sep 2023) -> available for US preorder at $995 incl. $100 preorder fee; ships early 2024. (S) => contradicts first-pass "2024".
- Wayback CDX nymble.in (301 redirects) and eatwithnymble.com (captures from 2023-02-02).
- Wayback raw 20230602025003 eatwithnymble.com -> "Pre Order" button, "A private chef for your kitchen", "learns your taste profile". (P archived)
- Wayback raw 20230907194653 eatwithnymble.com -> "Pre Order"; "ZERO HUMAN INTERVENTION". (P archived)
- Wayback CDX for eatwithnymble.com/* -> Internet Archive returned 503 "Temporarily Offline" (2026-12-16); retried later (see below).

## 9. ElliQ (Intuition Robotics Ltd, Israel / US)
- EDGAR full-text q="Intuition Robotics" forms=D -> 0 hits. (P, negative)
- WebSearch: "ElliQ preorder 2019 price $1,499 Intuition Robotics early adopters available to purchase".
- WebFetch intuitionrobotics.com/press/...now-available-for-pre-order (company release, 7 Jan 2019) -> pre-order $1,499 + free year premium; then $35-50/mo; elliq.com, US only; ship Summer 2019; CABHI/Baycrest study with 100 older adults planned. (P)
- WebFetch intuitionrobotics.com/press/intuition-robotics-opens-elliq-for-pre-order... (8 Jan 2019) -> pre-order open; investors Toyota AI Ventures, Samsung NEXT, iRobot. (P)
- WebSearch: "Intuition Robotics funding Series A $14 million 2017 seed $6 million 2016 Toyota Research Institute"; "Intuition Robotics raises $6 million seed iRobot Bloomberg Beta Terra Venture Partners date".
- WebFetch prnewswire 613725483 (company release, 14 Feb 2017) -> total funding $6M; iRobot, OurCrowd new; Terra (seed lead), Bloomberg Beta, Maniv existing. (P)
- WebFetch techcrunch.com 11 Jul 2017 -> $14M led by Toyota Research Institute. (S)
- WebFetch globalventuring.com 27 Dec 2017 -> $6M round incl. Mirai Creation Investment; total $26M. (S)
- WebFetch elliq.com (live Dec 2026) -> "Shop now"/membership, ships 3-5 business days; funded programs page; no remote human operators. (P)

## 10. Jennie (Tombot, Inc., Santa Clarita CA)
- EDGAR full-text q="Tombot" forms=D,C,D/A -> 0 (comma list not honoured); q="Tombot" (no filter) -> 23 filings: Tombot, Inc. CIK 0001775767 Form D 2019-05-06; Form C 2021-05-03, 2022-09-28, 2024-10-31; C/A 2025-01-02; C-AR 2022-2025; SPVs (Wavemaker 360 Tombot LLC D 2023-07-05; TOMBOT INC SPV A D 2025-01-13). (P)
- EDGAR q="Tombot" forms=D -> adsh 0001683168-19-001371 for Tombot, Inc.
- WebFetch sec.gov/Archives/edgar/data/1775767/000168316819001371/primary_doc.xml -> equity, date of first sale 2019-02-27, $690,000 offered and sold, 9 investors, signed 2019-05-06. (P)
- WebFetch sec.gov .../000177576722000002/tombot.pdf (Form C, Sep 2022), offsets 0 and 100000 -> pre-revenue; $49,889 "Kickstarter customer contractual commitments" (pre-order deposits); prior offerings: SAFEs $2,778,000 (23 Sep 2019 - 8 Nov 2021), Reg CF Seed-I $536,362 (Jul-Dec 2021), Reg D Seed-I $375,000 (Dec 2021-Aug 2022). No remote-operation statement. (P)
- WebSearch: "Tombot Jennie preorder opened deposit 2020 OR 2019 refundable reservation price" -> irrelevant results.
- WebSearch: "Tombot raises seed funding million investors 2019 2020 2024 Jennie robotic puppy" -> BusinessWire $6.1M Series A (12 Jun 2025), $7M Series A3 (22 Jun 2026).
- WebFetch businesswire 20250612089581 (company release) -> $6.1M Series A led by Caduceus; >16,000 pre-order and waitlist customers; not yet shipping. (P)
- WebFetch mobihealthnews 13 Jun 2025 -> same; preparing to ship. (S)
- Wayback CDX tombot.com 2018-2021; raw 20190703232044 and 20190823220529 -> "Pre-order" nav, "Robotic Emotional Support Animals", dementia/PTSD/autism claims; raw 20191115075420 and 20191213104529 and 20200226155517 -> "Reserve your Puppy $449 $399 ... sold-out our first litter", waitlist at no cost. (P archived)
- WebSearch: "Tombot "first litter" pre-orders sold out 2019 puppy $399"; "Tombot Kickstarter campaign robotic puppy launch date backers pledged".
- WebFetch news.marketersmedia.com (29 Mar 2019 release) -> "Tombot Launches On Kickstarter", from $299. (P release)
- WebFetch kickstarter.com/projects/tombot/tombot-affordable-robotic-companion-animals-for-se -> ran 5 Mar 2019 - 4 Apr 2019; $20,000 goal; $60,336 pledged; 233 backers. (P campaign page) => contradicts first-pass "2020 (preorder)".
- WebFetch prnewswire 301638553 (3 Oct 2022) -> Republic community round from 28 Sep 2022. (P)

## 11. Loona (KEYi Technology / 可以科技, Shenzhen)
- WebSearch: "Loona robot Kickstarter KEYi Tech launch date pledged backers 2022"; "KEYi Technology 可以科技 融资 Loona 天使轮 A轮".
- WebFetch kickstarter.com/projects/loona/loona-petbot -> fetch failed (client_error).
- WebFetch techcrunch.com 15 Sep 2022 -> Loona "went live on Kickstarter today", $20k goal passed; retail $449, early $269-299. (S)
- WebFetch prnewswire 301344958 (company release, 30 Jul 2021) -> Series B "tens of millions of dollars" led by Xiaomi and Shunwei; Source Code Capital, BlueRun follow-on; ClicBot Kickstarter 2020 ~$900k. (P)
- WebFetch dealroom.co/companies/keyi-technology -> Jul 2021 Series B $20M (tracker figure); Apr 2022 late-stage VC undisclosed. (S tracker)
- WebSearch: "KEYi Tech ClicBot Loona Series B $20 million Xiaomi 2021 funding announcement".
- WebFetch equalocean.com 27 Apr 2022 -> strategic round led by Anker Innovations, undisclosed. (S)
- WebFetch autonews.gasgoo.com 7 Jan 2026 -> ~RMB 100M round (after launch). (S)

## 12. EBO X (Enabot / 赋之科技(深圳)有限公司)
- WebSearch: "Enabot EBO X Kickstarter launch 2023 pledged family companion robot"; "Enabot 一星机器人 融资 B轮 亿元 2021 2022"; "赋之科技 Enabot 融资 红杉 亿元".
- WebFetch prnewswire 301767854 (company release, 9 Mar 2023) -> Kickstarter; early-bird $569, retail $999; elderly fall alerts, medication reminders, child crying detection. (P)
- WebFetch kickstarter.com/projects/enabot/enabot-ebo-x-family-robot-your-smart-guardian -> 9 Mar 2023 - 23 Apr 2023; goal HK$78,500; pledged HK$3,562,490; 743 backers. (P campaign page)
- WebFetch cbinsights.com/company/enabot -> latest Series B; investors HongShan, Oriental Fortune, Bohai, Longfor, Beyond Ventures; no amounts. (S tracker)
- WebFetch pitchhub.36kr.com/project/1679759682753288 -> Angel 2018-08 (Jiuhe), Pre-A 2019-04 (Haikuo Tiankong), A 2021-06 tens of millions RMB (HongShan, Longfor), B 2022-01 undisclosed (Bohai, 东方富海), C 2025-09. (S tracker)
- WebFetch baijing.cn (11 Sep 2025) -> Series C tens of millions RMB. (S)

## 13-14. Cozmo and Vector (Anki, Inc., San Francisco)
- EDGAR full-text q="Anki, Inc." forms=D and q="Anki" forms=D 2011-2019 -> Anki, Inc. CIK 0001544584: D 2012-03-15; D 2013-08-09; D 2016-06-29; D/A 2017-03-10; D 2018-09-14 (two). (P)
- WebFetch primary_doc.xml 000154458412000001 -> equity, first sale 2012-03-06, $12,790,884 sold. (P)
- WebFetch 000154458413000002 -> equity, first sale 2013-06-07, $36,700,011 sold. (P)
- WebFetch 000154458416000001 -> equity, first sale 2016-06-17, $52,499,976 sold of $81,039,560 (signed 2016-06-29). (P)
- WebFetch 000154458417000002 (D/A) -> same offering, $77,499,965 sold (signed 2017-03-10). (P)
- WebFetch 000154458418000001 -> debt + option, first sale 2018-07-18, $6,103,000. (P)
- WebFetch 000154458418000002 -> equity, first sale 2018-08-31 (after Vector launch), $17,156,064. (P)
- No Form D found for Anki's 2014 Series C. WebSearch "Anki raises $50 million Series C 2014 Andreessen Horowitz total funding $105 million"; WebFetch redherring.com -> Series C $55M led by J.P. Morgan; $105M total since 2010 (S); WebFetch techcrunch 10 Jun 2013 -> >$50M Series A+B (a16z, Index, Two Sigma). (S)
- WebSearch: "Anki Cozmo preorder June 2016 E3 $179.99 ships October"; WebFetch androidpolice.com 27 Jun 2016 -> pre-order at anki.com, $179.99, ships Oct 2016. (S); WebFetch prnewswire 300345718 (company release, 17 Oct 2016) -> Cozmo launched at retail. (P)
- WebSearch: "Anki Vector Kickstarter August 2018 launch $199 backers Anki total funding raised $200 million" -> 9to5toys/IEEE/macrumors 8 Aug 2018 (Kickstarter launch), venturebeat (shutdown, ~$200M burned). (S)

## 15. Ohmni (OhmniLabs, Inc., Santa Clara; acquired by Symbotic Dec 2024)
- EDGAR full-text q="OhmniLabs" forms=D -> 0 hits. (P, negative)
- WebSearch: "OhmniLabs Ohmni robot Indiegogo 2017 launch preorder family telepresence elderly".
- WebFetch prnewswire 300438354 (company release, 12 Apr 2017) -> Indiegogo preorders 12 Apr - 10 May 2017, $1,399 intro price; founded 2015; no investors named. (P)
- WebFetch indiegogo.com/projects/ohmni-a-robot-to-transform-how-you-communicate-kids -> metadata only ("stay close to family"). (P thin)
- WebSearch: "OhmniLabs funding seed round investors Y Combinator raised million" -> noise. WebSearch (extended): ""OhmniLabs" investment announced seed OR ..." -> Crunchbase pages.
- WebFetch vcbacked.co/company/ohmnilabs -> equity crowdfunding $332K Apr 2023 only. (S tracker)
- WebFetch crunchbase seed round page -> Access Ventures, date/amount obfuscated. WebFetch crunchbase financials -> 6 rounds, all obfuscated; acquired by Symbotic. (S tracker)
- WebSearch: "Symbotic acquires OhmniLabs date Ohmni robot discontinued" -> Symbotic release 12 Dec 2024.
- WebFetch ohmnilabs.com (live) -> "We continue to sell and support Ohmni products as part of Symbotic"; no buy button/price. (P)

## 16. Moxie (Embodied, Inc., Pasadena)
- EDGAR full-text q="Embodied, Inc." forms=D -> CIK 0001683045: D 2016-08-25, 2017-06-23, 2018-04-30, 2020-03-27, 2021-09-07, 2022-11-30. (P)
- WebFetch 000168304516000001 -> equity, first sale 2016-08-10, $3,790,345 sold. (P)
- WebFetch 000168304517000001 -> option to acquire (convertible), first sale 2017-06-01, $3,000,000. (P)
- WebFetch 000168304518000001 -> equity, first sale 2018-04-16, $12,392,076 sold of $18,750,000. (P)
- WebFetch 000168304520000001 -> equity, first sale 2020-03-13, $9,599,995 sold of $14,999,991 (signed 2020-03-27). (P)
- WebSearch: "Embodied Moxie launch April 2020 preorder $1,499 Series A $22 million Intel Capital Toyota AI Ventures" -> globalventuring ($22M Series A, Jun 2018), TechCrunch 4 May 2020.
- WebFetch prnewswire 301048022 (company release, 28 Apr 2020) -> pre-orders open on embodied.com; social-emotional development claims; investors Intel Capital, Toyota AI Ventures, Alexa Fund, Sony Innovation Fund. (P)
- WebSearch: "Embodied Moxie shutdown December 2024 OpenMoxie 2025 2026 relaunch sold again" -> Axios 10 Dec 2024 shutdown; PIRG on OpenMoxie. (S)

## 17. Miko 3 (Miko / Emotix Pvt Ltd, Mumbai; US entity Mountain View)
- WebSearch: "Miko 3 launch 2021 price Emotix funding Series B $30 million 2021 IIFL".
- WebFetch yourstory.com 12 Aug 2021 -> $28M Series B led by IIFL AMC, Mankind Pharma FO, Aroa; prior round ~4 months earlier (IvyCap, Rs 50 cr per URL, Apr 2021) and pre-Series B Rs 23 cr (Stride, Oct 2020 per URL). (S)
- WebSearch: ""Miko 3" launched 2021 United States Amazon available date Emotix announces".
- WebFetch prnewswire 301398320 (company release, 12 Oct 2021) -> pre-order on miko.ai from 12 Oct 2021, Amazon from 19 Oct; $299 ($199 intro); ships Nov; Imperial College claim (no study cited). (P)
- WebFetch cbinsights.com/company/emotix/financials -> Aug 2021 rounds, no amounts. (S tracker)
- WebSearch: "Emotix Miko raises Series A Chiratae IvyCap 2017 OR 2018 OR 2019 crore" -> entrackr: $7.5M Series A (Chiratae, YourNest) Aug 2019; Rs 18.6 cr seed (Jul 2019 per URL; probably first tranche of same A). (S, titles)

## 18. Mabu (Catalia Health, San Francisco)
- WebSearch: "Catalia Health Mabu funding Series A Khosla 2017 2018 raised million".
- EDGAR full-text q="Catalia Health" forms=D -> 0 hits. (P, negative)
- WebFetch businesswire 20171115005546 and 20170501005318 -> both returned an unrelated newsroom page (fetch failure).
- WebFetch mobihealthnews 15 Nov 2017 -> $4M pre-Series A (Ion Pacific lead; Khosla etc.); total $7.75M; patient rollout "early next year" (2018). (S)
- WebFetch mobihealthnews 1 May 2017 -> $2.5M led by Khosla; total $3.75M; pilots with pharma, health systems, home health. (S)
- WebFetch techcrunch 12 Jun 2015 -> $1.25M seed, Khosla. (S)
- WebSearch: "Catalia Health Mabu first patients 2018 contract pharmaceutical partner heart failure deployment announced".
- WebFetch venturebeat 2 Oct 2018 -> ~a dozen Kaiser Permanente CHF patients using Mabu. (S)
- WebFetch legacy.xconomy.com/?p=342706 (undated, ~spring 2017 from context) -> "first three contracts" send robots to patients' homes in May (2017); clients drug companies and health systems. (S) => first paid contracts likely 2017, earlier than first-pass 2018.
- WebFetch cataliahealth.com -> 302 redirect to an unrelated .tv domain (not followed). Company site no longer operated by Catalia. (P, negative)

## 19. Robin (Expper Technologies, Inc., Armenia / Los Angeles)
- WebSearch: "Expper Technologies Robin robot pediatric hospital teleoperated remote operator semi-autonomous".
- WebSearch: "Expper Technologies Robin funding raised seed investors million".
- EDGAR full-text q="Expper" -> 0 hits. (P, negative)
- WebFetch therobotreport.com (6 Aug 2026) -> first robot sold early 2020 to an LA dental clinic; first hospital UCLA; ~30 sites; Expper operators behind the scenes; teleoperator monitors navigation. (S, quoting CEO)
- WebFetch nbcnewyork.com (AP, 19 Sep 2025) -> Robin ~30% autonomous; remote operators control the rest. (S)
- WebFetch expper.tech blog (seed) -> redirects to robinrobot.com; WebFetch robinrobot.com -> "Book Intro Call" for facilities; no teleoperation or patient-consent statement on page. (P)
- WebFetch pan.am/en/297999 (21 Jan 2022) -> $2M seed (Starta VC, Formula VC; existing SmartGateVC); 15 units deployed in 2021. (S)
- WebFetch cbinsights expper-technologies/financials -> accelerator 18 Oct 2018; seed 24 Dec 2019 (undisclosed); $2M Jan 2022; total $2.2M. (S tracker)

## 20. aeo (Aeolus Robotics, San Francisco / Taipei)
- WebSearch: "Aeolus Robotics aeo robot elderly care facility Japan launch 2020 funding Series A $16 million".
- EDGAR full-text q="Aeolus Robotics" -> 47 hits, all GigaMedia Ltd (CIK 0001105101) 6-K / 20-F 2020-2026 (GigaMedia investor in Aeolus via convertible notes). (P)
- WebFetch sec.gov 6-K index 0001564590-20-041882 (2020-08-31) -> index only, documents not parsed. (P, thin)
- WebFetch globalventuring.com 13 Dec 2019 -> $20M from Gakken Cocofump, Medical Care Service Co., Saint-Care (nursing-care operators); mass production from Nov 2019; distributors Marubun, Carebot. (S)
- WebFetch aiwiki.ai/wiki/aeolus_robotics -> founded 2016; CES 2018 home robot; Japan deployments 2019; GigaMedia $10M convertible note 31 Aug 2020; "aeo" unveiled CES Jan 2023; RaaS/leasing. (S wiki)
- WebFetch techcrunch 4 Jan 2023 -> real use only in Japan; RaaS; can be operated remotely when necessary (operator not specified). (S)
- WebFetch aeolusbot.com (live) -> English-only site; "Get in touch", leasing plans; eldercare "residents"; no teleoperation/consent statement. (P)

## 21. Abi (Andromeda Robotics, Melbourne / Andromeda Robotics, Inc. US)
- WebSearch: "Andromeda Robotics Abi companion robot aged care funding raised Series A 2025 teleoperation".
- WebFetch startupdaily.net (8 Sep 2025) -> $23M Series A (Forerunner lead), $100M valuation; $3M seed 2024 (Purpose Ventures); $1M initial round 2023 (Galileo); Startmate 2022; aged-care trials (no paid dates). (S)
- WebFetch automate.org (A3, 4 Dec 2025) -> early free demos to residents; pre-seed ~$1M (incl. A$120k earliest); $15M Series A reported (currency/amount differs from Startup Daily's $23M - likely A$23M ~ US$15M). (S)
- WebFetch smartcompany.com.au (18 Jun 2024) -> $3M seed (Purpose Ventures) after $1M pre-seed late 2023; MACG trialled Abis and was "putting more" across homes. (S)
- WebSearch (extended): "Andromeda Abi robot teleoperat/remotely operated/puppeteer/human in the loop" -> nothing specific to Abi.
- WebFetch dealroom.co news 172891 (16 Nov 2026) -> SEC Form D: $30,020,303 sold of $75M, first sale 29 Oct 2026; mecwacare 22-robot rollout (Apr 2026); first US site Eskaton Village Carmichael; >$50M disclosed. (S citing P)
- WebFetch mikekalil.com (18 Sep 2025) -> trials from Nov 2023 in Victoria; ~$3M revenue reported by CEO (paying customers implied, no start date); no teleoperation mention. (S)
- EDGAR full-text q="Andromeda Robotics" forms=D -> ANDROMEDA ROBOTICS, INC. CIK 0002086259, Form D 2025-09-22. (P)
- WebFetch sec.gov .../000208625925000001/primary_doc.xml -> equity, first sale 2025-09-05, $14,110,182 sold of $15,749,979, 14 investors. (P) => Series A ~US$14.1-15.7M; Startup Daily "$23M" is AUD.

## 22. Norbert (Norbert Health, Inc., New York / Paris)
- WebSearch: "Norbert Health robot nursing home contactless vital signs funding seed raised".
- WebFetch news.crunchbase.com (3 Jun 2021) -> $5M Seed II (Serena, HCVC; Exor, C4, LDV, Newlab); total $8M; then a STATIONARY ambient scanner (not a robot), pre-orders for first product. (S)
- WebFetch alleywatch.com (Sep 2026) -> $14M incl. two SAFEs over ~18 months; software turns a standard mobile robot into nursing helper; live in skilled nursing facilities since Aug 2025; 96% patient acceptance claim. (S)
- WebFetch citybiz.co (2 Sep 2026) -> $14M Series A (William A. Marino/Cardinal Group lead; Exor Seeds, CareIT; angels); commercial in SNFs since Aug 2025; runs on partner robotic platforms. (S)
- EDGAR full-text q="Norbert Health" forms=D -> 0 hits. (P, negative)

## 23. Current-availability checks (live pages, fetched 2026-12-16/17)
- WebFetch 1x.tech/order -> Order Now; $20,000 Early Access with $200 fully refundable deposit; US deliveries 2026; "an Expert from 1X can remotely supervise its actions at scheduled times" ON the order page; FAQ asks whether an Expert can enter NEO at any time. (P)
- WebFetch keyirobot.com -> Loona Petbot Buy Now; family companion for kids, games. (P)
- WebFetch enabot.com -> EBO X Buy Now; "Smart Guardian Robot for Your Family". (P)
- WebFetch miko.ai -> Miko 3 bundle $249 Add to Cart; cognitive development claims. (P)
- WebSearch: "Digital Dream Labs Vector Cozmo 2.0 still sold 2026 status shipping" -> DDL Vector 2.0 shipping release (2022), robotshop forum "current situation"; no 2026 confirmation. (S)
- WebFetch jibo.com -> pre-launch page "Join the waitlist to be invited to preorder"; owner not named. (P)
- WebFetch posha.com -> Buy Now / Reserve Now; 30-day trial. (P)
- WebFetch tombot.com -> reservation waitlist only ("FREE"), cart says insufficient stock. (P)

## 24. Posha follow-up (Wayback back online)
- Wayback CDX eatwithnymble.com/* 2022-2023 (status 200) -> pages incl. /early-access (2022-04-10), /cooking-robot (2022-12-02), /early-access-copy (2023-02-02).
- Wayback raw 20220410035043 /early-access -> waitlist sign-up only for "Julia" (no payment). (P archived)
- Wayback raw 20220916194326 /experience-nymble -> demo sign-up only, no pre-order. (P archived)
- Wayback raw 20221202160300 /cooking-robot -> "Black Friday Sale! Pre-Order at just $100", Stripe checkout, refundable, $700 for first 1,000 orders, ships July 2023. (P archived) => first took money between 16 Sep and 2 Dec 2022.
- Wayback raw 20230202165202 /early-access-copy and 20230421211811 /early-access -> $100 pre-order via Stripe; ships Nov 2023. (P archived)

## 25. Added fields (coordinator request): total funding to date and consumer price
- WebSearch: "1X Technologies raises funding round 2025 OR 2026 valuation billion closed"; WebFetch sacra.com/c/1x-technologies -> A2 $23.5M, B $100M, earlier undated; Sept 2025 talks up to $1B (not closed); total ~$136.5M. (S)
- WebSearch: "Intuition Robotics total funding raised Series B extension 2023 $25 million ElliQ price per month 2026"; WebFetch blog.elliq.com/intuition-robotics-raises-25m (29 Aug 2023) -> $25M ($20M VC + $5M debt), Woven Capital lead. (P)
- WebSearch: "Embodied Moxie price $799 monthly subscription total funding raised $70 million"; WebFetch gizmodo 10 Dec 2024 -> $799; PitchBook $19M total (S, conflicts with Form Ds).
- WebFetch EDGAR Embodied Form D 000168304521000001 -> $14,140,132 (first sale 2021-08-24) (P); 000168304522000001 -> $19,249,994 (first sale 2022-11-18) (P).
- WebFetch labusinessjournal.com 19 Dec 2022 -> $19.25M per SEC filing; Moxie $999 or $149/mo rent + $39/mo subscription. (S)
- WebFetch EDGAR Jibo Form D/A 000163087515000003 -> $37,432,540 sold (first sale 2015-01-06) (P); 000163087515000004 -> $15,999,996 (2015-11-23) (P); 000163087516000006 -> $13,099,999 (2016-10-27) (P).
- WebSearch: "Miko robot company total funding raised 2023 2024 2025 round crore"; WebFetch clay.com/dossier/miko-funding -> 10 rounds incl. $2M (Apr 2018) ... $10.5M iHeartMedia (Nov 2025); totals internally inconsistent. (S tracker)
- WebSearch: "Catalia Health raises 2019 OR 2020 OR 2021 Series A funding total Mabu"; WebFetch cbinsights catalia-health/financials -> $8M total, $0.25M loan Apr 2020. (S)
- WebSearch: "temi robot company funding 2021 2022 2023 raised round total"; WebFetch dealroom.co/companies/temi -> Oct 2025 $30M late-stage; Feb 2020 $15M; $50-100M total. (S)
- WebSearch: "Labrador Systems raises 2022 2023 funding Series A total raised"; WebFetch cbinsights labrador-systems/financials -> $5.36M total. (S)
- WebFetch trysignalbase.com robin-the-robot-secures-20m -> lists a $2.0M seed Mar 2026, no primary source. (S, unverified)
- WebSearch: "ElliQ price 2025 2026 monthly membership..."; WebFetch elliq.com/products/membership -> $249 lease initiation; $59/mo monthly, $49/mo annual, $39/mo 24-month; out of stock / pre-order. (P)
- WebSearch: "Jibo ships 2017 price $899; Vector robot retail price $249.99; Tombot Jennie price announced"; WebFetch therobotreport.com jibo-social-robot-on-sale-for-899 -> $899, public shipments from 7 Nov 2017. (S)
- WebSearch: "Ohmni robot price telepresence Ohmni Supercam price 2023 subscription"; WebFetch ohmnilabs.com/products/pricing -> no prices listed; Symbotic acquisition note. (P)

## 26. Supplementary search for missed robots (2014-2026)
- WebSearch: "LOVOT United States launch English order Groove X 2025 2026" -> mostly Japanese PR Times items.
- WebFetch lovot.life/en -> regional stores: Japan web store, Youzan (China), "For Other Regions" -> lovot.bex.market (redirects to b4l.bex.market). (P)
- WebFetch b4l.bex.market -> English proxy/concierge store run by VOYAGER JAPAN, buys in Japan and ships abroad; LOVE package ~$9,680; $999/yr support renewal. (third-party)
- WebSearch: "Blue Frog Robotics Buddy robot funding raised investors crowdfunding Indiegogo 2015"; WebFetch engadget 28 May 2019 -> ~$657k Indiegogo, equity crowdfunding 2019, not shipped. (S)
- WebSearch: "Obi feeding robot Desin funding investors venture round"; WebFetch PRNewswire 300910870 (4 Sep 2019, P) -> no investors named; WebSearch "Desin Obi robotic feeding investment raised seed angel venture capital Ohio"; WebFetch daytondailynews -> launched July (2016), $4,500, "funded by individual and institutional investors". (S); EDGAR q="Desin" forms=D -> 0. (P negative)
- WebSearch: "Ageless Innovation Joy for All companion pets spun out Hasbro funding investors"; WebFetch pbn.com 16 May 2018 -> Ageless Innovation LLC acquired Joy for All from Hasbro (S); WebFetch cbinsights investor/ageless-innovation -> no funding data (S); EDGAR q="Ageless Innovation" forms=D -> Form D 2018-05-14 and 2023-07-18 (P); WebFetch primary_doc 0001740492-18-000001 -> equity $1.86M sold of $2.6M, first sale 2018-04-30 (P).
- EDGAR q="Hello Robot" forms=D -> 0 hits (P negative). WebSearch: "Hello Robot Stretch funding raised investors; Stretch marketed assistive home older adults disabilities price buy"; WebFetch TechCrunch 4 Jun 2026 (S); WebFetch BusinessWire 20260512873486 (P) -> Stretch 4 $29,950, aimed at researchers/developers.
- WebSearch: "LuxAI QTrobot funding raised investors autism home version parents buy"; WebFetch fnr.lu QTrobot highlight -> FNR grants; LuxAI launched 2016; 2025 UK at-home study. (P funder)
- WebSearch: "F&P Robotics Lio care robot funding investors raised CHF; Lio sold nursing homes" -> no amounts. (S)
- WebSearch: "Moflin Vanguard Industries Kickstarter 2021 Casio acquired; Living.ai Emo funding; Energize Lab Eilik funding" -> Moflin Indiegogo page, Casio pages. (P/S)
- WebSearch: "Living.ai Emo desktop pet robot company funding investors; Romi Mixi robot English version sold US" -> Emo product pages; Romi on heyupnow (third-party). (S)
- WebSearch: "Pillo Health robot medication home Indiegogo 2017 funding Series A investors"; WebFetch medcitynews 29 May 2019 -> $11M Series A (Stanley Black & Decker CVC lead, Samsung Ventures; existing BioAdvance, Civilization Ventures, HMH fund, Hikma). (S) => candidate to ADD.
- WebSearch: "Hyodol eldercare companion robot funding investors English sales US launch"; WebFetch mobihealthnews 17 Dec 2024 -> 430 units in Korean pilot; US export targeted 2025. (S)
- WebSearch: "Roybi Robot seed funding $4.2 million kids education robot launch preorder"; WebFetch therobotreport 28 Jun 2020 -> launched Oct 2019; $4.2M seed Jul 2019; "portable", actuation unclear. (S)
- WebSearch: "Keecker home robot Kickstarter 2015 funding raised investors"; WebFetch fastcompany 14 Oct 2014 -> Kickstarter launch; entertainment + home monitoring. (S)
- Sony aibo surfaced in Tombot search (Engadget 18 Sep 2018) -> corporate, out. Kuri (Bosch) excluded from prior knowledge, not re-searched.
