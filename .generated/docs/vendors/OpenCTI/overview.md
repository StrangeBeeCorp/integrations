## Analyzers (4)

### Enrich observables with intelligence

#### [OpenCTI SearchExactObservable v2.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/analyzers/OpenCTI)
Query multiple OpenCTI instances for a specific observable.

- **Author:** ANSSI
- **License:** AGPL-V3
- **Data Types:** `domain`, `ip`, `url`, `fqdn`, `uri_path`, `user-agent`, `hash`, `mail`, `mail_subject`, `registry`, `regexp`, `other`, `filename`, `mail-subject`

#### [OpenCTI SearchObservables v2.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/analyzers/OpenCTI)
Query multiple OpenCTI instances for a list of observables matching a pattern.

- **Author:** ANSSI
- **License:** AGPL-V3
- **Data Types:** `domain`, `ip`, `url`, `fqdn`, `uri_path`, `user-agent`, `hash`, `mail`, `mail_subject`, `registry`, `regexp`, `other`, `filename`, `mail-subject`

#### [OpenCTI v6 SearchExactObservable v2.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/analyzers/OpenCTI)
Query multiple OpenCTI v6 instances for a specific observable.

- **Author:** ANSSI
- **License:** AGPL-V3
- **Data Types:** `domain`, `ip`, `url`, `fqdn`, `uri_path`, `user-agent`, `hash`, `mail`, `mail_subject`, `registry`, `regexp`, `other`, `filename`, `mail-subject`

#### [OpenCTI v6 SearchObservables v2.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/analyzers/OpenCTI)
Query multiple OpenCTI v6 instances for a list of observables matching a pattern.

- **Author:** ANSSI
- **License:** AGPL-V3
- **Data Types:** `domain`, `ip`, `url`, `fqdn`, `uri_path`, `user-agent`, `hash`, `mail`, `mail_subject`, `registry`, `regexp`, `other`, `filename`, `mail-subject`

---

## TheHive Flow node (1)

### Orchestrate this vendor from TheHive Flow workflows

Look up threat intelligence in OpenCTI and push observables, indicators and sightings back.

**Example use cases:**

- Look up the observables of a TheHive alert in OpenCTI and add the related threat context
- Push the IOCs of a closed case to OpenCTI as indicators with their relationships
- Record a sighting in OpenCTI when a known indicator appears in a TheHive alert

TheHive Flow is TheHive's native automation and orchestration engine, available exclusively with the TheHive ONE plan.
