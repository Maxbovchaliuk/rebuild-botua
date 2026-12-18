# AI as an Engine of Reconstruction: a Strategy for Business in Post-War Ukraine

Consulting proposal prepared by an American University Kyiv (AUK) student team, SBA 532 "Artificial Intelligence in Business and Management", Fall 2026, for the Ministry of Digital Transformation of Ukraine and its AI Advisory Committee.

## Executive summary

Ukraine needs about USD 588 billion for recovery and reconstruction over the next 10 years (RDNA5, February 2026), but competition in reconstruction tenders is very weak. In housing reconstruction tenders created in August–November 2026, 92.8% ended with a single bidder (team analysis of Prozorro open data, 608 tenders).

The strategy makes AI an engine of economic recovery through business. Its flagship is a free state AI assistant for contractors: it matches Prozorro tenders to the capabilities of a specific company, explains budget and cost estimate in plain language and helps prepare documents. The business itself submits the bid through an accredited platform with its own e-signature.

The state gets more competition, lower prices and transparent spending. Small businesses get access to the reconstruction market. Donors get assurance that funds are spent competitively and under control.

## Context and problem

- Scale: RDNA5 (Government of Ukraine, World Bank, European Commission, UN; February 2026) estimates recovery and reconstruction needs at USD 588 billion over 10 years, almost three times Ukraine's 2025 GDP.
- Housing is the most damaged sector: 31% of total damage; housing needs are almost USD 90 billion.
- Weak competition: the Centre for Economic Strategy (CES) shows, using Prozorro data, that single-bidder procurement dominated recovery tenders for three years and that procurement in frontline regions is virtually non-existent.
- One bidder means higher prices, slower reconstruction and higher corruption risk. One reason: small firms find it hard to discover suitable tenders and to understand long technical tender documentation.

## Key data findings (Prozorro, housing reconstruction tenders created August–November 2026)

Method: all competitive Prozorro tenders (open procedures) created in the period were downloaded via the public Prozorro API; construction works were selected by CPV code 45xxxxxx; reconstruction housing tenders were selected by keywords in Ukrainian (e.g. "відновл", "пошкоджен", "збройної агресії" plus "житлов", "будинк", "квартир").

- 608 housing reconstruction tenders with expected value of UAH 3.79 billion.
- Share of tenders with a single bidder: 92.8% (completed or awarded tenders with known number of bids).
- Average number of bids per tender: 1.08.
- Median savings (expected value vs awarded price): 1.34%.
- Share of awards won by micro and small/medium firms (SME): 48.6%.
- 24.5% of tenders ended with status "unsuccessful" (no valid bids, or all bids rejected).
- Regions with most tenders: Kyiv oblast, Kharkiv oblast, Dnipropetrovsk oblast, Kyiv city, Zaporizhzhia oblast. In Kharkiv and Zaporizhzhia oblasts almost every tender had one bidder.

## Vision and goals

Vision: every construction company in Ukraine, including small firms and contractors from affected regions, can find a reconstruction project it is able to deliver within minutes and compete for it fairly.

Goals:
1. More competition: reduce the share of single-bidder reconstruction tenders.
2. SME access: increase the number of small firms and sole proprietors bidding in reconstruction tenders.
3. Regional coverage: bring contractors to regions where procurement is almost absent.
4. Savings and transparency: lower contract prices through competition and make spending clear to donors.
5. AI maturity of business: make construction one of the first mass users of AI in the Ukrainian economy.

## Five strategic pillars

1. AI access to reconstruction tenders (flagship): free AI assistant that matches Prozorro tenders to the contractor profile, explains budget and estimate, checks eligibility and prepares a document checklist.
2. AI for damage assessment and planning: satellite and drone imagery to detect damaged buildings, prioritisation of objects, benchmarking of cost estimates against similar tenders.
3. Transparency and control: AI risk indicators for discriminatory tender requirements, monitoring of contract execution via the DREAM ecosystem, open dashboard for donors, independent algorithm audit.
4. Skills and AI adoption in construction and SMEs: free course on Diia.Education, regional support hubs with chambers of commerce, university–industry internships.
5. Funding and partnerships: donor funding for the pilot (Ukraine Facility, World Bank), partnership with accredited e-procurement platforms, international storytelling "Ukraine rebuilds with AI".

Pillars 2–5 create conditions for the flagship and scale its effect. Data analysis and the demo are built around pillar 1.

## Flagship: AI assistant for contractors

