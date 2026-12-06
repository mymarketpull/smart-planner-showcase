# Architecture (high level)

Public-facing overview only. Boxes and arrows — no internal modules, algorithms, or connector details.

```mermaid
flowchart LR
  User[User]
  Portal[Bitrix24 portal iframe]
  FE[Frontend UI]
  API[Backend API]
  AI[AI planning service]
  Store[Storage]

  User --> Portal
  Portal --> FE
  FE --> API
  API --> AI
  API --> Store
  AI --> Store
```

## Flow in plain words

1. The user opens the app inside a Bitrix24 portal iframe.
2. The frontend shows backlog and calendar slots and talks to the backend API.
3. The API coordinates reads/writes with storage and may ask the AI planning service for a proposed layout.
4. Confirmed plans and slot data persist in storage; the UI reflects the result back in the iframe.
