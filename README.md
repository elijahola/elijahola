<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elijahola/elijahola/master/assets/banner-dark.svg">
    <img alt="Elijah Olasunkanmi, AI Product Manager in Chicago. I ship specs and I ship code." src="https://raw.githubusercontent.com/elijahola/elijahola/master/assets/banner-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://vhyral.com"><img alt="Building Vhyral" src="https://img.shields.io/badge/building-Vhyral-0081f2?style=for-the-badge&labelColor=071a33"></a>
  <img alt="Previously Pulse Security AI" src="https://img.shields.io/badge/previously-Pulse_Security_AI-1b3f6e?style=for-the-badge&labelColor=071a33">
  <img alt="Previously Microsoft Identity" src="https://img.shields.io/badge/previously-Microsoft_Identity-1b3f6e?style=for-the-badge&labelColor=071a33">
  <a href="https://www.linkedin.com/in/elijaholasunkanmi/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=071a33"></a>
</p>

> **AI Product Manager, Chicago.** Five years at Microsoft from intern to Product Manager II on
> Identity, then the forward-deployed surface at Pulse Security AI. Now building
> [Vhyral](https://vhyral.com) full-time. I write the spec, and then I write the pull request.

---

## Receipts

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elijahola/elijahola/master/assets/receipts-dark.svg">
  <img alt="300M+ accounts in the sign-in migration at Microsoft. 7+ surfaces on API contracts I owned at Microsoft. $8M of fraud found in an $80M spend at Microsoft. 25 PRs merged in five months at Pulse Security AI. 356K lines of TypeScript and Python at Vhyral. 51 venues onboarded in four cities at VenueBox." src="https://raw.githubusercontent.com/elijahola/elijahola/master/assets/receipts-light.svg" width="100%">
</picture>

---

## How I actually work

```mermaid
flowchart LR
    A["Sit with the<br/>control owner"] --> B["Walk the register<br/>line by line"]
    B --> C["Find where it<br/>silently diverged"]
    C --> D["Spec with fixture-exact<br/>acceptance criteria"]
    D --> E["Reference implementation,<br/>as a real PR"]
    E --> F{"Graded eval,<br/>run twice"}
    F -->|"variance, not a gain"| D
    F -->|"holds on both runs"| G["Ship"]

    classDef field fill:#0081f2,stroke:#0081f2,color:#ffffff
    classDef build fill:#10233f,stroke:#0081f2,color:#ffffff
    classDef gate  fill:#fbbf24,stroke:#b45309,color:#071a33
    classDef done  fill:#047857,stroke:#047857,color:#ffffff
    class A,B,C field
    class D,E build
    class F gate
    class G done
```

**The loop is the point.** One pass cannot separate a real improvement from model variance, so
every code version runs twice on an identical prompt. That rule is why the numbers below are
numbers and not vibes.

<table>
<tr>
<td width="33%" valign="top">

### Forward-deployed

I sat with customer engineers and control owners, not on quarterly check-ins. I confirmed a
24-control register against a live tenant line by line and found where it had silently
diverged. One spec went from that conversation to production in six days.

</td>
<td width="33%" valign="top">

### Evals over vibes

8 graded cases across two lanes, against hand-built answer keys. Budget extraction went
2/8 to 6/8, documents read 12/41 to 48/48. I logged in the same tracker that the release
exam still had not passed.

</td>
<td width="33%" valign="top">

### PM who ships code

25 pull requests merged into a production monorepo in five months, built as reference
implementations in Claude Code and reviewed by engineers. It became standing team practice.

</td>
</tr>
</table>

Two more worth naming. At Microsoft I owned API contracts consumed by 7+ product surfaces and
built the sign-in and sign-up migration engine across Outlook, Teams, Xbox, Windows and M365,
sequencing rollout by risk tier across 300M+ accounts. And an unassigned Kusto query against an
$80M annual SMS authentication spend surfaced International Revenue Share Fraud taking roughly
10% of it. I built the mitigation workstream out of that audit.

---

## Building

<table>
<tr><td valign="top" width="50%">

### [Vhyral](https://vhyral.com) &nbsp;<img src="https://img.shields.io/badge/current_focus-0081f2?style=flat-square" alt="current focus">

Solo-built: web, iOS and Android. AI onboarding that builds a small business a working site,
bookings with Stripe deposits, lead alerts.

`~356,000` lines of TypeScript and Python · `1,410` commits on main · NestJS on Postgres,
Playwright and Puppeteer workers, Stripe, and OpenAI's SDK running the production AI features.

![TypeScript](https://img.shields.io/badge/TypeScript-3178c6?style=flat-square&logo=typescript&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776ab?style=flat-square&logo=python&logoColor=white)
![NestJS](https://img.shields.io/badge/NestJS-e0234e?style=flat-square&logo=nestjs&logoColor=white)
![Postgres](https://img.shields.io/badge/Postgres-4169e1?style=flat-square&logo=postgresql&logoColor=white)
![Stripe](https://img.shields.io/badge/Stripe-635bff?style=flat-square&logo=stripe&logoColor=white)

</td><td valign="top" width="50%">

### [OraVew / VenueBox](https://github.com/OraVew) &nbsp;<img src="https://img.shields.io/badge/where_the_thesis_came_from-1b3f6e?style=flat-square" alt="where the thesis came from">

The company I co-founded before Vhyral. We ran a 1,900 sq ft Chicago event venue and production
studio: 400+ guests a month, and 5 stars across 100+ reviews for the venue on Google, Peerspace,
TagVenue, Storefront and Zola.

I sold through those marketplaces and paid their commissions, so I built the direct-booking
alternative. First a channel manager for our own venue, then productized as VenueBox:
`51` venues onboarded across Chicago, Houston, Dallas and Philadelphia. I ran the paid
acquisition too: 38 Meta campaigns, 800+ qualified leads, one funnel at 404 leads for $9.06 each.

</td></tr>
</table>

> [!NOTE]
> **Most of my code is not on this profile.** [`github.com/OraVew`](https://github.com/OraVew)
> holds 13 repositories built between 2023 and 2026, and roughly 2,400 of its ~3,000 commits are
> mine, written while running the venue. The big ones are `cmbeta` (the channel manager and
> matchmaking platform, 2,213 commits), `channelmanager`, `veyraOS`, `honeybooker` and `venuebox`.

**[therapyequipped](https://github.com/elijahola/therapyequipped)** is public and the recent
commits are agent co-authored, so it is a fair example of how I work with coding agents.

---

## Stack and tools

![TypeScript](https://img.shields.io/badge/TypeScript-071a33?style=flat-square&logo=typescript&logoColor=3178c6)
![Python](https://img.shields.io/badge/Python-071a33?style=flat-square&logo=python&logoColor=ffd43b)
![NestJS](https://img.shields.io/badge/NestJS-071a33?style=flat-square&logo=nestjs&logoColor=e0234e)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-071a33?style=flat-square&logo=postgresql&logoColor=4169e1)
![Stripe](https://img.shields.io/badge/Stripe-071a33?style=flat-square&logo=stripe&logoColor=635bff)
![OpenAI](https://img.shields.io/badge/OpenAI_SDK-071a33?style=flat-square&logo=openai&logoColor=ffffff)
![Claude](https://img.shields.io/badge/Claude_Code-071a33?style=flat-square&logo=anthropic&logoColor=d97757)
![Playwright](https://img.shields.io/badge/Playwright-071a33?style=flat-square&logo=playwright&logoColor=2ead33)
![Puppeteer](https://img.shields.io/badge/Puppeteer-071a33?style=flat-square&logo=puppeteer&logoColor=40b5a4)
![Azure](https://img.shields.io/badge/Kusto-071a33?style=flat-square&logo=microsoftazure&logoColor=0078d4)

`LLM evals` · `agentic workflows` · `API contract design` · `forward-deployed delivery` · `0 to 1`

---

## Background

**BS Computer Science**, secondary major in Entrepreneurship, Washington University in St. Louis.
Completed while working full-time at Microsoft.

<p align="center">
  <br>
  <a href="https://vhyral.com"><img alt="vhyral.com" src="https://img.shields.io/badge/vhyral.com-0081f2?style=for-the-badge&logoColor=white&labelColor=071a33"></a>
  <a href="https://www.linkedin.com/in/elijaholasunkanmi/"><img alt="LinkedIn" src="https://img.shields.io/badge/in/elijaholasunkanmi-0a66c2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=071a33"></a>
  <img alt="Chicago, IL" src="https://img.shields.io/badge/Chicago,_IL-1b3f6e?style=for-the-badge&labelColor=071a33">
</p>
