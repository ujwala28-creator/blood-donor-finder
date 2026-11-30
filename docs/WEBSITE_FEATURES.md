# LifeLink — Website Features

| # | Feature | User value | Current prototype status |
|---|---|---|---|
| 1 | Landing page | Explains purpose and primary actions | Implemented |
| 2 | Blood-group filter | Narrows donors to a matching group | Implemented |
| 3 | City/area search | Finds records in a selected city or area | Implemented |
| 4 | Availability filter | Filters Available / Unavailable profiles | Implemented |
| 5 | Donor cards | Shows sample name, area, city and blood group | Implemented with fictional data |
| 6 | Donor registration | Captures name, group, city, phone and availability | Demo form; local browser storage |
| 7 | Emergency request | Captures contact, blood group, city, hospital, units and urgency | Demo form; local browser storage |
| 8 | Form validation | Requires key details and validates phone/units | Browser-native validation |
| 9 | Request confirmation | Displays success toast after local save | Implemented |
| 10 | Mobile responsive layout | Adapts cards, navigation and forms for smaller screens | Implemented in CSS |
| 11 | Safety guidance | Advises licensed blood-bank/hospital coordination | Implemented |
| 12 | Privacy by design | Does not display phone numbers on donor cards | Implemented in prototype |
| 13 | Empty search state | Explains when no donors match | Implemented |
| 14 | Admin moderation | Reviews users and reports | Planned; not implemented |
| 15 | OTP verification | Verifies donor phone ownership | Planned; not implemented |
| 16 | Live availability | Donors update status in real time | Planned; not implemented |
| 17 | Emergency notifications | Sends alerts to opted-in matching donors | Planned; not implemented |
| 18 | Request tracking | Tracks request status and fulfilment | Planned; not implemented |

## Suggested production architecture
- Frontend: React or Next.js
- API: Node.js + Express
- Database: PostgreSQL or MongoDB with access controls
- Authentication: phone OTP and verified consent
- Notifications: compliant SMS/WhatsApp provider, opt-in only
- Hosting: frontend on Vercel; API/database on managed infrastructure

## Non-functional requirements
- Responsive and keyboard-accessible interface.
- HTTPS for all production traffic.
- Minimize collection and retention of personal data.
- Never expose phone numbers or medical information publicly.
- Rate-limit requests and provide reporting/moderation tools.
- Clear disclaimer that donor eligibility and donation timing are determined by qualified professionals.
