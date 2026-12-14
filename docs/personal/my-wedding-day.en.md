# my-wedding-day

React and Firebase web app for organising a real wedding, from guests to the evening.

- **Repository**: private, not browsable
- **Technologies**: React 18, TypeScript, Firebase (Firestore, Authentication, Cloud Functions, Hosting), Terraform
- **Period**: 04/2026 - ongoing

A web application for organizing a real wedding, from guests' RSVPs to the evening itself. It is a single page application in React 18 and TypeScript with an all-Firebase backend (Firestore, Authentication, Cloud Functions, Hosting) and no server of its own. Guests sign in with personal credentials and find the RSVP, logistics information, the program, the gift registry, the guestbook, song proposals for the music setlist and photo sharing. An admin panel manages families and guests, table seating, the menu, vendors and content moderation, and the venue staff, the band and the photographer each have a dedicated view.

Every session starts from a login Cloud Function that checks the credentials server-side and returns a token carrying the role, which Firestore security rules read. State is handled with Jotai, errors with fp-ts, emails are MJML templates compiled at build time, and the interface is in Italian and English. The project has a four-job CI pipeline, end-to-end tests with Playwright on Firebase emulators, Sentry monitoring, rate limiting and App Check. The Google services setup of the development and production environments, that is authentication, Hosting, data expiry and the App Check key, is described as code with Terraform, in two separate environments, but for now the development environment is described in full while production only has authentication, and the app is not in production yet; every change goes through a plan that is read before it is applied. The code is private because it contains real data, and a public repository with only the technical documentation, cleaned of personal data, is planned.
