# Project Development Prompt

Act as a senior full-stack engineer and UI/UX designer. Build **LifeLink**, a beautiful, responsive and accessible blood donor finder website for a student project. The visual style should feel calm, trustworthy and human: warm off-white backgrounds, deep burgundy/red accents, clear typography, generous whitespace, rounded cards and subtle motion. Avoid clutter and make the emergency action prominent.

## Core user journeys
1. A visitor selects a blood group, enters a city or area, optionally filters by availability, and views matching donor cards.
2. A volunteer opens the donor registration form and submits name, blood group, city, phone number and availability.
3. A patient attendant creates an emergency request with contact name, blood group, city, hospital/blood bank, units required and urgency.

## Required pages/components
- Responsive landing page with clear calls to action.
- Donor directory with blood-group, city and availability filters; result count and empty state.
- Donor profile card that never exposes private contact details publicly.
- Donor registration form with validation and consent.
- Emergency request form with validation and clear confirmation.
- Safety/privacy section and footer disclaimer.
- Later production features: authenticated donor dashboard, admin moderation, OTP verification, request tracking, opt-in notifications and real-time availability.

## Engineering requirements
- Use semantic HTML, accessible labels, keyboard-friendly controls and responsive CSS.
- Keep data handling separate from UI components.
- Validate all inputs on both client and server.
- Never hard-code real personal data. Use clearly labelled fictional seed data in demos.
- Do not expose phone numbers, identity documents or health information in public search results.
- Use consent-based notifications and audit important changes.
- Include automated tests for filters, validation, registration, emergency requests, privacy and responsive behavior.
- Provide setup instructions, environment variable examples and deployment instructions.

## Safety constraints
This is a coordination tool, not a medical service. Do not determine donor eligibility or recommend transfusions. Direct users to licensed blood banks/hospitals and qualified medical professionals. In a real emergency, users must contact their hospital and local emergency services directly. Do not claim donor availability is medically confirmed.

Deliver the complete source code, README, project statement, feature list, 20 test cases with execution results, a demo script and viva questions with answers. Clearly distinguish implemented features from planned production features. Do not fabricate test results or claim integrations that are not present.
