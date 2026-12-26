# Architecture

```mermaid
flowchart LR
  Sim[Simulator] --> API[FastAPI server]
  Fan[Fan and admin pages] <-->|REST and WebSocket| API
  API <--> DB[(MongoDB)]
  API --> LLM[LLM API]
```

## Data model
| Collection | Main fields | Unique |
|---|---|---|
| users | email, name, role, password hash | email |
| balls | seq, game, innings, over, ball, batter, bowler, runs, extra, wicket, commentary, score | seq |
| predictions | game, innings, over, bucket, user, name, points | game, innings, over, user |
| chat | name, text, at | |
| blocked | word | |
| lines | commentary templates | |

## Live feed and reconnect
Each ball gets an increasing `seq` and is stored before it is broadcast. A client connects with `since=<seq>`. The server subscribes it to live messages first, then replays stored balls, then skips duplicates. A client that falls too far behind is dropped and replays on reconnect. After a restart, the match state is rebuilt from stored balls.

## Predictions
Only the next over is open. Predictions and deliveries share a lock, and a unique index allows one prediction per fan per over. Exact bucket: 10 points; neighbouring bucket: 3.

## Security
Passwords are hashed with bcrypt. JWTs last 24 hours. The role is read from the database on each request.

## AI
- Commentary: the LLM writes a pool of line templates once; the server fills in player names. A basic line is used if the LLM is unavailable.
- Ask: the LLM only classifies the question; every number comes from match state. Supported: score, run rate, target, top scorer, top wicket-taker. Other questions are refused.
- Moderation: word filter, admin blocked words, then the LLM. If the LLM fails, only the word lists apply.

## Limits and next steps
- One process: clients, rate limits and the simulator live in memory.
- At 100,000 fans the single WebSocket server is the first bottleneck. Next: several WebSocket servers with Redis pub/sub, one separate simulator, rate limits in Redis, cached replay.
- Commentary is template-based rather than generated per ball.

## Trade-offs
| Choice | Benefit | Cost |
|---|---|---|
| One process, in-memory fan-out | Simple, no Redis | Cannot run multiple instances |
| Commentary templates | Few LLM calls, fast feed | Less specific lines |
| LLM only classifies questions | It cannot invent numbers | Narrow range of questions |
| Moderation fails open | Chat works during LLM outages | Some abuse may pass |