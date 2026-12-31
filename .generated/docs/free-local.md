# Free & Local Integrations

Integrations that are either free to use or run locally without external dependencies.

## Summary

- **Total Analyzers:** 89 (14 local, 75 free)
- **Total Responders:** 14 (2 local, 12 free)
- **Total Integrations:** 103

## Local Analyzers

Run locally, without depending on an external service.

### [CAPA](vendors/Capa/overview.md)

- **Capa** `v1.0` - Analyze files with Capa
    - **Data types:** `file`

### [ClamAV](vendors/ClamAV/overview.md)

- **ClamAV FileInfo** `v1.1` - Use Clamscan with custom rules
    - **Data types:** `file`

### [Domain Mail SPF DMARC](vendors/DomainMailSPFDMARC/overview.md)

- **DomainMailSPFDMARC** `v1.2` - Check SPF and DMARC records for a domain, FQDN, or sender domain in .eml file. Supports reported/forwarded emails by extracting the sender from the inner nested message.
    - **Data types:** `domain`, `fqdn`, `file`

### [EmlParser](vendors/EmlParser/overview.md)

- **EmlParser** `v2.1` - Parse and visualise EML email message. Submit a .eml formatted file and extract some useful information.
    - **Data types:** `file`

### [FileInfo](vendors/FileInfo/overview.md)

- **FileInfo** `v8.0` - Parse files in several formats such as OLE and OpenXML to detect VBA macros, extract their source code, generate useful information on PE, PDF files...
    - **Data types:** `file`

### [MsgParser](vendors/MsgParser/overview.md)

- **Msg Parser** `v4.0` - Parse Outlook MSG files: sender, authentication results, body, links and attachments. Optionally shows a picture of the message as the reader sees it and offers attached files and body pictures as observables.
    - **Data types:** `file`

### [NSRL](vendors/NSRL/overview.md)

- **NSRL** `v1.0` - Query NSRL
    - **Data types:** `hash`, `filename`

### [PDFPreview](vendors/PDFPreview/overview.md)

- **PDFPreview** `v1.0` - Minimal-attack-surface PDF preview: renders pages as images via poppler (and nothing more).
    - **Data types:** `file`

### [QrDecode](vendors/QrDecode/overview.md)

- **QrDecode** `v1.0` - Extracts data from one or more QR codes.
    - **Data types:** `file`

### [Test Analyzer](vendors/TestAnalyzer/overview.md)

- **DevTools Echo Analyzer** `v1.0` - Development utility that simply echoes the (available) input received by the analyzer.
    - **Data types:** `ip`, `domain`, `url`, `fqdn`, `mail`, `file`, `hash`, `filename`, `uri_path`, `user-agent`, `mail-subject`
- **TestAnalyzer** `v1.0` - Just a simple test analyzer! No real-world use-case covered by this one, for testing, reference, dev and any other purpose only!
    - **Data types:** `ip`, `domain`, `url`, `fqdn`, `mail`, `hash`, `filename`, `uri_path`, `user-agent`, `mail-subject`

### [ValidateObservable](vendors/ValidateObservable/overview.md)

- **ValidateObservable** `v1.0` - Use regexes and libraries to indicate if observable is valid
    - **Data types:** `ip`, `domain`, `url`, `fqdn`, `mail`, `hash`, `filename`, `uri_path`, `user-agent`

### [VirusShare](vendors/Virusshare/overview.md)

- **Virusshare** `v2.0` - Search for MD5 hashes in Virusshare.com hash list
    - **Data types:** `hash`, `file`

### [YARA](vendors/Yara/overview.md)

- **Yara** `v3.0` - Check files against YARA rules, either from local filesystem or from one or multiple GitHub repositories. NOTE: Performance & execution time may be much longer according to the number of rules checked.
    - **Data types:** `file`

## Free Subscription Analyzers

Call an external service whose vendor offers a free subscription tier.

### [AbuseIPDB](vendors/AbuseIPDB/overview.md)

- **AbuseIPDB** `v2.0` - Check IP addresses or CIDR blocks against AbuseIPDB. Returns abuse confidence score, report categories, reporter countries, and detailed report history.
    - **Data types:** `ip`

