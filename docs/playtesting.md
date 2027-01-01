# Playtesting

No sessions have taken place. The targets are design goals, not results.

## Round 0, one family

Checks that the paper works. The assembler is not a player. Note especially mission 7 (folding) and mission 8 (light).

## Round 1, five independent families

1. Recruit families with a child aged 8 to 10 and two adults who have not heard the story. Get a parent's consent. Do not write down names. Do not film children without separate written consent.
2. Hand over the closed box and the app address, and say nothing else.
3. Observe with `release/playtest/Fisa_observatorului_SPOILERE.pdf`. Intervene only for safety.
4. Give parents and child separate questionnaires right after the ending. Parents state their price before they hear ours.
5. Write the results in `playtesting/test-results` the same day.

| Target | Measure |
|---|---|
| Setup under 10 minutes | Box opened to last envelope hidden |
| First discovery within 5 minutes | First envelope opened to mission 1 solved |
| 4 of 5 families finish without outside help | Observer |
| Child starts at least 3 discoveries | Column "who had the idea" |
| No mission needs its solution in 3 or more families | Hints column |
| No serious application failure | Defect log |

## After each family

Log every defect with severity 1 (blocks or unsafe), 2 (needs a solution), 3 (confuses) or 4 (cosmetic). Fix 1 immediately, and 2 when two families hit it. Batch the rest. After changing a puzzle, rebuild everything, rerun the tests and give the new version to a new family, because a family can only play once.

## Decision

Continue to a 50 or 100 copy run only if at least four families finish, no severity 1 defects remain, and at least three would buy episode 2.
