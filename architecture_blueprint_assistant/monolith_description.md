# Monolithic Architecture

All the business logic of CarpoolConnect runs as **one deployable backend application** with internal modules that call each other directly, and one shared database.

## Components
- **Mobile App (iOS / Android)**: Interface for drivers and passengers: sign-up, schedule, search, booking, live trip view, chat, ratings.  
- **Admin Web App**: Interface for company administrators: dashboard, reports, incentives, user and domain management.  
- **Load Balancer**: Spreads requests across several identical copies of the monolith so it can handle commute peaks.  
- **Backend Monolith**: A single application (for example Python/Flask or Node.js) that contains every module below.  
- **Auth and SSO Module**: Login with corporate email or company SSO, sessions/tokens, and roles (employee, company admin, operator).  
- **User and Company Module**: Profiles, home and office locations, schedules, companies (tenants) and allowed email domains.  
- **Ride Matching Module**: Core logic that pairs drivers and passengers by route, pickup distance and departure time.  
- **Booking and Trips Module**: Single and recurring bookings, seat availability, trip status, live location and trip chat.  
- **Payments and Cost Sharing Module**: Calculates each trip's fuel and parking cost, splits it, and sends charges to the payment provider or payroll.  
- **Ratings and Reviews Module**: Stores trip ratings and computes each user's average.  
- **Eco-Impact and Reports Module**: Calculates kilometers shared and CO2 saved, and builds the admin dashboard and CSV/PDF exports.  
- **Notification Module**: Sends booking confirmations, delay alerts and monthly summaries by email and push.  
- **PostgreSQL Database**: One central database that stores all data, with a `company_id` on every table to keep each company's data separate.  
- **Redis Cache**: Keeps fast-changing data in memory: live driver locations, sessions, and recent matching results.  
- **External services**: Company SSO provider, maps and routing API, payment provider, and email/push services.  

## How it works
A request from the app goes through the load balancer to one copy of the monolith. Modules call each other as normal function calls (for example, Booking calls Payments when a trip ends) and share the same database transaction, which keeps data consistent and makes the system simple to build, test and deploy.

## Trade-offs
- **Pros**: fast to build for an MVP, one codebase and one deployment, easy debugging, strong data consistency.  
- **Cons**: the whole app must be redeployed for any change, one heavy module (like live tracking at peak hours) forces scaling the entire app, and a bug in one module can bring everything down.  
