# Synter for Perplexity

Connect Perplexity Computer and the Perplexity Agent API to **Synter** — one hosted MCP server spanning **30+ ad platforms** (Google Ads, Meta, LinkedIn, Microsoft Ads, Reddit, TikTok, X, Pinterest, Snap, Amazon Ads & DSP, Apple Ads, Walmart Connect, Instacart, StackAdapt, Vibe CTV, SA360, DV360, Taboola, Demandbase, Impact, OpenAI Ads, and more), plus **GA4, Google Search Console, PostHog, Mixpanel, HubSpot, Attio, Salesforce, and Shopify**.

New campaigns are always drafted paused, and spend-affecting changes wait for your explicit approval. Need strictly read-only reporting? Connect the dedicated read-only endpoint (`https://mcp.synterai.com/mcp/directory`, OAuth scope `tools:read`).

## What's included

| File | Purpose |
| --- | --- |
| [connector.json](connector.json) | Connector metadata (full + read-only MCP URLs, auth, logo, links) |
| [LISTING.md](LISTING.md) | Paste-ready Perplexity listing metadata and example prompts |
| [AGENT.md](AGENT.md) | Paste-ready Perplexity Space / Project agent instructions |
| `skills/` | 33 curated Synter Agent Skills (`SKILL.md` folders) |
| `dist/skills/` | Ready-to-upload `.zip` bundles for Perplexity Computer |
| `examples/` | Perplexity Agent API Python and cURL examples with `require_approval: "always"` |

## Connect in Perplexity Computer

1. In Perplexity, open **Computer** and choose **Connectors** in the left sidebar.
2. Click **+ Custom connector**.
3. Enter:
   - **Name:** `Synter` (or `Synter Marketing Analytics` for read-only)
   - **MCP Server URL:** `https://mcp.synterai.com` (full, approval-gated) or `https://mcp.synterai.com/mcp/directory` (strictly read-only)