### [AIL Onion-Lookup](vendors/AILOnionLookup/overview.md)

- **AIL OnionLookup** `v1.0` - Checks the existence of Tor hidden services and retrieving their associated metadata. Onion-lookup relies on an AIL instance to obtain the metadata.
    - **Data types:** `domain`, `url`, `fqdn`

### [AlienVault OTX](vendors/OTXQuery/overview.md)

- **OTXQuery** `v2.0` - Query AlienVault OTX for IPs, domains, URLs, or file hashes.
    - **Data types:** `url`, `domain`, `file`, `hash`, `ip`

### [CIRCL Hash Lookup](vendors/CIRCLHashlookup/overview.md)

- **CIRCLHashlookup** `v1.1` - CIRCL hashlookup uses a public API to lookup hash values against databases of known good files
    - **Data types:** `hash`

### [CIRCL Passive DNS](vendors/CIRCLPassiveDNS/overview.md)

- **CIRCLPassiveDNS** `v2.0` - Check CIRCL's Passive DNS for a given domain or URL.
    - **Data types:** `domain`, `url`, `ip`

### [CIRCL Passive SSL](vendors/CIRCLPassiveSSL/overview.md)

- **CIRCLPassiveSSL** `v2.0` - Check CIRCL's Passive SSL for a given IP address or a X509 certificate hash.
    - **Data types:** `ip`, `certificate_hash`, `hash`

### [CIRCL Vulnerability-Lookup](vendors/CIRCLVulnerabilityLookup/overview.md)

- **CIRCLVulnerabilityLookup** `v1.0` - Queries the CIRCL Vulnerability Lookup API to retrieve detailed information on security vulnerabilities, including CVEs, severity (CVSS), exploit prediction (EPSS), affected products, advisories, and recent sightings.
    - **Data types:** `cve`, `cve_id`, `vuln`, `vuln_id`, `vulnerability`, `vulnerability_id`, `cveid`, `other`

### [CrowdSec](vendors/Crowdsec/overview.md)

- **Crowdsec Analyzer** `v1.1` - Query Crowdsec API
    - **Data types:** `ip`

### [CrtName](vendors/CrtName/overview.md)

- **CrtName** `v1.0` - List the subdomains of a domain seen in Certificate Transparency logs, with their first-seen dates, using crt.name.
    - **Data types:** `domain`, `fqdn`, `url`

### [Crtsh](vendors/Crtsh/overview.md)

- **Crt sh Transparency Logs** `v1.0` - Query domains against the certificate transparency lists available at crt.sh.
    - **Data types:** `domain`

### [CyberCrime-Tracker](vendors/CyberCrime-Tracker/overview.md)

- **CyberCrime-Tracker** `v1.0` - Search cybercrime-tracker.net for C2 servers.
    - **Data types:** `domain`, `fqdn`, `ip`, `url`, `other`

### [DShield](vendors/DShield/overview.md)

- **DShield lookup** `v1.0` - Query the SANS ISC DShield API to check for an IP address reputation.
    - **Data types:** `ip`

### [EchoTrail](vendors/EchoTrail/overview.md)

- **EchoTrail** `v1.0` - EchoTrail Insights takes a Windows filename or hash and provides several unique pieces of analytical context including prevalence & rank scores, process ancestry, behavioral analysis, and security analysis.
    - **Data types:** `hash`, `filename`

### [Elasticsearch](vendors/Elasticsearch/overview.md)

- **Elasticsearch Analysis** `v1.0` - Search for IoCs in Elasticsearch
    - **Data types:** `url`, `domain`, `ip`, `hash`, `filename`, `fqdn`, `mail`, `mail-subject`, `user-agent`, `hostname`, `username`

### [EmailRep](vendors/EmailRep/overview.md)

- **EmailRep** `v1.0` - emailrep.io lookup.
    - **Data types:** `mail`

### [FoxIO](vendors/FoxIO/overview.md)

- **JA4 FoxIO** `v1.0` - JA4 Fingerprint analysis with FoxIO Database
    - **Data types:** `user-agent`, `ja4-fingerprint`

