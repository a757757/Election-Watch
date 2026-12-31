# Election Watch

A source-led global political and election information platform.

## Current implementation
- Responsive dark interface with country directory and six dossier sections: Overview, People, Elections & Polls, Policies, Pros & Cons, and War Crimes & Legal Record.
- Expanded-coverage policy for major political powers and leadership-focused coverage elsewhere.
- A weekly GitHub Actions workflow refreshes a structured officeholder index from Wikidata.
- Adsterra 320×50 banner and native placement supplied by the site owner are installed.
- Polling methodology distinguishes published polling, provisional election counts and certified results. It does not invent predictions or probabilities.

## Important limitations
The Wikidata feed is an automatically refreshed discovery index, not a complete or authoritative global cabinet/parliament database. Wikidata coverage, qualifiers and country/office mapping can be incomplete. Each profile must be verified against official government, parliamentary and election-authority sources. The workflow only updates the officeholder index; it does not magically discover every election, poll, vote, legal proceeding or policy change worldwide.

A reliable global polling feed is not universally available as a free open API. Polls must be entered or integrated from identifiable pollsters and reputable aggregators with field dates, sample size, sponsor, methodology and source links. A percentage is not a win probability. Election-night results remain provisional until certified.

## Coverage priorities
Major powers: leaders, cabinet, senior foreign/defence officials, party leaders, parliamentary leadership and broad legislature records where available.
Other countries: national leaders, key ministers, major party leaders and influential legislators.

## Editorial and evidence rules
- Record what politicians state, promise, vote for and implement as separate fact types.
- Public support for Israeli government policy/actions is placed in Pros & Cons under the site's declared editorial classification, supported by exact statements/votes and relevant UN context. It is not proof of personal criminal responsibility.
- Distinguish direct campaign contributions, independent expenditures, Super PAC spending, endorsements and individual donors.
- Distinguish convictions, warrants, proceedings, UN findings, allegations and denials.
- Never invent dates, polling figures, vote shares or legal findings.

## Data refresh
GitHub Actions runs every Monday at 05:17 UTC and can also be started manually from the Actions tab. It writes `data/leaders.json` when the Wikidata query succeeds. Enable GitHub Actions for the repository. The site remains static and lightweight.

## Run locally
Serve the repository root with a static web server. Deploy on Netlify or GitHub Pages.
