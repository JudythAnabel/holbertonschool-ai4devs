# Application Concept – CarpoolConnect

## Application
Corporate commute management platform: employees of the same company share their daily ride to work, split the costs automatically, and track the CO2 they save, while their employer manages the program from an admin dashboard.

## Core Features
- Verified sign-up with corporate email or company SSO (closed network of coworkers)
- Route and schedule matching for recurring daily commutes
- Ride booking: single rides or recurring weekly rides
- Real-time trip coordination: live driver location, trip chat, push notifications
- Automatic cost sharing (fuel and parking), paid in-app or by payroll deduction
- Ratings and reviews after every trip
- Eco-impact tracking: kilometers shared and CO2 saved per user and per company
- Admin dashboard: participation reports, incentive rules, user and domain management, CSV/PDF exports

## Users
- **Drivers (employees)**: want to fill empty seats on their daily route and share fuel and parking costs with trusted coworkers
- **Passengers (employees)**: want affordable, reliable rides to work that match their schedule
- **Company Administrators (HR / sustainability)**: want to run the commute program, set incentives, and report participation and CO2 savings
- **Platform Operators (CarpoolConnect staff)**: onboard new companies, monitor the system, and handle support

## Constraints
- **Scalability**: multi-tenant (one platform, many companies, data isolated per company); support 500 companies, 200K registered users and 20K concurrent users at morning and evening commute peaks
- **Performance**: ride matching results in under 3 seconds; live location updates every 5 seconds during active trips
- **Availability**: 99.9% uptime during commute hours (6:00–10:00 and 16:00–20:00 local time)
- **Compliance**: GDPR and local privacy laws for location data (collected only during active trips, user consent required); PCI DSS for payments, handled by a certified payment provider so no card data is stored; audit log of all admin actions
- **Security**: SSO (SAML / OpenID Connect), encryption in transit (TLS) and at rest, role-based access (employee, company admin, operator)
- **Platforms**: mobile-first native apps for iOS and Android for employees; responsive web app for company administrators
- **Integrations**: maps and routing API, payment provider, payroll systems, email and push notification services