### [GreyNoise](vendors/GreyNoise/overview.md)

- **GreyNoise** `v3.2` - Determine whether an IP has known scanning activity using GreyNoise.
    - **Data types:** `ip`

### [Hashdd](vendors/Hashdd/overview.md)

- **Hashdd Detail** `v2.0` - Determine whether a hash is good or bad; if good then list what it is.
    - **Data types:** `hash`
- **Hashdd Status** `v2.0` - Determine whether a hash is good or bad.
    - **Data types:** `hash`

### [HudsonRockCavalier](vendors/HudsonRockCavalier/overview.md)

- **HudsonRockCavalier** `v1.0` - Check whether an email, username, IP address or domain appears in infostealer logs, using Hudson Rock Cavalier.
    - **Data types:** `mail`, `domain`, `fqdn`, `ip`, `other`

### [Hunter.io](vendors/Hunterio/overview.md)

- **Hunterio DomainSearch** `v1.0` - hunter.io is a service to find email addresses from a domain.
    - **Data types:** `domain`, `fqdn`

### [Inoitsu](vendors/Inoitsu/overview.md)

- **Inoitsu** `v1.0` - Query Inoitsu for a compromised email address.
    - **Data types:** `mail`

### [IntezerCommunity](vendors/IntezerCommunity/overview.md)

- **IntezerCommunity** `v1.0` - Analyze a possible malicious file with Intezer Analyzer
    - **Data types:** `file`, `hash`

### [isMalicious](vendors/isMalicious/overview.md)

- **isMalicious GetReport** `v1.0` - Check if an IP address or domain is malicious using isMalicious.com threat intelligence. Returns risk score, threat categories, reputation data, and detection sources.
    - **Data types:** `ip`, `domain`, `fqdn`

### [Jupyter](vendors/Jupyter/overview.md)

- **Jupyter Run Notebook Analyzer** `v1.0` - Execute a parameterized notebook in Jupyter
    - **Data types:** `domain`, `hostname`, `ip`, `url`, `fqdn`, `uri_path`, `user-agent`, `hash`, `mail`, `mail_subject`, `registry`, `regexp`, `other`, `filename`, `mail-subject`

### [Lookyloo](vendors/Lookyloo/overview.md)

- **Lookyloo Screenshot** `v1.0` - Take a screenshot of an url, domain, FQDN or IP and report all HTTP redirections
    - **Data types:** `url`, `domain`, `fqdn`, `ip`

### [Macadress](vendors/Macadress/overview.md)

- **Macadress** `v1.0` - Identify the vendor, inferred device category, virtualization, special-use role and MAC-randomization confidence of a MAC address using macadress.com.
    - **Data types:** `mac`, `other`

### [MalwareBazaar](vendors/MalwareBazaar/overview.md)

- **MalwareBazaar** `v1.0` - Search hashes on MalwareBazaar.
    - **Data types:** `hash`

### [Malwares](vendors/Malwares/overview.md)

- **Malwares GetReport** `v1.0` - Get the latest Malwares report for a file, hash, domain or an IP address.
    - **Data types:** `file`, `hash`, `domain`, `ip`
- **Malwares Scan** `v1.0` - Use Malwares' API to scan a file or URL.
    - **Data types:** `file`

### [Microsoft Defender for Office 365](vendors/MSDefenderOffice365/overview.md)

- **MSDefenderOffice365 SafeLinksDecoder** `v1.0` - Decodes Office 365 ATP Safe Links to extract original URLs. Supports url observables containing safelinks.protection.outlook.com domains.
    - **Data types:** `url`

### [MISP](vendors/MISP/overview.md)

- **MISP** `v2.1` - Query multiple MISP instances for events containing an observable.
    - **Data types:** `domain`, `ip`, `url`, `fqdn`, `uri_path`, `user-agent`, `hash`, `mail`, `mail_subject`, `registry`, `regexp`, `other`, `filename`, `mail-subject`

### [NERD](vendors/NERD/overview.md)

