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

Measured on Prozorro open data; baselines from August–November 2026, targets set by the team:
- Share of single-bidder reconstruction tenders (baseline 92.8%).
- Average number of bids per tender (baseline 1.08), by region and month.
- Savings: (expected value − contract price) / expected value (baseline median 1.34%).
- Share of awards won by SMEs and sole proprietors (baseline 48.6%).
- Tenders in frontline and affected regions: number and value by oblast.
- Service usage: active contractors, bids submitted after matching.
- Speed from announcement to contract, days.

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
- War: shelling and lack of people in frontline regions → pilot in relatively safe affected oblasts, then expand.
AI does not remove corruption by itself; it reduces corruption risks through competition.

## Sources

- RDNA5, Ukraine Fifth Rapid Damage and Needs Assessment, February 2026 (World Bank, Government of Ukraine, European Commission, UN).
- Centre for Economic Strategy (CES), "Public procurements in Ukraine's recovery: opportunities and challenges", 2026.
- Prozorro public API (public-api.prozorro.gov.ua), team analysis.
- Mind.ua and Liga.net coverage of AI tools on SmartTender and E-Tender.
- Interfax-Ukraine: public investment management system DREAM to have its own AI.
