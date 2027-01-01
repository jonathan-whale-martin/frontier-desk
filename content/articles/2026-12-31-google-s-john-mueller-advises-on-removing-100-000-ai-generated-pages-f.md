---
title: Google's John Mueller advises on removing 100,000 AI-generated pages from search
slug: 2026-12-31-google-s-john-mueller-advises-on-removing-100-000-ai-generated-pages-f
date: '2026-12-31T19:55:08Z'
summary: Google's John Mueller said noindex and 404 responses both remove pages from
  Google's index, and that blocking Googlebot via robots.txt is fine once most pages
  have dropped out.
tags:
- AI search
- Google
why_it_matters: For sites that have published large volumes of AI-generated pages,
  removing them from Google's index is a gradual process, and the remaining content
  still needs to be genuinely useful.
sources:
- name: Search Engine Roundtable
  url: https://www.seroundtable.com/google-ai-content-removal-42875.html
  title: Google's John Mueller On Removing AI Content From Your Web Site
ai_drafted: true
---

Google's John Mueller has advised a webmaster on how to remove AI-generated content from a website, according to Search Engine Roundtable.

The site had published over 100,000 template pages with much the same AI-written text. The webmaster said they later applied noindex to almost all of them, and then blocked Googlebot through robots.txt, which meant Google could not see the noindex tags. The webmaster said they had since lifted that block. Search Console still listed about 18,000 of the pages as crawled but not indexed.

Mueller said that returning noindex or a 404 status would both remove the pages from Google's index, though this can take time because some pages go months between recrawls. He said blocking with robots.txt was also fine, particularly once most pages had already dropped out.

He also corrected a suggestion that noindex does not remove pages from Google's search index, saying it does. He added that Google's URL removal tools only hide results temporarily and do not remove pages from the index, so noindex is still needed.

Mueller said that the Search Console figure does not mean the pages continue to count against the site, though reporting can be slow to update. He recommended significant improvements to the remaining content, not the minimum amount of work, and said simply removing low-quality pages does not automatically make the rest of a site high quality.
