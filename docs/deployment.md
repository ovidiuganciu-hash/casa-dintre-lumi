# Installing and publishing the app

**Single file:** `release/offline-app/Casa_dintre_lumi.html`. Double-click on a laptop. Not reliable from the file app of a phone.

**Hosted (recommended for customers):** run `npm run build` in `frontend` and upload `frontend/dist` to any static host with HTTPS. HTTPS is required for offline mode. Nothing needs to run on a server.

- Serve `index.html` and `sw.js` with `Cache-Control: no-cache`. Files in `assets/` can be cached for a year.
- Increase the cache name in `frontend/public/sw.js` when you publish a new version.
- Keep the address stable once it is printed, for example as a QR code. No address or QR code is printed yet, because no domain has been chosen.
- The app sends nothing anywhere. Progress stays in the browser of that device. Access logs of the hosting company are a separate privacy question.

**Local development:** `cd frontend && npm install && npm run dev`.
