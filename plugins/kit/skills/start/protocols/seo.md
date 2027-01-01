# SEO

For public pages that should be found in a search engine. Not for an app behind a sign-in, or for a page that nobody would search for.

Reading the code finds many of the faults. What it does not show is what the server really answers: a header added by the host, a setting left over from testing, a file that another tool generates. So the published site is tested first, and the code is where it gets fixed.

"My site does not appear" asks for a diagnosis: it ends in a report, and nothing changes until the developer chooses.

## 1. Two facts to ask for

- **The public address.** Test there. If it cannot be reached, start the site as in production, and say in the report that the host, the CDN and the environment settings were not tested.
- **What Search Console says,** if they have it: the reason in the page indexing report and the URL inspection of one page that fails. It is the only source that knows what Google saw. Ask them to paste it.

## 2. One table for the whole site

For more than a handful of pages, write a short script that starts at the home page and at the sitemap, follows the links, and prints one row for each address: status, where it redirects, whether robots.txt allows it, `noindex` in the HTML and in the `X-Robots-Tag` header, canonical, title, and how many pages link to it. Keep it gentle: one request at a time, only on their site. Almost everything below is read from that table.

Check in this order. The first three rows decide whether a page can appear at all. The others, how well it does.

| # | It is right when | What is often missed |
|---|---|---|
| 1 | **It can be indexed.** It answers 200, robots.txt allows it, and there is no `noindex` | The header. Also, if robots.txt blocks the page, Google never sees its `noindex`, or that you removed it |
| 2 | **It can be read.** The main text and the links are in the HTML | If a script adds them, robots.txt must also allow that script and the addresses it calls. Only `<a href>` counts as a link, not `onclick` |
| 3 | **One address for each page.** Redirects, canonical, internal links and sitemap agree, with the same `https`, `www` and final slash | A canonical copied from the home page, which asks Google to show the home page instead |
| 4 | **What does not exist answers 404** | A "not found" page with a 200 |
| 5 | **Title and description are its own** | The same one in a whole section |
| 6 | **The sitemap lists only addresses that answer 200 and are canonical,** and robots.txt points to it | `lastmod` is the real date of the change, or it is ignored. Google does not use `priority` or `changefreq` |
| 7 | **Another page links to it** | Pages that are only in the sitemap |
| 8 | **Structured data describes what the page shows,** and the type is still in [Google's list](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) | Ratings that are not on the page. The stars of a business on its own site are not shown either. FAQ no longer gives a rich result |
| 9 | **With several languages, each version lists all the others and itself** | A link in only one direction |
| 10 | **It is fast for real visitors:** LCP up to 2.5 s, INP up to 200 ms and CLS up to 0.1, in 75 % of the visits | Lighthouse helps to find the cause. Whether it passes is in Search Console or the [CrUX API](https://developer.chrome.com/docs/crux/api) |

## 3. If it is already indexed and nobody arrives

Then the problem is not technical, and the data is in the performance report of Search Console:

- searches where the site is between positions 5 and 20: the page exists and is almost there
- one search shared by several pages of the site: choose one and link the others to it
- many impressions and few clicks: the title does not answer the search

Propose one to three changes, each with its evidence, and say what you discarded and why. Do not touch a page that already ranks well. If an address changes, the old one redirects permanently.

[OpenSEO](https://github.com/every-app/open-seo) adds volumes, competitors and links from other sites. Offer it only if the decision depends on that: it is a paid service, your searches and domains leave the computer, and its figures are estimates.

If the question is about ChatGPT, look at two names in robots.txt. `OAI-SearchBot` decides whether the site can appear in its search. `GPTBot` only collects text for training, and blocking it does not take the site out of the search.

## 4. Report

Start with the cause, in one sentence. Then three groups: what keeps pages out, what holds them back, and what can wait. Each finding has the address, what it answered, the fix, and the check that will prove it. Close with what you could not test.

Things that go together are fixed together: a page with `noindex` and blocked in robots.txt needs both changes.

After publishing, run the same script against the public address. Then the developer asks for a new visit in the URL inspection of Search Console, and does the same in [Bing Webmaster Tools](https://www.bing.com/webmasters/about). Google takes from days to weeks. Being indexed does not promise a position, so do not promise one.

## Not worth the time

- `llms.txt`, or special markup for AI. Google ignores them.
- FAQ markup, keyword tags, and texts written for a keyword density.
- Invented reviews or ratings. Google can withdraw the rich results of the page, and they mislead whoever reads them.

---
Sources: Google Search on [JavaScript](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics), [robots rules](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag), [canonical addresses](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), [reviews](https://developers.google.com/search/docs/appearance/structured-data/review-snippet), [structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), [languages](https://developers.google.com/search/docs/specialty/international/localized-versions) and [AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Core Web Vitals](https://web.dev/articles/vitals), and OpenAI on [its crawlers](https://developers.openai.com/api/docs/bots). The searches between 5 and 20, the few changes with their evidence and leaving alone what works are adapted from OpenSEO (MIT). Google's [change log](https://developers.google.com/search/updates) says what has changed since. Reviewed on 2026-12-30.
