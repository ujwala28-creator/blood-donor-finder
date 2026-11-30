# Viva Preparation — LifeLink

**1. What is your project?**  
LifeLink is a responsive blood donor finder website concept. Users can search sample donors by blood group, city and availability, register as donors, and submit emergency blood requests.

**2. What problem does it solve?**  
It organizes donor discovery and request information, which may otherwise be scattered across calls and social-media messages.

**3. Who are the users?**  
Patients' attendants, volunteer donors, hospitals/blood banks and administrators.

**4. What are the main modules?**  
Landing page, donor directory/search, donor registration, emergency request and safety information.

**5. Which technologies are used?**  
HTML for structure, CSS for styling and responsive layout, and JavaScript for filtering, form handling and browser storage.

**6. How does donor search work?**  
JavaScript filters the donor array based on selected blood group, city/area text and availability, then renders matching cards.

**7. What is localStorage?**  
It is browser storage that keeps key/value data on the same device and browser. It is used here only to demonstrate form submission persistence.

**8. Does this website send emergency alerts?**  
No. This is a frontend prototype. It saves a demo request locally; it has no backend or SMS/WhatsApp integration.

**9. Are the donor profiles real?**  
No. They are fictional sample records used to demonstrate the interface.

**10. How do you protect donor privacy?**  
The public cards do not expose phone numbers. A real system must require authentication, explicit consent and controlled contact sharing.

**11. What is the purpose of the availability status?**  
It lets a donor indicate whether they are currently willing/able to be contacted. A real system must timestamp and regularly reconfirm this status.

**12. What validations are present?**  
Required fields, browser-native form validation, a phone-number pattern, and numeric unit limits in the emergency form.

**13. Why is responsive design important?**  
Many users may access the site from phones, especially when searching quickly. The layout adapts to mobile, tablet and desktop widths.

**14. What are the limitations?**  
No backend, account verification, real-time database, notifications, medical eligibility checks or hospital integration. Sample data is not live.

**15. How would you improve it?**  
Add a secure backend and database, OTP verification, donor consent, admin moderation, request tracking, opt-in notifications and live availability updates.

**16. Why should phone numbers not be public?**  
Public exposure can cause spam, harassment and misuse. Contact should be shared only with permission through a secure workflow.

**17. Can the website decide if someone is eligible to donate?**  
No. Eligibility and safe donation timing must be assessed by qualified medical professionals and the blood bank.

**18. What happens if no donor matches?**  
The interface displays an empty state and the user can change the filters. In a real emergency, they should contact the hospital and licensed blood bank directly.

**19. How would you test the project?**  
Test search filters, combinations, empty results, required-field validation, registration and request persistence, modal behavior, privacy messaging and responsive layouts.

**20. What is the social impact?**  
It can make donor information easier to discover and requests more structured, potentially improving coordination when supported by verified data and medical institutions.
