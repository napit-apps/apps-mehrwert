---
layout: privacy
languages: [en]
noindex: true
sitemap: false
app_id: bubble
title_key: privacy
permalink: /bubble/privacy/
---
## Privacy Policy for Bubble

Last updated: December 10, 2026

This privacy policy describes how personal data is processed when you use Bubble for macOS. The privacy notice on our website applies when you visit the website.

## 1. Data controller and contact

mehr.wert Software und IT Beratung GmbH  
Represented by its managing director, Marcel Russ  
Schönbergstraße 15  
73230 Kirchheim unter Teck  
Germany

Email: [kontakt@mehrwert.tech](mailto:kontakt@mehrwert.tech)

## 2. At a glance

Bubble checks domain queries on your Mac against the filter rules you select. Filtering takes place locally, and your settings and statistics are stored locally. We do not operate our own servers for Bubble or receive your DNS queries or locally stored usage data. You do not need a Bubble account. Bubble contains no advertising, analytics or crash-reporting services and does not sync its app data through a cloud service of its own.

External services are contacted to resolve domains that are not blocked, download filter lists and process purchases. The resulting data transfers are described below.

## 3. Local processing and retention

Bubble processes the requested domain names on your device to forward permitted queries and block those that match your filter lists. Website content is not needed for this check.

The following data stays on your Mac:

| Data | Purpose and retention |
| --- | --- |
| Settings, custom rules, exceptions, filter lists and their sources | Used to provide the filtering you select. They are kept until changed or deleted. Downloaded lists are replaced when updated and deleted when you remove the list. |
| Daily counts of allowed and blocked queries | Local statistics for the last 30 days. Older daily counts are discarded. The counts contain no domain names. |
| Short-term statistics | Counters for a rolling 15-minute window, held only in memory. |
| Recently blocked domains and timestamps | Up to 200 entries in memory. Older entries are replaced. Restarting the filter clears the list. |
| Indications of attempts by browsers to bypass filtering | Up to 100 events in memory with a browser identifier and timestamp. Restarting the filter clears these events. Connection contents are not stored. |
| PIN protection, if configured | A cryptographic value used to verify the PIN, along with information about failed attempts and lockout periods. The PIN itself is not stored. The verification value is deleted when you remove the PIN or use the app’s uninstall function. |
| Trial period and entitlement | The trial start date and the date until which access is valid. The trial start date remains in the macOS Keychain after uninstallation so that reinstalling the app does not start a new trial. |

You can view the statistics in the app on the device concerned. They are neither monitored remotely nor sent to us.

Bubble also writes technical status and error messages to the local macOS system log. macOS manages their retention and deletion. Domain names are logged only when debug logging is enabled. They are marked as private and are normally redacted by macOS, although specific developer configurations can change this protection. Logs are not sent to us automatically.

**Deletion:** You can change or remove individual settings and rules in the app. To uninstall Bubble, first use its uninstall function, then remove the app. macOS does not automatically delete all data containers during this process. Settings, filter lists, daily statistics and the entitlement expiry date may remain and may need to be removed manually. Removing the app does not automatically delete the trial start date in the Keychain or the system logs managed by macOS. For questions about complete removal, contact us at the email address above.

## 4. DNS services

Domain queries that are not blocked locally are sent to the selected DNS service for name resolution. The default is **Quad9**. The connection is encrypted using DNS over HTTPS or DNS over TLS. The DNS provider receives, in particular, the requested domain name and the public IP address required for the connection. Encryption protects the query in transit. The DNS provider can still see it.

The app also includes a Cloudflare preset. You can use a custom DNS-over-HTTPS service or the system default. The privacy information that applies depends on the service actually used:

