---
status: done
priority: normal
scheduled: 2026-11-06
dateCreated: 2026-11-06T02:34:50.169-08:00
dateModified: 2026-11-06T04:01:40.138-08:00
tags:
  - task
completedDate: 2026-11-06
---


- A good code design is the first step to software architecture.
- Flowchart of programming:  `Get problem -> Learn Code -> Code solution -> Clean Up.

### Key goal of software architecture
> **minimize the amount of knowledge you need to have in-cranium before you can make progress.**


# Architecture, Performance, and Games

**Source:** Game Programming Patterns — Robert Nystrom

## 1. Software Architecture

Organizing code and components rather than implementing individual algorithms.

**Good architecture = Making future changes easier.**

## 2. Programming Cycle

`Problem → Understand Code → Implement → Clean Up → Repeat`

- Understanding existing code is often the most time-consuming stage.
- Refactoring keeps code organized.
- Automated testing helps prevent regressions.
## 3. Coupling & Decoupling
- **Coupling:** Dependency between components.
- **Decoupling:** Reducing unnecessary dependencies.
Benefits of decoupling:
- Independent understanding of components.
- Easier modifications.
- Fewer changes spreading across the codebase.

**Goal:** Minimize the knowledge required before making progress.

## 4. At What Cost?

Good architecture comes with trade-offs:
- Abstraction and modularity improve maintainability.
- Designing and maintaining architecture requires time and effort.
- Excessive abstraction introduces unnecessary complexity.
- Speculative flexibility can become harmful.

**YAGNI — You Aren't Gonna Need It:** Don't implement flexibility or features based only on uncertain future requirements.

## 5. Performance and Speed

There is a trade-off between flexibility and runtime performance.

| Approach                     | Characteristics                                                   |
| ---------------------------- | ----------------------------------------------------------------- |
| Concrete method calls        | Less flexible, potentially cheaper                                |
| Virtual methods / interfaces | More flexible, runtime dispatch overhead                          |
| C++ templates                | Compile-time flexibility, often without runtime dispatch overhead |

**Two different speeds:**

- Development speed: How quickly you can modify and experiment.
- Runtime speed: How efficiently the game executes.

Optimization often makes code less flexible.

**Author's recommendation:** Keep code flexible while game design is evolving. Optimize later when requirements become clearer.

## 6. The Good in Bad Code

Not all code needs production-level architecture.

**Prototyping:** Writing minimally functional code to test a gameplay idea.

- Useful for rapid experimentation.
- Avoid spending time polishing code that may be discarded.
- Clearly identify throwaway code.
- If prototype code might become permanent, write it defensively.

**Important:** Prototype code must either be disposable or maintainable.

## 7. Striking a Balance

Software development involves three competing goals:

1. Maintainable architecture (long-term development speed).
2. Runtime performance (game execution speed).
3. Fast implementation (short-term development speed).

Optimizing one can negatively affect another.

There is no universal solution; choose based on the project's current needs.

## 8. Simplicity

The author considers simplicity an effective way to manage these competing constraints.

- Prefer clean, direct solutions.
- Get data structures and algorithms right.
- Avoid unnecessary code and abstractions.
- Look for general solutions instead of writing separate conditional logic for every use case.

**Simplicity is not merely writing less code; it is finding the simplest solution that correctly handles the problem.**

## 9. Final Advice from the Author

- Use abstraction and decoupling when flexibility is genuinely needed.
- Consider performance throughout development, but delay restrictive low-level optimizations until later.
- Experiment quickly without leaving an unmanageable mess.
- Don't waste time polishing code that will definitely be discarded.
- **Have fun making games.**

---

## Core Principles to Remember

1. Architecture is about managing change.
2. Low coupling makes code easier to understand and modify.
3. Excessive abstraction creates unnecessary complexity.
4. YAGNI: Don't build speculative features.
5. Flexibility improves development speed; optimization improves runtime speed.
6. Prototype quickly, but distinguish disposable code from production code.
7. Balance maintainability, runtime performance, and implementation speed.
8. Prefer simplicity over unnecessary complexity.