How it works:
1. Contractor profile: region, types of work, staff, equipment, licences; history of past contracts is pulled automatically from Prozorro by company code (EDRPOU).
2. Tender matching: AI compares the profile with open tenders (type of work, region, expected value, experience requirements) and shows projects the firm can deliver.
3. Tender explainer: AI extracts scope of works, budget, deadlines and cost estimate from tender documents and explains them in plain language with links to the original documents.
4. Eligibility check: the service compares tender requirements with the profile and shows what is missing.
5. Bid preparation: AI produces a document checklist and draft explanations. The contractor submits the bid himself through an accredited platform with a qualified e-signature; AI never submits bids.

Who gets what:
- Contractor (foreman, small construction firm): free matching of projects with a ready budget and estimate; time saved on reading documentation.
- State: more bidders, lower prices, transparent spending, "white" contracts and taxes.
- Donors (EU, World Bank): assurance that funds are spent competitively and under control.

Scope: core is housing reconstruction. In phase 3 the same logic extends to procurement of state-owned enterprises and infrastructure (Ukrzaliznytsia, Ukrposhta and others), which also buy through Prozorro.

## Positioning against existing solutions

AI tools for tenders already exist on commercial platforms: SmartTender describes itself as the first Ukrainian company to introduce AI into Prozorro tenders, and E-Tender launched AI agents for suppliers. They are often paid, cover all procurement categories and serve platform clients. Our assistant is free, state-backed, focused on reconstruction, targets small firms and affected regions, and aims at more competition and transparency rather than helping one client win. Preferred delivery model: the state orders or subsidises the service from existing accredited platforms instead of building it from scratch.

## Implementation roadmap

- Phase 1, Preparation (months 0–3): Prozorro data and baseline KPIs, assistant prototype, partner platform. Gate 1: prototype works on real tenders.
- Phase 2, Pilot (months 3–9): 2–3 affected oblasts, housing only, contractor training, KPI measurement. Gate 2: number of bidders grows in pilot oblasts.
- Phase 3, Scaling (months 9–18): all of Ukraine, infrastructure and state-owned enterprises. Gate 3: funding for scale secured.
- Phase 4, Development (18+ months): AI damage assessment, integration with DREAM, contract monitoring.

The pilot is the key phase: if the number of bidders does not grow in pilot oblasts, there is nothing to scale.

## KPIs

Measured on Prozorro open data. Baselines are from August–November 2026. Targets are the team's proposal for the pilot oblasts after six months, to be confirmed when the pilot is designed:
- Single-bidder share of housing reconstruction tenders: baseline 92.8%, target 75% or lower. This KPI decides whether the programme moves to phase 3 (scaling).
- Average number of bids per tender: baseline 1.08, target 1.5 or higher.
- Unsuccessful tenders (no contract): baseline 24.5%, target 15% or lower.
- Median savings against expected value: baseline 1.3%, target 4% or higher.
- Micro and small firms among winners: baseline 50.4%, target 60% or higher.
- First-time bidders in pilot oblasts: measured from month 1, target set after month 1.
- Contractors using the assistant: baseline 0, target set with the platform partner.

## Ukraine's AI competitiveness compared with peer countries

The team built a composite AI competitiveness index for 17 countries: an equal-weight average of four indicators, each rescaled 0–100 within the group. Indicators: Oxford Insights Government AI Readiness Index 2025; WIPO Global Innovation Index 2025; Microsoft AI Economy Institute AI diffusion H2 2025 (share of working-age population using generative AI); IMF AI Preparedness Index 2023.

Scores: Singapore 92, United States 82, Netherlands 78, United Kingdom 76, France 74, South Korea 72, Estonia 72, Germany 70, Israel 66, China 56, Czechia 45, Lithuania 43, Poland 41, Romania 24, Ukraine 14, Georgia 11, Moldova 8. Ukraine is 15th of 17. With other weights Ukraine stays 15th or 16th.

Ukraine against the average of four peers (Poland, Lithuania, Czechia, Romania): government AI readiness 60.8 vs 63.9 (95% of peers); innovation 29.7 vs 38.7 (77%); generative AI use 9.0% vs 23.7% (38%, lowest of all 17 countries; Poland 28.5%; Microsoft links the low figure to the war); AI preparedness 0.51 vs 0.62 (82%). Conclusion: the state is almost ready, but people and businesses do not use AI yet.

The Observer Global AI Index (93 countries) gives the same order: Ukraine 64th, behind Estonia 26th, Poland 37th, Lithuania 39th, Czechia 43rd and Romania 50th. Ukraine's weakest pillar there is the commercial ecosystem (66th); its best is development (50th). Stanford's AI Index and Global AI Vibrancy Tool (36 countries) mostly measure research, investment and companies, so a country at war scores low on them by design.