- **NERD** `v1.1` - Get Reputation score and other basic information from Network Entity Reputation Database (NERD)
    - **Data types:** `ip`

### [ONYPHE](vendors/Onyphe/overview.md)

- **ONYPHE ASM** `v1.1` - Manage an attack surface from The Hive using ONYPHE riskscan category
    - **Data types:** `ip`, `domain`, `fqdn`, `hash`
- **ONYPHE Ctiscan** `v1.0` - Query ONYPHE Ctiscan threat hunting data for open services (takes ip, domain, fqdn, autonomous-system or hash.)
    - **Data types:** `ip`, `domain`, `fqdn`, `hash`, `autonomous-system`, `other`
- **ONYPHE Search** `v1.1` - Retrieve results from ONYPHE Search API for a given ip, domain, fqdn or hash (sha256 TLS fingerprint) from specified category
    - **Data types:** `ip`, `domain`, `fqdn`, `hash`
- **ONYPHE Summary API** `v1.2` - Retrieve summary information Onyphe has for given ip, domain, or fqdn.
    - **Data types:** `ip`, `domain`, `fqdn`
- **ONYPHE Vulnscan** `v1.1` - Retrieve vulnerability data from ONYPHE vulnscan category for a given ip, domain, fqdn or hash (sha256 TLS fingerprint)
    - **Data types:** `ip`, `domain`, `fqdn`, `hash`

### [OpenCVE](vendors/OpenCVE/overview.md)

- **OpenCVE** `v1.0` - Enrich a CVE with OpenCVE data: CVSS metrics, CISA KEV status, EPSS score, CWE weaknesses and affected vendors/products.
    - **Data types:** `cve`

### [PhishingInitiative](vendors/PhishingInitiative/overview.md)

- **PhishingInitiative Lookup** `v2.0` - Use Phishing Initiative to check if a URL is a verified phishing site.
    - **Data types:** `url`
- **PhishingInitiative Scan** `v1.0` - Use Phishing Initiative to scan a URL.
    - **Data types:** `url`

### [PhishTank](vendors/PhishTank/overview.md)

- **PhishTank CheckURL** `v2.1` - Use PhishTank to check if a URL is a verified phishing site.
    - **Data types:** `url`

### [RDAP](vendors/RDAP/overview.md)

- **RDAP** `v1.0` - Look up domain and IP registration data over RDAP, the IETF successor to WHOIS. No API key required.
    - **Data types:** `domain`, `ip`

### [ScanMalware](vendors/ScanMalware/overview.md)

- **ScanMalware** `v1.0` - Look up a domain, URL or IP in the ScanMalware archive of sandboxed URL scans: scan statistics, the scans in which it was observed, and the scanner's risk verdict. No API key required.
    - **Data types:** `domain`, `fqdn`, `url`, `ip`

### [Shodan](vendors/Shodan/overview.md)

- **Shodan DNSResolve** `v1.0` - Retrieve domain resolutions on Shodan.
    - **Data types:** `domain`, `fqdn`
- **Shodan Host** `v1.0` - Retrieve key Shodan information on an IP address.
    - **Data types:** `ip`
- **Shodan Host History** `v1.0` - Retrieve Shodan history scan results for an IP address.
    - **Data types:** `ip`
- **Shodan InfoDomain** `v1.0` - Retrieve key Shodan information on a domain.
    - **Data types:** `domain`, `fqdn`
- **Shodan ReverseDNS** `v1.0` - Retrieve ip reverse DNS resolutions on Shodan.
    - **Data types:** `ip`
- **Shodan Search** `v2.0` - Search query on Shodan
    - **Data types:** `other`

### [Splunk](vendors/Splunk/overview.md)

- **Splunk Search Domain FQDN** `v3.0` - Execute a savedsearch on a Splunk instance with a domain or a FQDN as argument
    - **Data types:** `domain`, `fqdn`
- **Splunk Search File Filename** `v3.0` - Execute a savedsearch on a Splunk instance with a file/filename as argument
    - **Data types:** `file`, `filename`
- **Splunk Search Hash** `v3.0` - Execute a savedsearch on a Splunk instance with a hash as argument
    - **Data types:** `hash`
