# Election Watch

A source-led global political and election information platform.

## Live data connections

- **Global Election Index**: public REST API for national elections and referendums. Election Watch refreshes the feed every six hours and keeps records for recently passed dates as well as upcoming elections. Data is CC BY 4.0 and attributed to Global Election Index.
- **ADAFP Pan-African Polls**: public API for published polling records. The connected feed is regional, with voting-intention coverage limited to the countries and polls the provider has published. It is not a global poll feed. Data is CC BY 4.0 and attributed to ADAFP.
- **Wikidata**: weekly discovery index for heads of state and government only. It is not authoritative and is not a complete cabinet or parliament feed.

## Refresh and limitations

The GitHub Actions workflow is scheduled every six hours. GitHub may delay scheduled jobs, and the site can only update after a workflow successfully fetches the upstream source and commits changed JSON. A scheduled workflow is not a guarantee of instant breaking-news detection. Users should check the source links, particularly when an election date changes or voting is underway.

The election feed is primarily national-level. Local elections and snap elections may be absent or added after announcement. The UI marks past election dates as past and does not treat them as future events; a passed date is not itself a verified result.

The open poll feed currently covers Africa, and actual voting-intention poll coverage is narrower than the election calendar. No polls are fabricated to fill countries with missing data. Poll figures are kept separate from vote counts and certified results. No win probabilities are generated without a documented validated model.

## Policies and political positions

`data/policies.json` is the curated evidence dataset. It is intentionally not auto-filled from party labels or inferred ideology. Each record must include the political actor, topic, date, fact type (public statement, manifesto promise, parliamentary vote, enacted policy or measured outcome), a factual description and source URL. It is currently an empty starter dataset: country-by-country policy research and verification still needs to be populated.

## Legal records

`data/legal.json` is the curated legal-record dataset. It is currently an empty starter dataset. Entries must cite the issuing body and distinguish allegations, investigations, warrants, indictments, pending proceedings, official findings, final judgments and convictions. An empty record set is not evidence that no proceedings exist.

## Coverage priorities

Major powers: leaders, cabinet, senior foreign/defence officials, party leaders, parliamentary leadership and broad legislature records where structured sources are available.
Other countries: national leaders, key ministers, major party leaders and influential legislators.

## Editorial standards

- Record what politicians state, promise, vote for and implement as separate fact types.
- Public support for Israeli government policy/actions is placed in Pros & Cons under the site's declared editorial classification, supported by exact statements/votes and relevant UN context. This classification is not proof of personal criminal responsibility.
- Distinguish direct campaign contributions, independent expenditures, Super PAC spending, endorsements and individual donors.
- Never invent election dates, polling figures, vote shares, policy positions or legal findings.

## Deployment

Serve the repository root with a static web server. Deploy on Netlify or GitHub Pages. Enable GitHub Actions in repository settings. The site is static and the browser fetches the latest committed JSON without reusing a stale cached copy.
