## Analyzer (1)

### Enrich observables with intelligence

#### [MSDefenderOffice365 SafeLinksDecoder v1.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/analyzers/MSDefenderOffice365)
Decodes Office 365 ATP Safe Links to extract original URLs. Supports url observables containing safelinks.protection.outlook.com domains.

- **Author:** Louis HUSSON
- **License:** AGPL-V3
- **Data Types:** `url`

---

## Responders (4)

### Trigger automated responses

#### [MSDefenderOffice365 unblock v1.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/responders/MSDefenderOffice365)
Remove block entries from the Tenant Allow/Block List in the Microsoft 365 Defender

- **Author:** Vito Piserchia
- **License:** AGPL-V3
- **Data Types:** `thehive:case_artifact`

#### [MSDefenderOffice365 disallow v1.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/responders/MSDefenderOffice365)
Remove allow entries from the Tenant Allow/Block List in the Microsoft 365 Defender

- **Author:** Vito Piserchia
- **License:** AGPL-V3
- **Data Types:** `thehive:case_artifact`

#### [MSDefenderOffice365 block v1.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/responders/MSDefenderOffice365)
Add entries to the Tenant Allow/Block List in the Microsoft 365 Defender

- **Author:** Joe Lazaro
- **License:** AGPL-V3
- **Data Types:** `thehive:case_artifact`

#### [MSDefenderOffice365 unblock v1.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/responders/MSDefenderOffice365)
Remove block entries from the Tenant Allow/Block List in the Microsoft 365 Defender

- **Author:** Joe Lazaro
- **License:** AGPL-V3
- **Data Types:** `thehive:case_artifact`
