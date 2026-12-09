# News and global market adapters: planned, not connected

A production version needs licensed, timestamped sources:
- Indian exchange notices and corporate announcements.
- RBI, SEBI, Ministry of Finance, government releases and macroeconomic calendars.
- Company filings and earnings releases.
- Licensed global market data for each exchange.
- Licensed news search/streaming provider.

Every item should store source, publication time, retrieval time, affected tickers/sectors, event category,
confidence, and whether the feed is stale. Political sentiment must not be treated as fact or as a
standalone trading trigger. Do not scrape Google Search every second or assume search snippets are a
licensed low-latency market feed.
