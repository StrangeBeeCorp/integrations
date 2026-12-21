## Responder (1)

### Trigger automated responses

#### [Wazuh v1.0](https://github.com/TheHive-Project/Cortex-Analyzers/blob/master/responders/Wazuh)
Block an IP on a host via Wazuh agent

- **Author:** Wes Lambert
- **License:** AGPL-V3
- **Data Types:** `thehive:case`, `thehive:case_artifact`

---

## TheHive Flow node (1)

### Orchestrate this vendor from TheHive Flow workflows

Investigate and respond on Wazuh-monitored agents, including active response and file integrity monitoring.

**Example use cases:**

- Run an active response such as firewall-drop on an agent from a TheHive case
- Add the file integrity monitoring findings of an agent to a case
- Restart an agent or assign it to a quarantine group during containment

TheHive Flow is TheHive's native automation and orchestration engine, available exclusively with the TheHive ONE plan.
