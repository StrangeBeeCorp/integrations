# TheHive integrations catalog

The catalog of integrations and ready-to-use content for TheHive, Cortex and TheHive Flow.

## What it covers

- **Vendors**: the description, category and logo of each vendor
- **Analyzers**: the Cortex analyzers available for each vendor, to enrich observables
- **Responders**: the Cortex responders available for each vendor, to trigger response actions
- **TheHive Flow integrations**: the vendors that have integration nodes in TheHive Flow
- **TheHive Flow workflows**: ready-made workflow templates, either generic or built on a vendor's integration nodes
- **Functions**: TheHive functions of every type (API, notification, action and feeder), either generic or specific to a vendor
- **Notifications**: ready-to-use FilteredEvent triggers for TheHive notifications, either generic or specific to a vendor
- **Notifiers**: the notifiers TheHive can use when a notification is triggered
- **Case templates**: ready-to-import case templates, with their tasks and default values
- **Dashboard templates**: ready-to-import dashboards for cases, alerts, observables and TTPs
- **Knowledge Base**: example pages for the TheHive Knowledge Base of a SOC
- **Use cases**: step-by-step guides specific to a vendor
- **External integrations**: pointers to connectors maintained elsewhere

## Browse the catalog

- [All vendors](.generated/docs/overview.md)
- [Functions](.generated/docs/functions.md)
- [TheHive Flow workflows](.generated/docs/workflows.md)
- [Notifications](.generated/docs/notifications.md)
- [External integrations](.generated/docs/external-integrations.md)
- [Free and local integrations](.generated/docs/free-local.md)

## Layout

- `integrations/vendors/`: one folder per vendor
- `integrations/generic/`: content not tied to a vendor
- `.upstream/cortex/`: analyzer and responder definitions synced from [Cortex-Analyzers](https://github.com/TheHive-Project/Cortex-Analyzers), where their code lives
- `.generated/`: catalogs and documentation built from the folders above
