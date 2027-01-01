# Mission dependencies

> SPOILERE. The validator in `game-engine/src/validate.ts` checks for cycles, unreachable missions and artifacts nobody can obtain.

```mermaid
flowchart TD
  L[Prima scrisoare] --> M1[1 Poarta fără adresă]
  M1 -->|rama| M2[2 Legile materiei]
  M2 -->|MATERIE| M3[3 Coridorul ecoului]
  M3 --> M4[4 Amintirea furată]
  M3 --> M5[5 Podul dintre lumi]
  M4 -->|MEMORIE, imagini| M6[6 Camera obiectelor mute]
  M5 --> M6
  M4 --> M7[7 Scara care se strânge]
  M5 --> M7
  M6 -->|REFLEXIE| M8[8 Vizitatorul fals]
  M7 -->|numele copacului| M8
  M8 -->|mărturisirea| R{Răspuns pentru Ecou}
  R --> M9[9 Nucleul de hârtie]
  M9 --> O[Opțional: un nume pentru Ecou]
  M9 --> E{Ultima ușă}
  O --> E
  E --> A[Camera de acasă]
  E --> D[Fereastra deschisă]
```

## Objects that come back

| Object | First seen | Used again |
|---|---|---|
| Prima scrisoare | Box | Mission 8 (signature, promise), mission 9 (initials) |
| Panoul din capac | Box | Mission 9, base of the board |
| Rama | Mission 1 | Mission 9 |
| Three seals | Missions 2, 4, 6 | Mission 9, order and direction |
| Three room pictures | Mission 4 | Mission 6 |
| Name of the tree | Mission 7 | Mission 8 |
