# LifeLink — Blood Donor Finder

A responsive front-end prototype for finding blood donors by blood group, city/area and availability, plus submitting emergency blood requests.

## Quick start
1. Extract the ZIP.
2. Open the folder in VS Code.
3. Open `index.html` with the VS Code Live Server extension, or run `python -m http.server 8000` from this folder and visit `http://localhost:8000`.

No build tools or package installation are required.

## Features implemented
- Search/filter donor directory by blood group, city/area and availability.
- Donor profile cards with sample name, city/area, blood group and status.
- Donor registration form with required fields and phone pattern validation.
- Emergency blood request form with blood group, city, hospital, units and urgency.
- Demo forms persist in browser `localStorage`.
- Responsive desktop/tablet/mobile layout, empty state, modal dialogs and confirmation toast.
- Safety/privacy guidance; phone numbers are not displayed on public cards.

## Project submission documents
- `docs/PROJECT_STATEMENT.md` — problem statement, objectives, scope and outcome.
- `docs/WEBSITE_FEATURES.md` — implemented and planned features.
- `docs/AI_PROMPT.md` — complete prompt used to specify the project.
- `docs/TEST_REPORT.md` — 20 executed automated source/structure checks and results.
- `docs/DEMO_SCRIPT.md` — 5–7 minute demonstration guide.
- `docs/VIVA_QUESTIONS.md` — 20 viva questions with answers.

## Run the 20 tests
```bash
python -m unittest discover -s tests -v
```
The tests are automated source/structure checks, not end-to-end browser tests. See `docs/TEST_REPORT.md` for the exact scope and limitation.

## Important: prototype only
The listed donor profiles are fictional sample data. Forms save only to the current browser and do not send notifications or contact donors. Do not use this prototype for real medical emergencies.

## Before real-world launch
A production service needs a secure backend and database, verified donor phone numbers (OTP), consent and privacy controls, abuse reporting, real-time availability updates, notification delivery, admin moderation, and integration/coordination with licensed blood banks or hospitals. Donor eligibility and donation timing must be confirmed by qualified medical professionals. Never expose donor phone numbers publicly.

## Suggested production stack
- Frontend: React / Next.js
- Backend: Node.js + Express
- Database: PostgreSQL
- Authentication: OTP-based phone verification
- Notifications: SMS / WhatsApp provider with explicit consent
- Hosting: Vercel (frontend) and managed database/backend

## Suggested GitHub repository
`blood-donor-finder`
