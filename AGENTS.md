# BlueApp

BlueApp is a currency tool focused on Argentine exchange rates.
It uses Python, FastAPI, and DolarApi.

## Project structure

- project.py: terminal interface, exchange-rate fetching, and calculations.
- api.py: FastAPI endpoints.
- blueapp.html: frontend starting point.

## Development guidelines

- Keep the frontend simple: plain HTML, CSS, and JavaScript.
- Reuse existing calculation functions in API endpoints.
- Keep terminal input and printing out of API handlers.
- Validate amounts and handle unavailable exchange rates.
- Never commit secrets, .env files, or virtual environments.
- Avoid adding dependencies unless necessary.
- Keep changes focused on the requested task.

## Verification

- Check that changed Python files compile.
- For frontend changes, check loading, success, and error states.
- Mock exchange-rate requests in automated tests.