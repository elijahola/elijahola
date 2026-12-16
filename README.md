<p align="center">
  <img alt="Elijah Olasunkanmi, Greater Chicago Area. I've shipped to 300M users and I still answer the door. Ex-Microsoft PM II, AI product, forward-deployed, LLM evals." src="https://raw.githubusercontent.com/elijahola/elijahola/master/assets/hero.svg" width="100%">
</p>

<p align="center">
  <a href="https://www.vhyral.com/elijah"><img alt="Full profile" src="https://img.shields.io/badge/full_profile-vhyral.com/elijah-3f3f46?style=for-the-badge&labelColor=18181b"></a>
  <a href="https://vhyral.com"><img alt="Vhyral" src="https://img.shields.io/badge/building-Vhyral-3f3f46?style=for-the-badge&labelColor=18181b"></a>
  <a href="https://www.linkedin.com/in/elijaholasunkanmi/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-3f3f46?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=18181b"></a>
</p>

Product manager who writes the spec and then writes the pull request. Five years at Microsoft on
Identity, from intern to PM II, then the forward-deployed surface at Pulse Security AI. Now
building [Vhyral](https://vhyral.com) full-time.

---

## What I Build

<table>
<tr><td valign="top" width="50%">

**Account Access Logic Engine** &nbsp;<kbd>Microsoft</kbd>

The system that decides what a user sees between hitting a Microsoft product and actually using
it. Sign-in, recovery, fraud detection, compliance enforcement, across Outlook, Teams, Xbox,
Copilot, Windows and Office 365 at once. 300 million accounts.

Consolidated 100-plus possible interrupt screens down to 23. Ran Kusto SQL across billions of
auth events to build the cost model before anyone asked for it.

</td><td valign="top" width="50%">

**CAE Strict Location Enforcement** &nbsp;<kbd>Microsoft</kbd>

Enterprise access control for Azure Active Directory. Took Continuous Access Evaluation from
5 tenants to 10,000-plus across financial services, telecom and car manufacturing.

The product problem was a permission model that enforces compliance in real time without
locking out legitimate users mid-session. The docs are
[in my fork](https://github.com/elijahola/azure-docs), and upstream.

</td></tr>
<tr><td valign="top">

**The eval harness** &nbsp;<kbd>Pulse Security AI</kbd>

8 graded cases across two lanes against hand-built answer keys, because a wrong number is worse
than no number when the number moves money.

Every code version runs twice on an identical prompt. One pass cannot separate a real change
from model variance. 25 pull requests merged into the production monorepo in five months,
written as reference implementations and reviewed by engineers.

</td><td valign="top">

**[Vhyral](https://vhyral.com)** &nbsp;<kbd>Co-Founder</kbd>

Built from the internal tooling I made to operate OraVew. Once I had a working system, other
operators wanted it.

TypeScript SaaS: mobile-first site builder, Stripe payments, contracts, calendar sync, an AI
intake agent on the Anthropic API with Twilio TwiML for outbound qualification. Web, iOS and
Android. ~356,000 lines, 1,410 commits on main.

</td></tr>
</table>

> [!NOTE]
> **Most of my code is not on this profile.** [`github.com/OraVew`](https://github.com/OraVew)
> holds 13 repositories built between 2023 and 2026, and roughly 2,400 of its ~3,000 commits are
> mine, written while running the venue. The big ones are `cmbeta` (channel manager and
> matchmaking, 2,213 commits), `channelmanager`, `veyraOS`, `honeybooker` and `venuebox`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/elijahola/elijahola/master/assets/proof-dark.svg">
  <img alt="Release exam: budget extraction 2 of 8 to 6 of 8, golden cases 1 of 5 to 4 of 5, documents read 12 of 41 to 48 of 48, logged as still not passed. 300M+ accounts on the sign-in path. $10M COGS saved on an $80M spend. 25 PRs merged in five months. 356K lines in Vhyral." src="https://raw.githubusercontent.com/elijahola/elijahola/master/assets/proof-light.svg" width="100%">
</picture>

---

## How I Think

**A gamer just wants to play FIFA with his friend.**
One support agent shared a video of a user hitting seven consent and upsell screens back to back
trying to reach Outlook. They never made it to the inbox. That video became the anchor. Make the
security layer invisible when things are fine, and precise when they are not.

**The $80M cost breakdown didn't exist. I built it.**
Nobody asked. I pulled session data across billions of auth events and found half of SMS OTP
spend came from forgotten passwords, and that splitting consumed from unconsumed codes showed
exactly where the fraud was. Prioritization fights end when someone brings the spreadsheet
everyone references.

**Technically the modal opened. The user never saw it.**
The z-index sat below another component. You only catch that watching session replays: someone
tries, fails, and moves on. It is why requirements written at a distance from the system almost
always miss something, and it is in every acceptance criterion I write now.

```mermaid
flowchart LR
    A["Sit with the<br/>control owner"] --> B["Walk the register<br/>line by line"]
    B --> C["Find where it<br/>silently diverged"]
    C --> D["Spec with fixture-exact<br/>acceptance criteria"]
    D --> E["Reference implementation,<br/>as a real PR"]
    E --> F{"Graded eval,<br/>run twice"}
    F -->|"variance, not a gain"| D
    F -->|"holds on both runs"| G["Ship"]

    classDef step fill:#18181b,stroke:#52525b,color:#fafafa
    classDef gate fill:#fafafa,stroke:#18181b,color:#18181b
    classDef done fill:#52525b,stroke:#52525b,color:#ffffff
    class A,B,C,D,E step
    class F gate
    class G done
```

---

## Behind the Lens

I also pick up a camera.

<a href="https://www.vhyral.com/elijah">
  <img alt="Four frames from drone footage: the Chicago River dyed green on St. Patrick's Day, the West Loop at night, the Chicago River at night, and Wrigleyville by day." src="https://raw.githubusercontent.com/elijahola/elijahola/master/assets/lens.jpg" width="100%">
</a>

<sub>St. Patrick on the Chicago River · West Loop · Chicago River at night · Wrigleyville.
Listing and home tour films at <a href="https://www.vhyral.com/elijah">vhyral.com/elijah</a>.</sub>

---

## Background

| | |
|---|---|
| **Microsoft** · May 2020 to May 2025 | PM Intern, SWE Intern, PM I, PM II. Consumer and Enterprise Identity. |
| **OraVew** · Jun 2023 to Jun 2025 | Chicago community venue and production space. 400+ guests a month, 5 stars across 100+ reviews for the venue. |
| **VenueBox → Vhyral** · Jan 2024 to present | Co-Founder and Product Lead. TypeScript SaaS built out of operator pain. |
| **Pulse Security AI** · 2026 | AI product, forward-deployed on the flagship enterprise design partner. |
| **OraHacks** · 2023 to present | Co-founded a volunteer-run nonprofit hackathon for Chicago builders. 70+ participants, $5K+ in prizes. |
| **Washington University in St. Louis** | BS Computer Science and Entrepreneurship, August 2023. Completed while working full-time at Microsoft. |

**Stack**

![TypeScript](https://img.shields.io/badge/TypeScript-3f3f46?style=flat-square&logo=typescript&logoColor=white)
![Python](https://img.shields.io/badge/Python-3f3f46?style=flat-square&logo=python&logoColor=white)
![NestJS](https://img.shields.io/badge/NestJS-3f3f46?style=flat-square&logo=nestjs&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-3f3f46?style=flat-square&logo=postgresql&logoColor=white)
![Stripe](https://img.shields.io/badge/Stripe-3f3f46?style=flat-square&logo=stripe&logoColor=white)
![Anthropic](https://img.shields.io/badge/Claude_API-3f3f46?style=flat-square&logo=anthropic&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-3f3f46?style=flat-square&logo=openai&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-3f3f46?style=flat-square&logo=playwright&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-3f3f46?style=flat-square&logo=ffmpeg&logoColor=white)
![Azure](https://img.shields.io/badge/Kusto-3f3f46?style=flat-square&logo=microsoftazure&logoColor=white)

---

## Let's Talk

Interested in fintech, AI, identity, security and hospitality.

<p>
  <a href="https://www.vhyral.com/elijah"><img alt="vhyral.com/elijah" src="https://img.shields.io/badge/vhyral.com/elijah-3f3f46?style=for-the-badge&labelColor=18181b"></a>
  <a href="https://www.linkedin.com/in/elijaholasunkanmi/"><img alt="LinkedIn" src="https://img.shields.io/badge/in/elijaholasunkanmi-3f3f46?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=18181b"></a>
  <img alt="Chicago, IL" src="https://img.shields.io/badge/Chicago,_IL-18181b?style=for-the-badge&labelColor=18181b">
</p>