How the strategy addresses the gaps: the free assistant brings AI into small firms through a real task (finding and winning tenders), which works on the use gap; training on Diia.Education and regional hubs works on skills; delivery through existing accredited platforms strengthens the commercial AI ecosystem.

## Projected impact of the flagship on Ukraine's AI competitiveness score

The assistant can move only one of the four index indicators: AI use. Best case: if AI use in Ukraine rose from 9% to Poland's 28.5% and nothing else changed, Ukraine's score would rise from 14 to about 23, close to Romania (24) but still behind Poland, Lithuania and Czechia. Assumptions: only the adoption indicator changes; other countries stand still; the indicator counts people, not firms, so firm-level use moves it only partly. A pilot in two or three oblasts would change the national score very little. The flagship is therefore judged on competition, not on the ranking: single-bidder share in pilot oblasts from 92.8% to 75% or lower, average bids from 1.08 to 1.5.

## Cost versus impact

The full cost is not estimated yet; it is the first task of phase 1. Value: in August–November 2026 single-bidder housing tenders were worth UAH 2.16 billion. Competitive tenders saved a median 8.0%, single-bidder tenders 1.2%. Closing that gap would have saved about UAH 150 million in four months, roughly UAH 450 million a year from housing alone (simple extrapolation from only 27 competitive tenders with savings data, a rough guide, not proof). The pilot is paid by donors, and the programme scales only if single bidding falls, so the risk to the state budget is small.

## Gap analysis against the government's AI strategy

The Ministry of Digital Transformation presented a draft National AI Strategy at the WINWIN Summit in November 2025 and published an updated draft with an operational plan for public consultation in March 2026. Its two priority sectors are defence and education. The Ministry also launched the WINWIN AI Center of Excellence and Diia.AI.
Already addressed by the government: government readiness, AI in public services, AI in defence and education. Partly addressed: AI skills (in education, not aimed at small business). Not addressed, as far as the team found: AI for the business side of reconstruction; a free tool that helps small contractors bid in public tenders; AI risk indicators for reconstruction tender requirements. The team proposes AI for reconstruction as a third priority next to defence and education.

## International experience and lessons

No country was found with a free AI assistant for bidders. The closest are control tools: Brazil's ALICE checks notices and bids before contracts are signed (2023: about 191 thousand purchases analysed, 203 audits covering R$27 billion); South Korea's BRIAS scores bid-rigging signals, with the number of bidders as a core signal; the EU's Arachne gives risk scores to EU-funded projects and contractors using 100+ indicators. In Ukraine, SmartTender and E-Tender sell paid AI helpers. Lessons used: open data makes these tools work; a person always takes the final decision; control alone acts after competition has failed, so the assistant is paired with ALICE-style risk indicators from day one.

## Biggest risk

The single biggest risk: corruption moves from the auction to the tender requirements, so more firms read tenders but still cannot qualify, and single bidding stays high. Mitigation: launch risk indicators for tailored requirements together with the assistant, not later; record which requirement blocks a firm; add a pilot KPI for the share of first-time bidders who pass qualification.

## Funding

- Ukraine Facility (EU): reform and recovery funding, suitable for digital transparency tools.
- World Bank: co-author of RDNA5, funds housing recovery programmes.
- Bilateral donors and technical assistance projects (e.g. support for Prozorro and DREAM).
- State budget and state recovery funds: maintenance after the pilot.
- Private partners: accredited platforms and IT companies as implementers.
Cost of the pilot and of full roll-out is an open question to be estimated.

## Risks and mitigation

- AI makes mistakes in matching or estimate interpretation → every answer links to the source document; the final decision is the contractor's.
- Legal liability for submission → AI only prepares; the business submits and signs.
- Corruption moves elsewhere (tailoring tender requirements for a favoured firm) → risk indicators for discriminatory requirements, public algorithm audit.
- Low digital skills of small contractors → simple interface (chat, messenger), training via Diia.Education and chambers of commerce.
- More bidders can mean more unreliable contractors → check contract history and beneficial owners in open registers.
- War: shelling and lack of people in frontline regions → pilot in affected but more stable oblasts with many firms and large volumes, such as Kharkiv and Dnipropetrovsk, then expand.
AI does not remove corruption by itself; it reduces corruption risks through competition.

## Sources

- RDNA5, Ukraine Fifth Rapid Damage and Needs Assessment, February 2026 (World Bank, Government of Ukraine, European Commission, UN).
- Centre for Economic Strategy (CES), "Public procurements in Ukraine's recovery: opportunities and challenges", 2026.
- Prozorro public API (public-api.prozorro.gov.ua), team analysis.
- Mind.ua and Liga.net coverage of AI tools on SmartTender and E-Tender.
- Interfax-Ukraine: public investment management system DREAM to have its own AI.