4. Click **Add** and sign in through the Synter browser OAuth prompt.
5. Connect your ad accounts, analytics, and CRMs at [synterai.com/settings/credentials](https://synterai.com/settings/credentials).

## Upload Skills to Perplexity Computer

1. In Perplexity, open **Computer > Skills** and click **+ Create skill**.
2. Upload any `.zip` from `dist/skills/` (start with `quickstart.zip`, `report.zip`, `conversion-tracking.zip`, and `pixel-capi-auditor.zip`).
3. Optionally paste [AGENT.md](AGENT.md) into your Space instructions so approval and metric-accuracy guardrails stay active across threads.

| Skill | Use it for |
| --- | --- |
| `ad-copy-generation` | Write ad copy that fits the platform and passes policy — Google RSA headlines and descriptions, social primary text and hooks, and variations for testing. Use when a user needs ad copy, headlines, descriptions, RSA assets, or fresh variants for underperforming ads. |
| `ad-policy-compliance` | Checks ad creative and landing pages against platform advertising policies for Google, Meta, LinkedIn, TikTok, and Reddit. Use when pre-checking ads for policy compliance, fixing rejected ads, reviewing restricted content, or navigating industry-specific ad rules; verify sensitive categories against live platform policy before launch. |
| `anomaly-detector` | Catch spend spikes, CTR or conversion-rate drops, budget runaway, and metric outliers across campaigns, and set sane alert thresholds. Use when a user asks why spend or performance changed suddenly, wants monitoring or alerts, or something looks off in the numbers. |
| `attribution` | Measure which platforms and touches actually drive conversions across channels, compare attribution views, and read assisted conversions and conversion paths. Use when a user asks what is really working, wants cross-platform attribution, or questions a single platform's self-reported numbers. |
| `audience` | Review existing audiences and plan account-specific targeting, exclusions, and targeting and list requirements. |
| `audience-expansion-strategy` | Expand targeting without wrecking CPA — lookalike ladders, seed quality, audience layering, and exclusion hygiene across platforms. Use when a user wants to scale beyond exhausted audiences, build lookalikes, fix audience fatigue, or set up exclusion lists. |
| `campaign-structure-auditor` | Audit a Google Ads account's structure — ad group focus, keyword duplication, match-type distribution, cross-campaign conflicts, and naming consistency. Use when a user wants an account audit, asks why an account is hard to manage, or suspects duplicate keywords or messy structure. |
| `competitor-analysis` | Research competitors' advertising — the creative they run, their angles and offers, and where they compete for the same auctions. Use when a user wants competitive research, creative inspiration, to see what rivals are running, or market positioning for ads. |
| `connect` | Connect ad accounts and GA4 through the Synter browser flow and verify the selected workspace. |
| `conversion-tracking` | Verify available conversion and pixel diagnostics before launch; hand off tag changes to the account owner. |
| `creative-fatigue-detector` | Diagnose creative fatigue; refresh cadence; when to swap/rotate ads; frequency caps; CTR drop / CPM rise signals; per-platform creative lifespans. |
| `dayparting` | Analyze hour-of-day and day-of-week performance and set ad schedules and bid modifiers to spend when conversions happen. Use when a user wants to optimize ad scheduling, set dayparting, find the best times to run ads, or cut spend during dead hours. |
| `executive-reporting` | Build C-suite and board ad reports — blended ROAS, month-over-month and year-over-year, pacing, and a plain-English narrative of what happened and what to do. Use when a user wants an executive summary, a board report, or a monthly performance review across platforms. |
| `first-party-data-strategy` | Build a post-cookie first-party data strategy — Enhanced Conversions, server-side tracking, Consent Mode v2, and planning how to use owned data for targeting. Use when a user wants to recover lost conversion data, set up Enhanced Conversions or CAPI, implement consent mode, or plan for cookie deprecation. |
| `geo-integrity-audit` | Check intended geography against available campaign settings and delivery evidence; identify unverified targeting before launch. |
| `help` | Explain the Synter plugin's skills, MCP connection, OAuth sign-in, and support options. Use when the user asks what Synter can do or how to get help. |
| `landing-page-creation` | Prepare landing-page copy and an implementation brief using the advertiser's verified brand, offer, and conversion destination. This directory package does not publish websites. |
| `launch` | Plan and launch a cross-platform ad campaign — strategy, targeting, creative, budget, and preflight — then ship it on the user's approval. Use when a user wants to launch, build, or run a new campaign on one or more platforms (Google, Meta, LinkedIn, Reddit). |
| `learn` | Capture reusable corrections, guardrails, and verified fixes into Synter MCP workspace SOPs with Agent-Shield scanning and explicit approval. Use when the user runs /learn or asks to persist a workflow rule. |
| `linkedin-ads-targeting` | Build LinkedIn Ads audiences with job title, seniority, and company targeting, ABM company lists, lookalikes, and lead gen form optimization. Use when building LinkedIn audiences, setting up ABM, choosing ad formats, optimizing lead gen forms, or estimating LinkedIn costs. |
| `llm-visibility-audit` | Assess brand discoverability using supplied AI-search results, website content, and crawl evidence. Distinguish observed citations from untested recommendations. |
| `media-plan` | Build a full media plan — objective, channel mix, budget split, projected CPM/CPC/CPA, and a first test flight — before any campaign is built. Use when a user wants a media plan, a budget allocation across platforms, or a go-to-market for a launch. |
| `negative-keywords` | Mine and manage negative keywords from search-term reports to stop wasted spend, and detect match-type bleed and cross-campaign conflicts. Use when a user wants to cut wasted spend, clean up search terms, build negative lists, or fix irrelevant clicks on Google or Microsoft Ads. |
| `optimize` | Improve campaign performance — reallocate budget by ROAS, recommend bid changes for manual application, kill losers and scale winners, and catch anomalies across platforms. Use when a user wants to cut wasted spend, improve ROAS/CPA, rebalance budget, or act on what's underperforming. |
| `pixel-capi-auditor` | Audit client-side pixels and server-side Conversions API implementations across Meta, Google, TikTok, LinkedIn, Reddit, and Microsoft — setup, Event Match Quality, deduplication, and click-ID capture. Use when conversion counts disagree between platforms, EMQ or match rates are low, or tracking needs verification before scaling spend. |
| `platform-benchmarks` | Ground channel-mix and budget-split decisions in typical CPM, CPC, and CPA ranges per platform, and set realistic performance expectations. Use when a user asks what to expect on a platform, how to split budget across channels, or whether their numbers are normal. |
| `quickstart` | Sign in to Synter through browser OAuth, confirm the workspace and connected ad accounts, and run a first report or campaign plan. Use when the user is new to Synter or asks how to get started. |
| `replicate` | Rebuild an existing campaign from one ad platform onto another — read the live structure on the source platform, map it to the target platform, and ship a matching campaign. Use when a user wants to copy, port, clone, duplicate, mirror, or replicate a campaign across platforms (e.g. "build my Google campaign on Microsoft", "run this Meta campaign on TikTok too", "copy my Search campaign to Bing"). |
| `report` | Build a cross-channel performance report — spend, conversions, CPA/ROAS, attribution, and an executive narrative. Use when a user asks how campaigns are doing, wants a weekly/monthly report, a board/exec summary, or to reconcile numbers across platforms. |
| `roas-calculator` | Calculate ROAS, CPA, break-even, max CPC, and campaign profitability from real spend and revenue, and set realistic targets. Use when a user asks whether a campaign is profitable, what ROAS or CPA they need, what to bid, or wants the unit economics behind ad spend. |
| `ugc-creative-brief` | Write creator briefs with verified brand context, hooks, shot lists, claims, deliverables, and usage-rights requirements. Use when planning creator-style ads. |
| `utm-builder` | Build consistent, correctly structured UTM parameters for ad URLs so traffic shows up cleanly in analytics. Use when a user needs UTM tags, tracking URLs, campaign links, or their analytics source/medium data is a mess. |
| `video-ad-scriptwriter` | Write platform-specific video ad scripts with second-by-second timing marks — YouTube bumpers and pre-roll, TikTok native, Reels, and 30s narrative ads. Use when writing video scripts, storyboarding an ad, improving hook rates, or briefing video generation. |

## Use with the Perplexity Agent API

Add `https://mcp.synterai.com` (or `https://mcp.synterai.com/mcp/directory`) as a Streamable HTTP connector on your Project connectors page, copy the connector ID, and run [examples/agent_api.py](examples/agent_api.py) or [examples/agent_api.sh](examples/agent_api.sh). Keep `"require_approval": "always"` enabled whenever using the full read/write endpoint.

## Privacy, support, and security

[Website](https://synterai.com) · [Docs](https://synterai.com/docs/mcp) · [Privacy](https://synterai.com/privacy) · [Terms](https://synterai.com/terms) · [Security](SECURITY.md) · [Support](https://synterai.com/contact)
