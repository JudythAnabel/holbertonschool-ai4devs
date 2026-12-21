# Microservices Architecture

CarpoolConnect is split into **independent services**, each with its own code, its own database, and its own deployment. Services talk through the API Gateway, direct REST calls when they need an immediate answer, and an event bus when they only need to announce that something happened.

## Services
- **API Gateway**: Single entry point for the mobile and admin apps. Checks the access token, applies rate limits, and routes each request to the right service.  
- **Auth Service**: Login with corporate email or company SSO, issues tokens, and manages roles (employee, company admin, operator). Own database: users' credentials and sessions.  
- **User and Company Service**: Profiles, home and office locations, work schedules, companies (tenants) and allowed email domains.  
- **Matching Service**: Pairs drivers and passengers by route, pickup distance and departure time, using the maps API. Stateless, so it can scale up quickly at commute peaks.  
- **Booking and Trip Service**: Single and recurring bookings, seat availability, and trip status. Publishes events such as `TripBooked`, `TripCancelled` and `TripCompleted`.  
- **Location Tracking Service**: Receives the driver's position every 5 seconds during an active trip and pushes it to passengers over WebSockets. Stores only live data in Redis, which also limits location data for privacy.  
- **Payment Service**: Calculates and splits trip costs when it receives `TripCompleted`, charges through the payment provider or payroll, and publishes `PaymentProcessed`.  
- **Rating Service**: Stores trip ratings, computes averages, and flags low-rated users to administrators.  
- **Notification Service**: Listens to events on the bus and sends emails and push notifications (confirmations, delays, cancellations, monthly summaries).  
- **Analytics and Eco-Impact Service**: Listens to trip events to calculate kilometers shared and CO2 saved, and serves the admin dashboard and CSV/PDF reports.  
- **Event Bus (Kafka / RabbitMQ)**: Carries events between services so they stay loosely coupled: the Booking service does not need to know who reacts to a completed trip.  
- **Database per Service**: Each service owns its data (PostgreSQL for most, Redis for live locations), and no service reads another service's database directly.  

## Interactions
1. A passenger searches for a ride: Gateway → Matching Service, which reads schedules from the User and Company Service and routes from the maps API.  
2. The passenger books: Gateway → Booking and Trip Service, which saves the booking and publishes `TripBooked`; the Notification Service sends confirmations to the driver and the passenger.  
3. During the trip: the driver's app sends its position to the Location Tracking Service, which streams it to the passengers.  
4. When the trip ends: Booking publishes `TripCompleted`; the Payment Service splits and charges the cost, the Analytics Service adds the CO2 saved, and the Notification Service asks riders to rate each other.  

## Trade-offs
- **Pros**: each service scales on its own (Matching and Location at peak hours), teams deploy independently, and one failing service (for example Ratings) does not stop rides.  
- **Cons**: more infrastructure to run and monitor, network calls between services, harder debugging across services, and data consistency across databases must be handled with events instead of one transaction.  
