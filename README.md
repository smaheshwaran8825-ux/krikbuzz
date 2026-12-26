# Krikbuzz Live

A real-time cricket match centre with a simulated, always-running match (id `demo`).

**Live:** https://krikbuzz-fe23.onrender.com/ (admin page: `/admin`)

## Features
- Ball-by-ball feed over WebSocket, with replay of missed balls
- Over predictions and leaderboard
- Fan chat with rate limit, word filter and AI moderation
- “Ask the match”, answered from match data
- Admin page: extra delivery, replay, message deletion, blocked words, CSV download

## Stack
FastAPI, MongoDB, native WebSockets, HTML and JavaScript, any OpenAI-compatible LLM API.

## Run locally
Copy `.env.example` to `.env` and fill in the values:

Then:

    pip install -r requirements.txt
    uvicorn main:app --env-file .env --port 8000

## Tests
    pytest

Tests cover scoring rules. API contract tests are not written yet.

## Test logins
| Role | Email | Password |
|---|---|---|
| Fan | FILL-IN | FILL-IN |
| Admin | FILL-IN | FILL-IN |

## Feature status
| Feature | Status |
|---|---|
| M1 Auth and roles | Implemented |
| M2 Live feed and scorecard | Implemented |
| M3 Realtime and replay | Implemented; 50-client test not yet run |
| M4 Predictions and leaderboard | Implemented |
| M5 Chat, rate limit, moderation | Implemented; word lists only if the LLM fails |
| M6 AI commentary and Ask | Partial: template-based commentary; Ask covers 5 question types |
| M7 Product quality | FILL-IN after testing on a phone, keyboard and screen reader |
| G1 Redis scaling | Not done |
| G2 Innings summary | Not done |
| Bonus | Not done |

## AI usage log
| Tool | Used for |
|---|---|
| Claude | Admin page, chat deletion and blocked-word routes, README and ARCHITECTURE drafts, deployment and debugging help |
| FILL-IN | Any other AI help, including with the core app |
