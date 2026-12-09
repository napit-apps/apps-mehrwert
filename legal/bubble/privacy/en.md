---
layout: privacy
languages: [en]
noindex: true
sitemap: false
app_id: bubble
title_key: privacy
permalink: /bubble/privacy/
draft_title: "Draft – not approved for publication"
draft_notice: "This working version is not a final privacy policy. It contains expressly unresolved review points and unverified legacy statements. Do not use it as an approved legal document or for App Store listings."
---
## Controller and review status

The controller for Bubble is **mehr.wert Software und IT Beratung GmbH**, contact **kontakt@mehrwert.tech**. **To complete before approval:** the full current postal address and, where applicable, data protection officer contact details. The personal address in the myWork source is not reused.

This draft follows the structure of the myWork notice. Technical observations are based on the local SafeHaven source code inspected on 8 December 2026; the owner confirmed that this is Bubble's code. Its correspondence to the eventual shipped version and actual runtime behaviour still require verification.

## Summary of key points

Bubble is a macOS system extension for DNS filtering. It checks requested domains against selected filter lists and personal blocklists and allowlists. Optional categories include social media and adult content.

The inspected code contains local rule processing and storage, but also external DNS requests and filter-list downloads. **Bubble is therefore not described as entirely local, anonymous or free of logging.**

## 1. What information is processed?

DNS processing involves requested domain names and DNS messages. Configuration includes selected filter lists, custom list URLs, personal blocking rules, allowed domains, exceptions and DNS settings. Depending on the feature, timestamps, blocking reasons, counters and browser identifiers may also be processed.

Domains and personal lists may reveal interests or activities. The myWork source's blanket exclusion of sensitive information is therefore not adopted.

### Technically required permissions

The inspected macOS configuration provides for system extension installation, DNS proxy/network filtering, outgoing network access and a shared container for the app and extension. Required approvals and their consequences must be documented for the actual distribution method. Operating system permissions do not automatically constitute consent under data protection law.

## 2. Why is information processed?

Processing supports selected domain rules, DNS resolution, downloading and updating filter lists, and displaying filtering results and operational status. The code also includes diagnostics and an optional lock against changes to settings.

When you send a support email, you provide contact details and message contents for handling that request. **Open:** the complete purpose mapping, support service providers, access permissions and any additional processing in the shipped version.

## 3. What legal grounds apply?

**To establish before approval:** legal grounds and responsibilities for app operation, DNS forwarding, list downloads, diagnostics, possible purchase/subscription processing and support. Contractual purposes, any legitimate interests and balancing assessments, and any required consent must be considered separately. This draft does not claim blanket consent through installation or use.

## 4. When and with whom is information shared?

### DNS services

The inspected code forwards unblocked or exempt DNS requests to a resolver. It supports DNS-over-HTTPS, DNS-over-TLS and system resolvers. The provider catalogue includes Quad9, Cloudflare and Mullvad, plus custom endpoints; the initial configuration uses DNS-over-HTTPS with Quad9.

The code includes fallback between encrypted DNS and the system resolver. System resolver requests use DNS on port 53 and are not protected by DNS-over-HTTPS or DNS-over-TLS. Settings and failure conditions therefore affect recipients and transmission routes. Resolvers can process received DNS requests and connection data. Encrypted transmission does not provide anonymity from the receiving service.

### Filter lists

Enabled lists are downloaded over HTTPS. Inspected sources include pgl.yoyo.org, raw.githubusercontent.com and, for some lists, a mirror on gitlab.com. Custom list URLs determine additional recipients. List providers and hosting services receive connection data required for downloads; their specific logging and retention practices have not been verified.

### Other services

The source includes StoreKit components for checking purchase/subscription entitlements. Their use in the final distribution model is not confirmed. Email providers and possible diagnostic transfers must also be assessed.

**To complete before approval:** the legal identity and role of actual recipients, privacy information, recipient countries, processing agreements and any international transfers and safeguards. Source code does not establish how third parties handle data.

## 5. How long is information stored or logged?

The inspected code stores configuration and compiled filter lists in a shared container on the Mac. The blocked-domain display uses an in-memory buffer of up to 200 events, including timestamp, domain and blocking source. Statistical counters cover a rolling 15-minute window. These particular buffers are volatile in the inspected code; not all application data is.

Operating system logs also exist. When debug logging is enabled, decisions involving domains can be logged; domain values are marked private in the code. That designation does not guarantee anonymous diagnostics or recordings under every system configuration. Exact retention, access and possible sharing of system logs remain to be verified.

**Open:** deletion of configuration, lists, purchase status, optional settings-lock state, exports or support data; behaviour on uninstall; and device-backup effects. Buffer limits do not replace a complete retention and deletion policy.

## 6. How is information protected?

The code provides for HTTPS list downloads, encrypted DNS options, app sandbox entitlements and local access restrictions. These do not amount to a complete security guarantee. In particular, system-resolver fallback, diagnostic records, actual signed entitlements and access controls must be checked in the shipped app.

No promise is made of exclusively local processing, complete anonymity, encryption of every operation or protection against every threat.

## 7. What privacy rights apply?

Where the GDPR applies, rights may include access, rectification, erasure, restriction, portability and objection, subject to the relevant legal conditions. Consent may be withdrawn for the future without affecting earlier lawful processing. You also have a right to complain to a supervisory authority.

Send requests to **kontakt@mehrwert.tech**. **Open:** the competent authority and procedures for data held solely on the device or by DNS/list providers acting as independent controllers.

## 8. Tracking and Do Not Track

Filtering known tracking domains is distinct from any collection by the application itself. Inspection of selected source areas does not establish the absence of telemetry, analytics SDKs, crash reports or other transfers. The full release, dependencies and diagnostic options require review. No general support for DNT signals is asserted.

## 9. Other regional privacy rights

Before publication, determine the territorial scope and additional duties outside the EU based on actual distribution regions. International boilerplate from the myWork source is not automatically adopted.

## 10. Updates to this notice

This is an unapproved draft dated 8 December 2026. Before publication, reconcile the app version, data flows and legal review. Only a separately approved version may be used as the final notice.

## 11. Contact

**mehr.wert Software und IT Beratung GmbH**  
Email: **kontakt@mehrwert.tech**  
The full current postal address must be added before approval.

## 12. Reviewing, changing or deleting data

Personal blocklists, allowed domains and list selection form part of the app configuration. Exact steps to change, reset and delete stored data must be documented against the release version. Use the contact address above for other requests. Uninstalling the app is not claimed to delete data held by DNS, list or email providers.
