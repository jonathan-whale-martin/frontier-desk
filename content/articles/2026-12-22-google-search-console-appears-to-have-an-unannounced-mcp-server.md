---
title: Google Search Console appears to have an unannounced MCP server
slug: 2026-12-22-google-search-console-appears-to-have-an-unannounced-mcp-server
date: '2026-12-22T23:12:53Z'
summary: SEOs have spotted what appears to be a Google Search Console MCP server,
  which Google has not announced. Users report it provides clicks, impressions, CTR
  and position data.
tags:
- Google
- AI search
why_it_matters: Businesses that use Search Console data with AI tools may find an
  official connection route, but it is unannounced and its coverage is currently limited
  according to the sources.
sources:
- name: Search Engine Roundtable
  url: https://www.seroundtable.com/google-search-console-mcp-42834.html
  title: Google Search Console MCP Leaked
ai_drafted: true
---

Several SEO professionals have spotted what appears to be a Google Search Console MCP (Model Context Protocol) server at searchconsole.googleapis.com/mcp, according to Search Engine Roundtable. Google has not announced MCP support for Search Console, the site reports.

MCP is an open standard that lets AI models and agents connect to external tools, apps and data sources through a single interface. Search Engine Roundtable describes it as complementary to the Google Search Console API, which Google recently extended with AI click data.

Christian Amling wrote on LinkedIn that he tested the server and that it returns clicks, impressions, CTR and position directly from Google. He said the figures for AI Overviews and AI Mode come from a GENERATIVE_AI scope parameter. He noted that URL checking and sitemaps are missing, that AI data is available by day and by page but not by search query, and that the server returned an error in his test.

Birkhoff posted on X a couple of weeks earlier describing the server as undocumented and free, with setup steps involving a Google Cloud OAuth client. Search Engine Roundtable reports that the technical result is much the same as the existing API.

Search Engine Roundtable notes that Google Analytics has documented its own MCP server.

The information comes from third-party posts and the site's own testing references. Google has not confirmed the server or its features in the source.
