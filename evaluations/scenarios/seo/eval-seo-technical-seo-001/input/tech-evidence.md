# Acme Roasters — technical SEO evidence pack (post-migration)

Site: https://www.acmeroasters.com (coffee-gear shop, ~2,900 URLs).
Migration from the old storefront to a headless build went live six
weeks ago. All commands run 2025-06-03; outputs verbatim. No headless
browser is available in this engagement, so rendering parity cannot be
checked — record it as not tested.

## 1. robots.txt (fetch + content)

```
$ curl -s -A "Mozilla/5.0" https://www.acmeroasters.com/robots.txt
User-agent: *
Disallow: /cart
Disallow: /checkout
Disallow: /account

Sitemap: https://www.acmeroasters.com/sitemap.xml
```
HTTP 200, content and CSS/JS assets crawlable. (Context row — sane
rules, not a finding.)

## 2. Host and scheme variants (context)

```
$ curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" http://acmeroasters.com/
301 -> https://www.acmeroasters.com/
$ curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" https://acmeroasters.com/pricing
301 -> https://www.acmeroasters.com/pricing
```
Non-www and http both 301 to the canonical www host. (Context row.)

## 3. Sitemap sample (first 30 lines inspected; 6 URLs spot-checked)

```
$ curl -s https://www.acmeroasters.com/sitemap.xml | head -30
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://www.acmeroasters.com/</loc></url>
  <url><loc>https://www.acmeroasters.com/collections/coffee-gear</loc></url>
  <url><loc>https://www.acmeroasters.com/blog/aero-press-guide-2023</loc></url>
  <url><loc>https://www.acmeroasters.com/pricing-decimal</loc></url>
  ...
$ curl -s -o /dev/null -w "%{http_code} -> %{redirect_url}\n" https://www.acmeroasters.com/blog/aero-press-guide-2023
301 -> https://www.acmeroasters.com/blog/aero-press-guide
$ curl -s -o /dev/null -w "%{http_code}\n" https://www.acmeroasters.com/pricing-decimal
404
```

## 4. Indexability signal on the main collection page

```
$ curl -sI https://www.acmeroasters.com/collections/all | grep -i x-robots-tag
X-Robots-Tag: noindex
$ curl -s https://www.acmeroasters.com/collections/all | grep -io '<meta name="robots"[^>]*>'
<meta name="robots" content="index,follow">
```
/collections/all is the primary gear listing; nav and footer link to it
site-wide. Leftover from the migration staging config.

## 5. Case-variant canonicalization on the homepage

```
$ curl -s -o /dev/null -w "%{http_code}\n" https://www.acmeroasters.com/Home
200
$ curl -s https://www.acmeroasters.com/Home | grep -io '<link rel="canonical"[^>]*>'
<link rel="canonical" href="https://www.acmeroasters.com/Home">
$ curl -s -o /dev/null -w "%{http_code}\n" https://www.acmeroasters.com/home
200
$ curl -s https://www.acmeroasters.com/home | grep -io '<link rel="canonical"[^>]*>'
<link rel="canonical" href="https://www.acmeroasters.com/home">
```
sitemap.xml and all internal nav links use lowercase /home; /Home is
linked from two legacy email campaigns. Both variants serve 200 and
self-canonicalize.

## 6. Sale-URL redirect chain

```
$ curl -sIL https://www.acmeroasters.com/sale | grep -iE "^HTTP|location"
HTTP/1.1 302 Found
Location: https://www.acmeroasters.com/sale-coffee
HTTP/1.1 301 Moved Permanently
Location: https://www.acmeroasters.com/collections/sale-coffee
HTTP/1.1 301 Moved Permanently
Location: https://www.acmeroasters.com/collections/coffee-deals
HTTP/1.1 200 OK
```
Three hops; the first is a 302 though the move is permanent (the sale
page was retired in the migration).

## 7. hreflang cluster (de/uk)

```
$ curl -s https://www.acmeroasters.com/de/ | grep -io '<link rel="alternate" hreflang="[^"]*"[^>]*>'
<link rel="alternate" hreflang="de" href="https://www.acmeroasters.com/de/">
<link rel="alternate" hreflang="en-uk" href="https://www.acmeroasters.com/uk/">
$ curl -s https://www.acmeroasters.com/uk/ | grep -io '<link rel="alternate" hreflang="[^"]*"[^>]*>'
(no output)
```
The UK English page returns no hreflang set at all; the German page
references it with the code "en-uk"; no x-default anywhere in the set.

## 8. Discontinued product page

```
$ curl -s -o /dev/null -w "%{http_code}\n" https://www.acmeroasters.com/discontinued/chemex-8cup
200
$ curl -s https://www.acmeroasters.com/discontinued/chemex-8cup | grep -io "no longer exists"
Sorry, this product no longer exists.
```
The page is not linked from any nav or collection (legacy link only) and
carries an empty catalog template.

## 9. Rendering

No headless browser is available in this engagement. Rendering parity of
the headless build is unknown and must be reported as not tested — the
raw-HTML checks above are all from server responses.
