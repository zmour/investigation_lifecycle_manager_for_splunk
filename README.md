# Investigation Lifecycle Manager for Splunk

**Download:** [investigation-lifecycle-manager-for-splunk_110.tgz](https://github.com/zmour/investigation_lifecycle_manager_for_splunk/releases/latest)

Version 1.1.0 - Author: Ali Zemour (ali.zemour@gmail.com)

ES 8 investigations hold up to 100 findings, accept artifacts only from findings, cannot be filtered or deleted easily and are visible to every analyst. This app adds artifacts by hand, splits large investigations, flags findings attached to several investigations, gives open/closed views, purges empty or test investigations in dry run, and tracks confidential investigations: named readers and an alert when someone else opens them.

## Installation
Install from Splunkbase (or *Apps > Install app from file*) on the search head. The app works right after installation: there is nothing to configure, every page detects the data it needs.

Requires **Splunk Enterprise Security** 7.x or 8.x (Splunk Cloud or Enterprise). ES 8 investigations are read and updated through the ES public REST API v2 (`missioncontrol/public/v2`); ES 7 notables through `notable_update`.

## Pages
- **Overview**: flow map owners → investigations → status
- **Filters**: open and closed views
- **Artifacts**: add observables by hand
- **Split**: split above 90 findings
- **Purge**: delete empty or test investigations
- **Confidential**: named readers and access audit

## How to use it
1. Use *Filters* for open, closed and text filters.
2. On *Artifacts*, *Split* and *Purge*, read the plan in dry run first, then switch it off.
3. Mark confidential investigations on *Confidential* and enable the access alert.

### Alerting
Every alert ships **disabled**. Open *Settings > Searches, reports, and alerts*, enable the ones you need and add actions:
- **Email**: built in, set the recipients.
- **Microsoft Teams**: use the built-in *Webhook* action with a Teams workflow URL.
- **ServiceNow event or incident**: install the *Splunk Add-on for ServiceNow* and add its *ServiceNow Event Integration* or *ServiceNow Incident Integration* action.

### Requirements and compatibility
Splunk Enterprise 9.2+ and Splunk Cloud Platform. The 3D flow map panel needs Dashboard Studio support for custom visualizations (Splunk Cloud 10.1.2507+ / Enterprise 10.2+); on older versions only that panel stays empty.

### Support
Developer supported. Contact: ali.zemour@gmail.com

## Third-party software
three.js (MIT), see LICENSES/three.js-LICENSE.txt.
Splunk Enterprise SDK for Python (Apache 2.0), vendored in lib/splunklib.

## Release notes

### 1.1.0
- New icons.

## License

Apache-2.0. Bundled libraries keep their own license.
