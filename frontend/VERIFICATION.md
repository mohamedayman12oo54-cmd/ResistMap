# Frontend checks
Use Node 24 and npm. Run npm ci, npm run build, npm run test:pages and npm run lint. Run node test-auth.mjs separately with ports 8000 and 5197 free. Use npm run dev for the local UI.

The jsdom test uses a simulated session and reduced motion. Browser layout, real database access and email delivery are outside its coverage. The 38 protected image previews are static. The access and recovery forms prepare drafts for an administrator and do not submit them. No production credentials or backend are included.
