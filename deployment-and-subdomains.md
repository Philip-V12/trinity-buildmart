# Deployment & Subdomain DNS Setup Guide

## 1. Deploying to Netlify (Recommended)
Deploy `main-site/` as your primary site (`trinitybuildmart.com`), and deploy each folder inside `subdomains/` as its own lightweight site (or connect via Git monorepo with Base Directory set to each folder).

| Folder | Target Domain / Subdomain |
|---|---|
| `main-site/` | `trinitybuildmart.com` & `www.trinitybuildmart.com` |
| `subdomains/vox.trinitybuildmart.com/` | `vox.trinitybuildmart.com` |
| `subdomains/quickstep.trinitybuildmart.com/` | `quickstep.trinitybuildmart.com` |
| `subdomains/decking.trinitybuildmart.com/` | `decking.trinitybuildmart.com` |
| `subdomains/quote.trinitybuildmart.com/` | `quote.trinitybuildmart.com` |

## 2. DNS Records (Namecheap / Cloudflare)
Add the following CNAME records in your DNS dashboard (replace `<site-name>.netlify.app` with each Netlify site's default subdomain):

| Type | Host | Value | TTL |
|---|---|---|---|
| `A` | `@` | `75.2.60.5` | Automatic |
| `CNAME` | `www` | `<main-site>.netlify.app` | Automatic |
| `CNAME` | `vox` | `<vox-site>.netlify.app` | Automatic |
| `CNAME` | `quickstep` | `<quickstep-site>.netlify.app` | Automatic |
| `CNAME` | `decking` | `<decking-site>.netlify.app` | Automatic |
| `CNAME` | `quote` | `<quote-site>.netlify.app` | Automatic |

## 3. Post-Launch SEO Checklist
1. Verify `trinitybuildmart.com` and each subdomain in Google Search Console.
2. Submit each `sitemap.xml` URL.
3. Replace placeholder Unsplash photos with your real showroom & `@trinitybuildmart` project photography in `assets/images/` for even higher local conversion.
