# NyayaVanni Frontend

React 19 + Vite + Tailwind CSS frontend application for NyayaVanni.

## Setup

```bash
npm install
cp .env.example .env
```

Set `VITE_API_URL` in `frontend/.env` (defaults to `http://localhost:8000`).

## Scripts

- `npm run dev` — Start Vite development server (`http://localhost:5173`)
- `npm run lint` — Run ESLint across `src/`
- `npm run build` — Build production bundle to `dist/`
- `npm run preview` — Preview production build locally
- `npm test -- --run` — Run Vitest + React Testing Library unit tests
