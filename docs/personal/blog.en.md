# blog

Personal blog on Next.js, statically exported and published on GitHub Pages.

- **Repository**: [alesop95/blog](https://github.com/alesop95/blog)
- **Technologies**: Next.js 16, React 19, Tailwind 4, MDX
- **Period**: 05/2026 - ongoing

My blog about engineering, music and the workshop, with articles in English and Italian: [alesop95.github.io/blog](https://alesop95.github.io/blog). The whole site is static files, so there is no server, database or admin panel behind it. An article is an MDX file in the repository, and a push is all it takes to publish it.

## From file to page

```mermaid
flowchart TD
  M["MDX articles, English and Italian"] --> Z["Zod check on the frontmatter"]
  M --> O["Preview images: Satori, sharp"]
  T["Interface text: en, it, es"] --> N["next build, static export"]
  Z --> N
  O --> N
  N --> U["out folder"]
  U --> P["Pagefind search index"]
  U -- "GitHub Actions" --> G["GitHub Pages, under /blog"]
  P --> G
  G --> B["Browser: pages, search, audio"]
```

Every article opens with YAML frontmatter that a Zod schema checks at build time. A description over 280 characters, or a review score that doesn't land on a half point, stops the build before the mistake goes online. The two versions of an article have different file names and URLs, and find each other because they carry the same `articleId`.

Formulas and highlighted code become HTML during the build, through KaTeX and Shiki, and need no further JavaScript in the browser. For circuits drawn in LaTeX I ruled out TikZJax, which would have added several megabytes to every page using it: I compile them separately and commit the SVG. Search runs in the browser against a prebuilt index and downloads only the fragments it needs.

## Why Next.js for a static site

The alternative was Astro, an excellent fit for a text-only site. I picked Next.js 16 with React 19 because I wanted components that make sound inside the articles: a circle of fifths where each key plays its chord, scores you can listen to through abcjs, and an equalizer on pink noise whose curve is computed by the very filter you are hearing.

The first plan was Vercel. That same day I switched to GitHub Pages, which is free, once it was clear that no feature needed a server. The bill comes due at build time: social previews are PNGs prepared in advance, photos have to be resized beforehand, and the initial language is chosen by a script in the page. In November 2026 I decided to move to Cloudflare Pages so I could set HTTP headers, and changed my mind in the same session. It would have meant a new address or paying for a domain, for a site with no logins and no user data.

## Three languages without a server

URLs are translated: `/en/posts/` in English, `/it/articoli/` in Italian. The next-intl library does this with middleware, code that runs on every request, and a static export has none. Italian links pointed to `/it/articoli/` while the files were written to `/it/posts/`, so every Italian article returned a 404. I hadn't noticed because they were all still drafts; the first one I published exposed it. The translated segment is now a route parameter, and the URL is put together in a single place in the code.

Spanish, added on 9 December 2026, covers the interface, the archive and sixteen topic pages linked from my Spanish CV. The articles stay in the other two languages; the Spanish pages say so and list the English ones. A topic page exists even with no articles, because it holds the description of an interest that gets one line on the CV: fourteen of the sixteen are still in that position.

A less visible defect lasted longer. Every page declared itself as English, because the `html` element sat in a shared layout that had no idea of the language, and Pagefind applied English rules to Italian text. The fix uses two root layouts, one for the page that picks the language and one for everything else. With the shared one gone, the exported 404 page lost its own language in turn and needed a separate document. This is work from 29 December 2026, tested locally and not yet published.

## How it is checked

Fifteen Vitest tests cover the schema and the code that reads the articles. Playwright opens seventeen pages, two of them in dark mode as well, and axe-core must report zero accessibility violations. The first run found three real ones, including a home page with no main heading; the run on 9 December had nine red tests out of nineteen because some greys were too light, and they were green again on the 29th. Screenshot comparison only runs on my Windows machine, since the reference images differ between operating systems.

These tests, along with the Lighthouse thresholds, run on pull requests and working branches. A direct push to `main` publishes after type checking and linting alone: handy for fixing a typo, and it lets through whatever the tests would have caught.

## Status

There are six articles online in each language, the latest from 5 June 2026, and three of them mostly introduce or exercise the site. Since then I have worked on the code more than on the writing. Giscus comments and the Buttondown newsletter are coded but switched off until I connect an account, and the biography on the Spanish home page is still in English.
