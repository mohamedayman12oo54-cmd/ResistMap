# Local account integration

The UI uses http://127.0.0.1:5173 for both npm run dev and npm run preview. Leave VITE_API_BASE_URL unset. The proxy forwards only login, me, logout and health/live to http://127.0.0.1:8000. In the backend runtime environment include the exact UI origin in ALLOWED_ORIGINS, for example

    ALLOWED_ORIGINS=["http://127.0.0.1:8000","http://127.0.0.1:5173"]

The proxy preserves the browser origin. The static dist folder alone needs equivalent routing. Open /status.html for liveness or /#/login for sign-in. A valid session is required for /#/account-profile. The dashboard remains a visual prototype.

Run node test-auth.mjs with ports 8000 and 5197 free. The temporary fixture tests the client and proxy only. It does not exercise database access, browser cookie handling or real authentication.
