# Election Watch

Source-led global election and political information project.

## Election and polling refresh

The GitHub Actions workflow checks the Global Election Index election feed and ADAFP published poll feed every six hours. It preserves the last good data snapshot if a provider is unavailable. It retries the Git push from the newest main branch if another update arrives during a run.

- Election data: Global Election Index, https://electionindex.org/
- Polling data: ADAFP Pan-African Polls, https://polls.adafp.org/
- Coverage is limited by what each upstream provider publishes. No missing poll or election date is invented.

## Policy positions and manifesto evidence

`scripts/refresh_policies.py` imports the Manifesto Project Main Dataset (currently pinned to MPDS2026a) into `data/policies.json`. The dataset provides comparable human-coded party manifesto content across a subset of countries and parties. It does **not** cover every country and does not establish the personal views of individual politicians.

To enable it:
1. Register for a free research account at https://manifesto-project.wzb.eu/.
2. Generate an API key in your profile.
3. In GitHub, open Settings -> Secrets and variables -> Actions -> New repository secret.
4. Name the secret `MANIFESTO_API_KEY` and paste the key as its value.
5. Run the **Election Watch data refresh** workflow once from the Actions tab.

The importer writes manifesto topic percentages, party, country, election date, dataset version, source attribution and a coverage status for every country listed in `data/countries.json`. Percentages are topic emphasis in coded manifesto text; they are not a claim that a party supports or will implement the topic.

The site separately supports curated leader/minister statements, manifesto promises, parliamentary votes and enacted policies in `curated_positions`. Those require individual primary-source verification and are not fabricated from manifesto category scores.

## Editorial source policy and curated positions

The site prioritises Al Jazeera reporting for political and international-affairs research. Each published entry must state who made the claim, what was actually said or done, the date, the evidence type, and a direct source link. Where possible, link the primary record as well (official government statement, parliamentary vote, gazette, court document, UN record or election authority).

Do not use partisan lobbying organisations, advocacy campaigns, or explicitly pro-Israel political agencies as the sole authority for a factual claim. Advocacy material is not a substitute for a primary record or independent corroboration. Sources are assessed for traceability and evidential quality, not simply accepted or rejected based on whether their conclusions align with a political viewpoint.

The site’s rule classifies documented public support for Israeli government policy or actions as a **con**. This is a disclosed editorial judgement, not an objective scientific score and not evidence of criminal responsibility. Candidate proposals, government policy, statements, votes and implemented actions must be labelled separately.

Manually researched entries live in `curated_positions` inside `data/policies.json`. The automated Manifesto Project importer preserves those records and must not overwrite them.


## Individual leader and minister evidence files

The site loads two leadership sources:

- `data/leaders.json`: discovery of heads of state and heads of government. Wikidata is only a discovery index and must not be treated as authoritative. The corrected query excludes dissolved country entities and deceased people, and separates head-of-state from head-of-government roles.
- `data/officials.json`: curated senior ministers and presidential envoys whose office or role is identified in a cited source. This file is separate so the automated leadership refresh cannot overwrite it.

Run **Refresh verified leadership index** from GitHub Actions to refresh the national head-of-state/head-of-government discovery index. It also runs weekly. The query does not provide a complete minister, mayor or legislature directory.

The curated policy dataset now contains 75 sourced records as of 1 January 2027, including a first batch of leader- and minister-specific entries. The website shows an individual evidence-file count and does not automatically assign a country's entire record to every officeholder. Coverage is still incomplete: the target of 10–20 verified records for every president, prime minister and major minister has **not** been reached. The number shown on each profile is the number of records actually linked to that individual, not a completeness score.

Policy cards identify the evidence type (for example, signed law, public statement, government action, court ruling or proposal). A proposal is not displayed as an implemented policy; a government action is not automatically attributed to an individual unless the source supports that link. Records should link to the original report or primary document, include a verification note, and be updated when later events change their status.

## Legal records

`data/legal.json` remains a curated dataset. Entries must distinguish allegations, investigations, warrants, indictments, pending proceedings, official findings, final judgments and convictions. Empty coverage does not mean no proceedings exist.

## Leadership

Wikidata's Query Service was rate-limiting requests during the last workflow run. The six-hour workflow no longer depends on that service, so its outage cannot break election/poll/policy updates. The existing leadership discovery script remains available for a separate later integration.

## Editorial standards

- Separate public statements, manifesto promises, votes, enacted policies and measured outcomes.
- Do not infer personal motives or personal beliefs from party labels.
- Publicly documented support for Israeli government policy/actions is classified in Pros & Cons under the site's declared editorial rule, with exact evidence; it is not proof of personal criminal responsibility.
- Distinguish direct contributions, independent expenditures, Super PAC spending and individual donors.
- Never invent polls, election dates, positions or legal findings.

## Sources and methodology

- Manifesto Project API documentation: https://gitlab.manifestoproject.wzb.eu/information/documents/api
- Manifesto Project dataset: https://manifesto-project.wzb.eu/datasets
- IPU Parline API: https://data.ipu.org/data-tools/api/
- Wikidata EveryPolitician project: https://www.wikidata.org/wiki/Wikidata:EveryPolitician
- OpenSanctions PEP dataset: https://www.opensanctions.org/datasets/wd_peps/
