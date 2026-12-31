# Election Watch

Election Watch is a public-interest political research dashboard covering countries and political systems worldwide.

## Current build

- Global country directory, including all Middle Eastern countries and broad coverage across every region.
- Search and regional filtering.
- Country dossier with four tabs: Overview, Policies, Pros & Cons, and War Crimes & Legal Record.
- Election categories explicitly include presidential/executive and parliamentary/legislative contests; the research model also includes midterms, snap elections and referendums where relevant.
- Source directory linking to UN, International IDEA, IFES, IPU Parline, Wikidata and OHCHR resources.
- Evidence-first language and explicit distinction between verified findings and information still awaiting research.

## Important data status

The current interface is the first functional UI layer. Country entries are present, but leader names, election dates, policy records, campaign-finance findings and legal records are not yet populated. The interface deliberately labels these as unverified rather than inventing information. A country appearing in the directory does not imply that its profile has been fully researched.

## Profile structure

1. **Overview** — current head of state, head of government, governing party or coalition, political system, biography, ideology, stated motives and all relevant election cycles.
2. **Policies** — economy, immigration, Israel–Palestine, foreign policy, alliances, defence, civil liberties, energy and social policy.
3. **Pros & Cons** — measurable achievements and positive outcomes alongside criticisms, adverse outcomes and public-interest concerns. A politician's publicly documented support for Israeli government policy or military action may be listed as a con, with the relevant statements/votes and UN context. It is not, by itself, described as a war crime.
4. **War Crimes & Legal Record** — final judgments and convictions, UN investigations and findings, warrants, pending proceedings and allegations, each accurately labelled by legal status.

## Israel policy and AIPAC evidence rules

- Record public positions using direct statements, official policy documents, parliamentary votes and reliable reporting.
- Where a politician supports Israeli government policy or military action, record that stance in **Pros & Cons** as a policy criticism where evidence supports it. Explain relevant UN findings or documented concerns; do not infer individual criminal liability from political support.
- Record AIPAC-related political spending only when supported by public campaign-finance records or other reliable documentation.
- Distinguish direct PAC contributions, independent expenditures, Super PAC spending, endorsements and other forms of political support. Do not say a politician personally received money when the record only shows independent spending.
- State amounts, dates, election cycles, source links and the legal recipient where available.

## Legal and editorial standards

Never collapse these categories into one:
- final court conviction or judgment;
- formal charge or indictment;
- arrest warrant;
- UN commission, rapporteur or investigative finding;
- pending proceeding;
- credible allegation;
- political criticism or opinion.

Attribute each finding to its source, include dates and scope, link to the underlying document, and include a response or denial where relevant. A UN finding is important evidence but is not automatically a criminal conviction.

## Data sources to integrate

- International IDEA and national election management bodies for election calendars and results.
- IFES Election Guide for election records.
- IPU Parline and official parliamentary sites for legislative composition and parliamentary elections.
- Official presidency, cabinet and government sites for officeholders.
- UN Security Council, OHCHR, commissions of inquiry and treaty bodies for UN records.
- International courts and tribunals for judicial records.
- Official campaign-finance disclosures and regulator databases for political spending.

## Run locally

This is a static site. Serve the repository root with any static web server, or deploy it with GitHub Pages / Netlify. The country directory is loaded from `data/countries.json`.
