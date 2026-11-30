# 5–7 Minute Website Demo Script

## Before the demo
1. Extract the project ZIP.
2. Open the folder in VS Code.
3. Start VS Code Live Server on `index.html` (or run `python -m http.server 8000` in the project folder and open `http://localhost:8000`).
4. Use the fictional sample data only. Clear browser site data if you want a clean form-storage demonstration.

## Presentation flow
**0:00–0:45 — Introduction**  
“LifeLink is a blood donor finder concept. It helps users search potential donors by blood group, city and availability, and capture emergency requests in a structured way.”

**0:45–1:30 — Landing page**  
Show the hero section, Find a donor and Request blood buttons. Explain the design goal: a calm, simple interface with a clear emergency action.

**1:30–2:45 — Search donors**  
Scroll to the directory. Select O+ and show the filtered donor. Clear the group, enter Bengaluru and show city results. Select Available and explain that multiple filters can be combined. Enter a city/group combination with no matches to show the empty state.

**2:45–3:45 — Donor registration**  
Click Become a donor. Fill the demo form with fictional details and submit. Explain that this prototype stores the record only in browser localStorage; it does not verify or publish a real donor.

**3:45–4:45 — Emergency request**  
Click Request blood. Fill the blood group, city, hospital, units and urgency. Submit and show the confirmation message. Explain that no real alert is sent in this prototype.

**4:45–5:30 — Safety and privacy**  
Show the safety section. Explain that contact details are not shown on public donor cards and actual donation must be coordinated through licensed hospitals/blood banks.

**5:30–6:30 — Technical overview and future scope**  
Explain HTML/CSS/JavaScript, filtering logic and localStorage. Describe planned backend, OTP verification, database, opt-in notifications and admin moderation.

## Closing line
“LifeLink demonstrates how a simple, accessible digital directory can make donor discovery and emergency coordination more organized, while keeping medical decisions with qualified professionals.”
