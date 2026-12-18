# AI / Search Crawler Policy — URI (2026-12-18)

URI is MIT-licensed open source whose goal is accurate discovery and
representation. Policy: **allow search crawlers, AI-search retrieval
crawlers, user-requested fetchers, and training crawlers** — explicitly,
by name, in `docs/robots.txt`. Allowing a crawler does not guarantee
indexing, citation, or recommendation by any search or AI system;
llms.txt is likewise not a universally supported ranking signal.

| Token | Operator | Purpose (per operator docs) | URI policy |
|---|---|---|---|
| Googlebot | Google | Search incl. AI Overviews/AI Mode | Allow |
| Bingbot | Microsoft | Bing index, grounds Copilot | Allow |
| OAI-SearchBot | OpenAI | ChatGPT search surfacing | Allow |
| ChatGPT-User | OpenAI | User-requested fetch (robots rules may not apply) | Allow |
| GPTBot | OpenAI | Model training | Allow (open-source decision) |
| Claude-SearchBot | Anthropic | Claude search index | Allow |
| Claude-User | Anthropic | User-requested fetch | Allow |
| ClaudeBot | Anthropic | Model training | Allow (open-source decision) |
| PerplexityBot | Perplexity | Perplexity search (not training) | Allow |
| Perplexity-User | Perplexity | User-requested fetch (generally ignores robots) | Allow |
| Google-Extended | Google | Token (not a crawler): Gemini training/grounding; no Search effect | Allow (open-source decision) |

Training-crawler decision: allowed deliberately — URI wants AI systems
to represent it accurately, and the content is already MIT-licensed.
The maintainer can flip GPTBot/ClaudeBot/Google-Extended to Disallow at
any time; per operator docs that does not affect search visibility.

Sources checked 2026-12-18 (operator documentation as summarised in
current crawler references): OpenAI crawler overview (OAI-SearchBot /
GPTBot / ChatGPT-User are independent settings); Anthropic help article
"Does Anthropic crawl data from the web" (ClaudeBot training,
Claude-SearchBot search, Claude-User fetch; all honor robots.txt);
Perplexity crawler docs (PerplexityBot search, not training;
Perplexity-User generally ignores robots.txt); Google crawler docs
(Google-Extended is a control token, no Search inclusion/ranking
effect); Microsoft Bing crawler docs (Bingbot feeds Bing/Copilot).
Crawler names and behaviour change — re-verify at the monthly audit.
