---
layout: default
title: Privacy
permalink: /privacy/
---

## Privacy

This site uses GoatCounter to count pageviews. It does not set analytics cookies. You can use **exclude this device** in the footer to stop counting from this browser.

{% if site.visitor_monitor_enabled %}
The private visitor monitor also records pageviews from browsers that run this site's JavaScript. For each visit, it stores the IP address supplied by Cloudflare, time, page path, referring site and path, browser user agent, browser language, time zone, viewport size, and available approximate Cloudflare location and network details (country, region, city, ASN, network organization, data center, HTTP/TLS protocol, and any available bot signal). URL query strings are removed before storage. It does not set a tracking cookie or assign a persistent visitor ID. Records are available only in a login protected admin area, are used to understand traffic and troubleshoot abuse, and are deleted after 30 days. IP addresses and locations may identify a shared network or proxy rather than a person.

The footer's **exclude this device** control also stops this monitor from sending pageviews from this browser. Browser privacy settings or script blockers may prevent collection.
{% else %}
The private visitor monitor is not enabled.
{% endif %}

Questions or removal requests: [iceberg@iceberg-deep.io](mailto:iceberg@iceberg-deep.io).
