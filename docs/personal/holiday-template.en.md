# holiday-template

Web app template for planning a trip for two, synced with Firebase.

- **Repository**: [alesop95/holiday-template](https://github.com/alesop95/holiday-template)
- **Technologies**: JavaScript (ES modules), Firebase Firestore and Hosting, Leaflet, Python, FastAPI
- **Period**: 06/2026 - ongoing

A web app for two people planning a trip together: itinerary, map, restaurants, packing list and shared expenses, with state kept in sync between both phones. I built it for private use under one starting constraint, zero cost. It holds two trips from summer 2026 and, next to them, four Python services that look up flights, places to stay and things to see.

## A trip is a folder

The visible part is JavaScript in native ES modules, with no framework and no build step. The shared code holds nothing about any particular trip: it reads stops, map points, currency and the trip identifier from `trip.config.js`.

The first idea was one Git branch per trip, dropped because each branch would have hidden the others. Every trip gets its own folder under `trips/` instead, with a copy of the shared code and its own Firebase Hosting site. The copying is deliberate duplication: a fix has to be carried into each folder by hand, but publishing one trip cannot break another. The separate site came later, when I realised the second trip would have overwritten the first at the same address. There is still a single Firebase project, with data split by identifier, so a new trip does not mean creating another one.

```mermaid
flowchart TD
  T["trip.config.js: trip content"] --> S["Web page, ES modules"]
  S <--> F["Firestore: ticks, notes, costs"]
  F <--> S2["Second phone"]
  S --> O["OSRM: order of stops"]
  S --> P["trip-planner"]
  P --> V["flight-search"]
  P --> A["stay-search"]
  P --> I["poi-search"]
  V --> GF["Google Flights"]
  A --> AB["Airbnb"]
  I --> OSM["Overpass, OpenStreetMap"]
```

Firestore only holds what changes during the trip. At first the itinerary was written there too on first load, and any later correction to the file stayed invisible until someone deleted the documents by hand. That happened more than once. Content is now always read from the file.

## Sources that disappear

The three search services share one structure: an adapter per source, a common output schema, and an in-memory cache lasting five minutes for flights, ten for stays and an hour for places. It was needed soon enough. The Amadeus adapter was already written when I found out that the free portal would close on 17 July 2026, and the one for Kiwi Tequila went the same way a week later. I deleted both before they had run a single real search, without touching anything else. Today there is one source per service, and for flights and stays it is read from the website, because there is no open API.

The fourth service, `trip-planner`, calls the other three in parallel. If one does not answer, it still returns the other two results and reports the error separately. Saving a result is done by the browser: doing it on the server would have meant looking after a Firebase service key, and this way the four services hold no secrets and no personal data.

Libraries had surprises of their own. In the Airbnb one, the public functions looked for results in the wrong part of the response and the total price was always zero, so the adapter calls the internal functions and takes the last item of the price breakdown.

## A hundred seconds to wake up

The first test from the live page failed at once, because an HTTPS page cannot call an HTTP service on a home computer. That led to Render and its free plan, which puts a service to sleep after about fifteen minutes. A search that took a few seconds locally took between 32 and 56 on Render, and with a 30-second limit the first full test came back with three errors. With all four services asleep, the worst case was estimated at about a hundred seconds.

It took three rounds to fix. One retry after 6 seconds was not enough, nor were two adding up to 28, while three at 15, 30 and 45 seconds were. The more useful fix was a different one: opening the search tab already wakes the services, so the time spent choosing dates and airports covers much of the wait. The delay is still there, and it is what zero cost buys.

## Tests and status

The services have 65 tests, run again on 29 December 2026 and all passing. They use fake responses shaped like the real ones, so they cannot tell whether a source has changed its format since. The interface has no automated tests.

The last feature dates from 7 August 2026: printing any tab to PDF through the browser's own dialog instead of a library. Once the trip it was needed for was over, work stopped. Two things are still open. Flight searches need checking on the deployed service. And simultaneous edits can collide: packing-list ticks are updated one at a time, while expenses and to-dos are rewritten whole, so if two people change them at the same moment the last one wins. The app opens in the browser and does not work offline.