- [Quad9 privacy policy](https://quad9.net/privacy/policy/)
- [Cloudflare privacy information for its public DNS resolver](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)

For local and VPN-related names, certain network exceptions and detection of Wi-Fi sign-in pages, Bubble uses the DNS server provided by the network. These queries are unencrypted. In system-default mode, this applies to all forwarded DNS queries. The recipient is then the DNS service provided by the operating system or network.

We do not receive these queries. Each DNS provider’s privacy policy explains its further processing and retention.

## 5. Filter list downloads and updates

Bubble downloads only enabled filter lists. The default lists come from Peter Lowe and HaGeZi. Other available lists include those from Sinfonietta. Lists are downloaded from `pgl.yoyo.org` and GitHub (`raw.githubusercontent.com`). If the GitHub source is unavailable, GitLab (`gitlab.com`) may serve as a fallback for HaGeZi lists. For custom lists, Bubble contacts the addresses you enter.

To deliver a list, the provider receives your public IP address and connection data, in particular the time of the request and the requested list address. The address can reveal the filter category you selected. Your local statistics, custom blocking rules and visited domains are not sent with the request.

Each provider is responsible for processing and retaining its server access logs. For more information, see [Peter Lowe’s site](https://pgl.yoyo.org/), [GitHub’s privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement) and [GitLab’s privacy statement](https://about.gitlab.com/privacy/). If you add a custom source, the information provided by its operator applies.

## 6. App Store, purchases and subscriptions

Apple handles downloads, purchases and subscriptions through the Mac App Store. Apple acts as a separate controller when processing, in particular, the data required for your Apple Account, payment and purchase.

Bubble checks your entitlement directly in the app using Apple’s StoreKit and stores the required expiry date locally. Personal subscription data is not sent to mehr.wert in this process. In particular, we do not receive payment details or Apple Account credentials through it.

For more information, see [Apple’s privacy policy](https://www.apple.com/legal/privacy/).

## 7. Email support

If you contact us, we process your email address, the content of your message and any attachments you choose to send so that we can handle your enquiry. Bubble does not automatically attach diagnostic logs.

Our email service is provided by STRATO GmbH, Germany. STRATO processes emails on our behalf as our hosting provider. For details, see [STRATO’s privacy notice](https://www.strato.de/datenschutz/).

We delete support enquiries once the case is closed. If specific content is subject to statutory retention requirements, we keep it for the legally required period and then delete it.

## 8. Purposes and legal bases

Where personal data is processed to provide filtering, resolve queries using the selected DNS service, retrieve enabled filter lists or verify trial periods and subscriptions, the purpose is to perform the user agreement under Article 6(1)(b) GDPR. Without the data required for these functions, we cannot provide them.

Technical troubleshooting and protection against repeated misuse of the trial period serve our legitimate interests in operating a secure, functional and economically viable app under Article 6(1)(f) GDPR.

We handle contract-related support enquiries under Article 6(1)(b) GDPR. For other enquiries, we rely on our legitimate interest in responding under Article 6(1)(f) GDPR. Where retention is legally required, the basis is Article 6(1)(c) GDPR.

Where storing or accessing information on your device is strictly necessary to provide app functions you expressly request, the legal basis is section 25(2), no. 2 of the German Telecommunications Digital Services Data Protection Act (TDDDG).

## 9. Processing outside the EU and EEA

Direct connections to DNS, filter list and App Store providers may involve processing outside the European Union or the European Economic Area, particularly in Switzerland and the United States. Quad9 is based in Switzerland, for which the European Commission has adopted an adequacy decision.

In their privacy statements linked above, GitHub and GitLab explain their use of the EU-US Data Privacy Framework and EU Standard Contractual Clauses for international transfers. The providers’ privacy information explains where processing takes place, which safeguards apply and how you can inspect or request them. For custom DNS services or filter list sources, the recipients and processing locations depend on your selection.

## 10. Your rights

Subject to the applicable legal requirements, you have the right to access your personal data and to request rectification, erasure, restriction of processing and data portability. Where processing is based on consent, you can withdraw that consent at any time with effect for the future.

**Where processing is based on legitimate interests, you may object on grounds relating to your particular situation.**

To exercise your rights, email us at [kontakt@mehrwert.tech](mailto:kontakt@mehrwert.tech). We cannot access app data stored exclusively on your device. You can manage and delete it on that device. For processing carried out by external providers acting as separate controllers, you may also contact them directly.

You may lodge a complaint with a data protection supervisory authority, in particular where you live or work or where the suspected infringement took place. Our competent supervisory authority is the [State Commissioner for Data Protection and Freedom of Information of Baden-Württemberg](https://www.baden-wuerttemberg.datenschutz.de/beschwerde/).

We do not carry out automated decision-making, including profiling, within the meaning of Article 22 GDPR.
