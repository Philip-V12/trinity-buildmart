# Deployment & Subdomain DNS Setup Guide

| Folder | Target Domain / Subdomain |
|---|---|
| `main-site/` | `trinitybuildmart.com` & `www.trinitybuildmart.com` |
| `subdomains/vox.trinitybuildmart.com/` | `vox.trinitybuildmart.com` |
| `subdomains/quickstep.trinitybuildmart.com/` | `quickstep.trinitybuildmart.com` |
| `subdomains/decking.trinitybuildmart.com/` | `decking.trinitybuildmart.com` |
| `subdomains/quote.trinitybuildmart.com/` | `quote.trinitybuildmart.com` |

## DNS Records (Netlify / Cloudflare)
- `A` record `@` -> `75.2.60.5`
- `CNAME` `www` -> `<main-site>.netlify.app`
- `CNAME` `vox` -> `<vox-site>.netlify.app`
- `CNAME` `quickstep` -> `<quickstep-site>.netlify.app`
- `CNAME` `decking` -> `<decking-site>.netlify.app`
- `CNAME` `quote` -> `<quote-site>.netlify.app`
