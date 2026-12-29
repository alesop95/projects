# frontend-evolution-drum-machine

Course on the evolution of the frontend: the same drum machine written sixteen times, from a single script to the platform of 2026.

- **Repository**: [alesop95/frontend-evolution-drum-machine](https://github.com/alesop95/frontend-evolution-drum-machine)
- **Technologies**: JavaScript, TypeScript, React, Next.js, Svelte, Web Audio API, Webpack, Vite, Node.js, SQLite
- **Period**: 12/2026, completed

The project started at Politecnico di Milano in the 2018/19 academic year, in the course Advanced Coding Tools and Methodologies, the same one behind the [glove that harmonizes a keyboard](gesture-glove-harmonizer.md): a drum machine in plain HTML, CSS and JavaScript, written years before AI coding assistants. In 2026 it became a complete learning path.

The same drum machine written sixteen times, from a single browser script to the web platform of 2026, to understand which problem made each technology necessary. The look never changes: what sits behind it does. Eleven stages follow the main line, from the single script to AMD, CommonJS and ES modules, then React in the browser, on the server, statically generated and with server components, up to an application with an API and a database. Five bridge machines cover the steps in between: jQuery, Backbone, class-based React with Redux, signals with Svelte 5, and the native platform with no build step.

Around the machines there is a course in Italian with 27 modules and 26 labs. Stages 0 to 8 are the starting material: the first follows the university course, while those with React and Next.js use versions released later. They are kept as they were, flaws included: each module explains what to fix and why, and four stages have a repaired copy next to them. Stages 9 and 10 and the bridges were written for the course. Stage 9 separates the audio engine from React and schedules hits ahead of time on the audio clock, whereas earlier stages relied on `setInterval`; stage 10 adds a Node.js server with SQLite and a validation schema shared with the client. A local showcase plays the machines and displays the files behind them. The JavaScript reaching the browser is measured stage by stage: from 2.7 kB compressed with ES modules to 109.3 kB with the full application.

On every push GitHub Actions runs the checks on a clean machine: it confirms that the code excerpts in the modules match their source files, that each lab fails without its solution and passes with it, and it builds the applications. The course is complete and runs locally; there is no online version. Browser checks were done in Chromium: Firefox, Safari and phones have not been tested yet.