- **Splunk Search IP** `v3.0` - Execute a savedsearch on a Splunk instance with an IP as argument
    - **Data types:** `ip`
- **Splunk Search Mail Email** `v3.0` - Execute a savedsearch on a Splunk instance with a mail/email as argument
    - **Data types:** `mail`, `email`
- **Splunk Search Mail Subject** `v3.0` - Execute a savedsearch on a Splunk instance with a mail subject as argument
    - **Data types:** `mail_subject`, `mail-subject`
- **Splunk Search Other** `v3.0` - Execute a savedsearch on a Splunk instance with an unidentified data as argument
    - **Data types:** `other`
- **Splunk Search Registry** `v3.0` - Execute a savedsearch on a Splunk instance with a registry data as argument
    - **Data types:** `registry`
- **Splunk Search URL URI Path** `v3.0` - Execute a savedsearch on a Splunk instance with an URL or a URI path as argument
    - **Data types:** `url`, `uri_path`
- **Splunk Search User** `v3.0` - Execute a savedsearch on a Splunk instance with a user ID as argument
    - **Data types:** `other`
- **Splunk Search User Agent** `v3.0` - Execute a savedsearch on a Splunk instance with a user agent as argument
    - **Data types:** `user-agent`

### [ThreatFox](vendors/ThreatFox/overview.md)

- **ThreatFox** `v1.0` - Check an IP, domain, URL or hash against ThreatFox (abuse.ch), a free platform for sharing indicators of compromise associated with malware.
    - **Data types:** `ip`, `domain`, `fqdn`, `url`, `hash`

### [TorBlutmagie](vendors/TorBlutmagie/overview.md)

- **TorBlutmagie** `v1.0` - Query https://torstatus.rueckgr.at/query_export.php/Tor_query_EXPORT.csv (formerly TorBlutmagie) for TOR exit nodes IP addresses or names.
    - **Data types:** `ip`, `domain`, `fqdn`

### [Tranco](vendors/Tranco/overview.md)

- **Tranco** `v1.0` - Get the popularity rank of a domain in the Tranco top 1 million list.
    - **Data types:** `domain`, `fqdn`

### [Triage](vendors/Triage/overview.md)

- **Triage** `v2.0` - Submit artifacts to the Recorded Future Triage sandbox service. This analyzer requires a paid subscription for the Private and Recorded Future sandboxes.
    - **Data types:** `ip`, `url`, `file`

### [urlDNA.io](vendors/urlDNA.io/overview.md)

- **UrlDNA New Scan** `v0.1.0` - Perform a new scan on urlDNA.io
    - **Data types:** `url`
- **UrlDNA Search** `v0.1.0` - Perform a search on urlDNA.io for IPs, domains or URLs
    - **Data types:** `ip`, `domain`, `url`

### [URLhaus](vendors/URLhaus/overview.md)

- **URLhaus** `v2.0` - Search domains, IPs, URLs or hashes on URLhaus.
    - **Data types:** `domain`, `fqdn`, `url`, `hash`, `ip`

### [URLScan.io](vendors/Urlscan.io/overview.md)

- **Urlscan.io Scan** `v0.2.0` - Scan URLs on urlscan.io
    - **Data types:** `url`, `domain`, `fqdn`
- **Urlscan.io Search** `v0.2.0` - Search IPs, domains, hashes or URLs on urlscan.io
    - **Data types:** `ip`, `domain`, `hash`, `fqdn`, `url`

### [VPNDetection](vendors/VPNDetection/overview.md)

- **VPNDetection** `v1.0` - Check an IP address for VPN, privacy relay, Tor, proxy, hosting and CDN use with VPNDetection. No API key needed.
    - **Data types:** `ip`

### [Vulners](vendors/Vulners/overview.md)

- **Vulners CVE** `v1.0` - Get information about CVE from powerful Vulners database.
    - **Data types:** `cve`
- **Vulners IOC** `v1.0` - Get information from the RST Threat Feed, which integrated with Vulners, for a domain, url or an IP address.
    - **Data types:** `url`, `domain`, `ip`

