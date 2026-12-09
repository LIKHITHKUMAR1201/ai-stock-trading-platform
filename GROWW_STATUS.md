# Groww connector status: NOT CONNECTED

The current application intentionally contains no live order call.

Before implementing a broker adapter:
- Confirm Groww account/API eligibility and current subscription.
- Review the current official SDK docs and terms.
- Confirm applicable SEBI/exchange retail-algo framework requirements with Groww.
- Securely store credentials in server-side environment secrets; never in the app UI or source code.
- Add per-order confirmation, unique client order IDs, duplicate prevention, order-status reconciliation,
  rate limiting, static-IP/network requirements where applicable, audit logging and kill switch.
- Test in a broker-approved sandbox/paper environment before any live use.

Official documentation: https://groww.in/trade-api/docs/python-sdk
Live data: https://groww.in/trade-api/docs/python-sdk/live-data
Orders: https://groww.in/trade-api/docs/python-sdk/orders
Feed: https://groww.in/trade-api/docs/python-sdk/feed
