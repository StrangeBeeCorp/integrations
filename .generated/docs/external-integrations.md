# External Integrations Catalog

Integrations built and hosted outside this repository, by vendors or the community, that connect other platforms with TheHive and Cortex.

## Summary

- **Total External Integrations:** 12
- **Vendors:** 11
- **Categories:** 4

## EDR

### falcon2thehive

Real-time connector that streams CrowdStrike Falcon detection events into TheHive, turning Falcon alerts into actionable TheHive Alerts. Supports DetectionSummaryEvent, IdentityProtectionEvent, and MobileDetectionSummaryEvent with automatic observable extraction and TTP mapping.

- **Vendor:** [CrowdStrike Falcon](vendors/CrowdstrikeFalcon/overview.md)
- **Type:** `connector`
- **Links:** [Documentation](https://github.com/StrangeBeeCorp/falcon2thehive)

### TheHive Connector

Native connector provided by HarfangLab to send security events (SecEvents) from the HarfangLab EDR Manager to TheHive.

- **Vendor:** [HarfangLab](vendors/HarfangLab/overview.md)
- **Links:** [Documentation](https://harfanglab.io/connectors/)

## SIEM & Analytics

### TheHive Connector for Kibana

Native Kibana connector that allows Elasticsearch to create alerts and create cases in TheHive

- **Vendor:** [Elasticsearch](vendors/Elasticsearch/overview.md)
- **Type:** `connector`
- **Links:** [Documentation](https://www.elastic.co/docs/reference/kibana/connectors-kibana/thehive-action-type)

### TheHive SOAR Connector

Official Splunk SOAR connector with 16 actions for case management, task operations, observable handling, and TTP tracking to automate incident response workflows between Splunk and TheHive

- **Vendor:** [Splunk](vendors/Splunk/overview.md)
- **Type:** `soar-connector`
- **Links:** [Documentation](https://splunkbase.splunk.com/app/5939)

### TheHive/Cortex Technical Add-on

Bidirectional integration add-on that pulls case and alert events from TheHive, retrieves Cortex job information, and enables creating alerts/cases and executing functions in TheHive directly from Splunk searches and dashboards

- **Vendor:** [Splunk](vendors/Splunk/overview.md)
- **Type:** `technical-addon`
- **Links:** [Documentation](https://splunkbase.splunk.com/app/5329)

## SOAR & Automation

### Cortex and TheHive Nodes

Pre-built workflow nodes that enable automated data transfer and task orchestration between n8n, Cortex analyzers/responders, and TheHive cases/alerts/observables

- **Vendor:** [n8n](vendors/n8n/overview.md)
- **Type:** `workflow-nodes`
- **Links:** [Documentation](https://n8n.io/integrations/thehive-5/)

### TheHive Project Integration

Native Cortex XSOAR integration that enables bidirectional case synchronization, task management, observable handling, and automated workflows between XSOAR and TheHive with support for case merging and mirroring

- **Vendor:** [PAN Cortex XSOAR](vendors/CortexXSOAR/overview.md)
- **Type:** `integration`
- **Links:** [Documentation](https://xsoar.pan.dev/docs/reference/integrations/the-hive-project)

### TheHive Extension

Rapid7 InsightConnect extension that enables automated workflows with TheHive for case management, alert handling, and incident response orchestration

- **Vendor:** [Rapid7 InsightConnect](vendors/InsightConnect/overview.md)
- **Type:** `extension`
- **Links:** [Documentation](https://extensions.rapid7.com/extension/thehive)

### TheHive 5 Integration

Native Shuffle app integration that enables workflow automation with TheHive 5 for automated case management, alert handling, and incident response orchestration

- **Vendor:** [Shuffle](vendors/Shuffle/overview.md)
- **Type:** `app`
- **Links:** [Documentation](https://shuffler.io/apps/thehive/integrations/TheHive_5)

### TheHive Project Connector

Native Tines credential connector that enables workflows to interact with TheHive for automated incident creation, updates, and case management

- **Vendor:** [Tines](vendors/Tines/overview.md)
- **Type:** `connector`
- **Links:** [Documentation](https://www.tines.com/solutions/products/thehive-project/)

## Threat Intelligence

### TheHive Integration (via Polarity)

Polarity-TheHive integration that enables security analysts to search TheHive instances for indicators, create and manage cases, view case details including severity and status, and understand indicator context through summary tags for coordinated incident response

- **Vendor:** [ThreatConnect](vendors/ThreatConnect/overview.md)
- **Type:** `integration`
- **Links:** [Documentation](https://threatconnect.com/marketplace/thehive/)

### The Hive App for ThreatQ

Webhook-based connector that monitors TheHive case and observable events in real time and pushes them to ThreatQ - mapping cases to ThreatQ events or incidents and synchronizing observables as typed indicators with TLP, tags, and bidirectional attribute updates.

- **Vendor:** [ThreatQ](vendors/ThreatQ/overview.md)
- **Type:** `connector`
- **Links:** [Documentation](https://helpcenter.threatq.com/Integration_Documentation/app/The_Hive.htm)

---

*This catalog is auto-generated. Do not edit manually.*
