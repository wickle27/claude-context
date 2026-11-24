# Business Context — Excelerate Sports LLC

Entity-level record. Leg-specific positioning lives with each leg.

---

## Entity

**Legal entity:** Excelerate Sports LLC
**Owner:** Oliver Jordan
**Location:** Westerville, Central Ohio

Excelerate Sports LLC is the parent company. It operates two revenue legs.

## Revenue legs

| Leg | Business | Customer | Model | Context file |
|---|---|---|---|---|
| **OJF** | Oliver Jordan Football Performance | Parents of youth and high-school athletes | B2C, session packs and digital products | `Legs/OJF/business-context.md` |
| **Arena** | Indoor/arena football team startup consulting | Prospective team owners | B2B, advisory engagement | `Legs/Arena/business-context.md` |

**Do not blend the two.** They share an owner, an entity, and an operating system. They share nothing else: different customers, different voice, different pricing, different risk profile.

## What is shared across legs

- The operating system in `_System/` (roles, routing, project flow, approval gates)
- The credential and experience base: 20+ years experience, NASM, USATF Level 1, Nike SPARQ / NFL methodology
- Oliver's approval authority over anything involving money, minors, publishing, or authoritative decisions

## What is never shared across legs

- Pricing. Each leg's `decisions.md` is authoritative for its own line.
- Brand voice. OJF speaks to parents. Arena speaks to owners and operators.
- Proof points. OJF proof (400+ athletes trained) is training proof. It is not consulting proof and must not be presented as such.
- Client and athlete data. See each leg's `data-rules.md`.
