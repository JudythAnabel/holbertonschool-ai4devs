# User Stories – CarpoolConnect

Users: **Drivers** and **Passengers** (employees) and **Company Administrators** (HR / sustainability managers).  
Priorities: MVP, High, Medium, Low.

### User Story 1
As an employee, I want to sign up with my corporate email or company SSO so that I only ride with verified coworkers.

**Acceptance Criteria**:
- Sign-up is only accepted from email domains registered by the company administrator.  
- A verification link is sent and must be confirmed before the user can offer or book rides.  
- Users can sign in with the company's SSO provider in one step.  

**Priority**: MVP

### User Story 2
As an employee, I want to set my home area, office and work schedule so that the app can match me with compatible commuters.

**Acceptance Criteria**:
- User can save a home pickup area, an office location, and working days with start and end times.  
- User chooses a role: driver, passenger, or both.  
- Changes to the schedule are used for matching from the next day.  

**Priority**: MVP

### User Story 3
As a passenger, I want to see drivers whose route and schedule match mine so that I can find a ride to work quickly.

**Acceptance Criteria**:
- The system lists drivers whose route passes within 2 km of my pickup area and who leave within 15 minutes of my start time.  
- Each result shows the driver's name, rating, departure time and available seats.  
- Results appear in under 3 seconds.  

**Priority**: MVP

### User Story 4
As a passenger, I want to book a seat for one day or every week so that my commute is organized in advance.

**Acceptance Criteria**:
- Passenger can book a single date or a recurring weekly ride on selected days.  
- A ride cannot be booked when no seats are left.  
- Both driver and passenger receive a confirmation notification.  

**Priority**: MVP

### User Story 5
As a driver, I want to publish my daily route and number of free seats so that coworkers can join my commute.

**Acceptance Criteria**:
- Driver sets the route, departure time, working days and seats available (1 to 4).  
- Driver can accept or decline each booking request, or turn on auto-accept.  
- The number of available seats updates as soon as a booking is confirmed or cancelled.  

**Priority**: MVP

### User Story 6
As a passenger, I want to see the driver's live location and chat with them on the day of the ride so that pickups are on time.

**Acceptance Criteria**:
- The driver's live location is visible starting 15 minutes before departure.  
- Driver and passengers can exchange messages in a trip chat.  
- Everyone in the trip is notified if the driver is late or cancels.  

**Priority**: MVP

### User Story 7
As a driver, I want fuel and parking costs to be split automatically so that sharing my car does not cost me money.

**Acceptance Criteria**:
- The cost of each trip is calculated from distance and the company's rate per kilometer, plus parking.  
- The cost is split equally among the driver and the passengers.  
- Passengers can pay in the app or by payroll deduction if the company enables it.  

**Priority**: High

### User Story 8
As a passenger, I want to rate my driver and see others' ratings so that the community stays reliable and safe.

**Acceptance Criteria**:
- After each completed trip, every participant can rate the others from 1 to 5 stars and leave a comment.  
- A user's average rating is shown on their profile and in search results.  
- Users with an average below 3 stars after 5 trips are flagged to the administrator.  

**Priority**: High

### User Story 9
As a company administrator, I want a dashboard of participation and trips so that I can measure how well the commute program is working.

**Acceptance Criteria**:
- The dashboard shows active users, trips per week, and average riders per car.  
- Data can be filtered by date range and by office location.  
- Reports can be exported as CSV.  

**Priority**: High

### User Story 10
As an employee, I want to see how much CO2 I have saved by carpooling so that I stay motivated to keep sharing rides.

**Acceptance Criteria**:
- The profile shows total kilometers shared and CO2 saved, updated after every completed trip.  
- CO2 is calculated as the emissions of the cars that stayed home, using a documented average per kilometer.  
- A monthly summary is sent to the user by email.  

**Priority**: Medium

### User Story 11
As a company administrator, I want to set incentives like reserved carpool parking so that more employees choose to share rides.

**Acceptance Criteria**:
- Administrator can create incentive rules (e.g. reserved parking for cars with 2+ riders, monthly rewards).  
- Employees who qualify are notified automatically.  
- The dashboard shows how many employees benefited from each incentive.  

**Priority**: Medium

### User Story 12
As a company administrator, I want to manage users and allowed email domains so that only current employees can use the platform.

**Acceptance Criteria**:
- Administrator can add or remove allowed email domains.  
- Administrator can deactivate a user, which cancels their upcoming rides and notifies the other riders.  
- Every admin action is recorded in an audit log with date and author.  

**Priority**: Low

