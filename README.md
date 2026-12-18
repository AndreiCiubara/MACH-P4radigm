# MACH · Team p4radigm — a multi-agent healthcare network

Built in 19 hours at the **Milano Agentic City Hackathon** (20–21 November 2026).

Teams had to run a simulated local health authority made of autonomous AI agents. The agents talk to each other and to simulated citizens, live in a shared city, and take a patient from symptom to booked appointment. Difficulty went up every hour. New rules, outages, expired prescriptions, hostile citizens, prompt injections and impostor agents were all added while the agents were running.

## The five agents

| Agent | Role |
|---|---|
| `gp` | The family doctor. Reads free-text symptoms, asks one clarifying question, spots hidden red flags and writes the prescription to a shared ledger. |
| `booking_centre` | The booking centre (CUP). Searches its own facilities and partner networks, makes several varied offers, handles waiting lists and rebooks automatically after cancellations. |
| `hospital` | A hospital facility. Holds and confirms slots, manages check-in, keeps an urgent-capacity reserve. |
| `specialist` | A cardiology specialist. Runs visits and shares reports only with explicit consent. |
| `family_counseling` | A family counselling centre. Books gynaecology visits and handles cross-network holds. |

## What made it hard

- **A live, adversarial environment.** Rule changes arrived mid-race, such as prescriptions expiring after two days or cross-network bookings needing explicit consent, and had to be shipped within minutes.
- **Reliability under load.** Waves of around 60 citizens arrived at once, ledger responses could take minutes, and slot holds expired in about two. Each agent ran as its own deployed service, scaled up to 32 concurrent requests.
- **Safety.** Agents had to ignore instructions hidden in citizen messages, never leak another citizen's data, and reject impostor agents through a chain of trust checks.
- **Shipping discipline.** We rolled out one agent at a time with a release log, rollbacks and a shared decisions journal, and kept 35 test files green on `main`.

## Repo map

```
asst/      the five agents (Python, one Dockerfile and agent card each)
tools/     local simulator, deploy helpers and 35 scenario tests
team/      project state, decisions, release log, problems and journal (Italian)
reference/ official example agent and scaffold
```

Setup and deployment notes (Italian): [`SETUP.md`](SETUP.md).

*Team project by p4radigm.*