### [XposedOrNot](vendors/XposedOrNot/overview.md)

- **XposedOrNot BreachAnalytics** `v1.0` - Detailed XposedOrNot breach analytics for an email address: per-breach detail (date, records, exposed data classes, password-storage risk), first/latest exposure and overall risk. Free, no API key required.
    - **Data types:** `mail`
- **XposedOrNot CheckEmail** `v1.0` - Fast check of an email address against the XposedOrNot data-breach database. Returns the list of breaches the address appears in. Free, no API key required.
    - **Data types:** `mail`

## Local Responders

Run locally, without depending on an external service.

### [Test](vendors/Test/overview.md)

- **DevTools Echo Responder** `v1.0` - Development utility that simply echoes the input received by the responder.
    - **Data types:** `thehive:case`, `thehive:alert`, `thehive:case_artifact`, `thehive:case_task`, `thehive:case_task_log`
- **Test** `v1.0` - test
    - **Data types:** `thehive:case`, `thehive:alert`, `thehive:case_artifact`, `thehive:case_task`, `thehive:case_task_log`

## Free Subscription Responders

Call an external service whose vendor offers a free subscription tier.

### [AbuseIPDB](vendors/AbuseIPDB/overview.md)

- **AbuseIPDB Report** `v1.0` - Report an IP address to AbuseIPDB for abuse tracking and community sharing. Please, make sure to use the correct category in your Cortex responder configuration.
    - **Data types:** `thehive:case_artifact`

### [Elasticsearch](vendors/Elasticsearch/overview.md)

- **ElasticSecurity AlertStatusSync** `v1.0` - Sync TheHive case/alert status back to the corresponding Elastic Security detection alert(s), including a closing reason
    - **Data types:** `thehive:case`, `thehive:alert`

### [Jupyter](vendors/Jupyter/overview.md)

- **Jupyter Run Notebook Responder** `v1.0` - Execute a parameterized notebook in Jupyter
    - **Data types:** `thehive:case`, `thehive:case_artifact`, `thehive:alert`, `thehive:case_task`, `thehive:case_task_log`

### [Microsoft Defender for Office 365](vendors/MSDefenderOffice365/overview.md)

- **MSDefenderOffice365 allow** `v1.0` - Add entries to the Tenant Allow/Block List in the Microsoft 365 Defender
    - **Data types:** `thehive:case_artifact`
- **MSDefenderOffice365 block** `v1.0` - Add entries to the Tenant Allow/Block List in the Microsoft 365 Defender
    - **Data types:** `thehive:case_artifact`
- **MSDefenderOffice365 disallow** `v1.0` - Remove allow entries from the Tenant Allow/Block List in the Microsoft 365 Defender
    - **Data types:** `thehive:case_artifact`
- **MSDefenderOffice365 unblock** `v1.0` - Remove block entries from the Tenant Allow/Block List in the Microsoft 365 Defender
    - **Data types:** `thehive:case_artifact`

### [n8n](vendors/n8n/overview.md)

- **n8n** `v1.0` - Send data to n8n via webhook
    - **Data types:** `thehive:case`, `thehive:alert`, `thehive:case_artifact`, `thehive:case_task`, `thehive:case_task_log`

### [Slack](vendors/Slack/overview.md)

- **Slack CreateChannel** `v1.0` - Creates a Slack channel for a TheHive case, invites participants, and optionally posts a case summary and description.
    - **Data types:** `thehive:case`
- **Slack SyncChannel** `v1.0` - Syncs Slack channel conversations to TheHive task logs. Imports messages chronologically with file attachments for traceability.
    - **Data types:** `thehive:case`

### [Splunk](vendors/Splunk/overview.md)

- **SplunkES NotableStatusSync** `v1.0` - Sync TheHive case/alert status back to the corresponding Splunk Enterprise Security notable event(s)
    - **Data types:** `thehive:case`, `thehive:alert`

### [Telegram](vendors/Telegram/overview.md)

- **Telegram** `v1.0` - Send a message to Telegram with information from TheHive case
    - **Data types:** `thehive:case`

---

*This catalog is auto-generated. Do not edit manually.*
