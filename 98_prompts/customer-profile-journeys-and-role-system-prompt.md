---
aliases:
  - Customer Profile Journeys And Role System Prompt
tags:
  - vault/capoeira
  - type/prompt
  - section/prompts
---
# Customer Profile, Journeys, and Role System

> [!summary]
> This note is the prompt brief and generation template for the school's full customer segmentation, journey architecture, development pipelines, and role ladder.

## Use The Output First

The actual generated strategic output now lives in:

- [[01_strategy/customer-segmentation-and-development-system|Customer Segmentation and Development System]]
- [[05_marketing/03_customer-segment-playbooks|Customer Segment Playbooks]]
- [[06_sales/customer-journey-maps|Customer Journey Maps]]
- [[07_operations/development-stage-kpis|Development Stage KPIs]]
- [[08_growth/assistant-and-community-ambassador-pathways|Assistant and Community Ambassador Pathways]]

## Why This Note Exists

The school does not only need better marketing.

It needs a more explicit model of:

- who enters the school
- why they enter
- what scares them
- how they move from curiosity to commitment
- how different people should be engaged, taught, retained, and developed

This note turns that need into a structured strategic workstream that can inform:

- [[00_executive/00_gtm_strategy|GTM Strategy]]
- [[05_marketing/02_gtm-segment-value-prop-matrix|Segment Value Proposition Matrix]]
- [[06_sales/gtm_funnel_playbook|GTM Funnel Playbook]]
- [[07_operations/onboarding-automation-spec|Onboarding Automation Spec]]
- [[08_growth/disciple-development-pipeline|Disciple Development Pipeline]]

## Local Context

- School: Capoeira Angola Palmares Orlando
- Location: Orlando, Florida
- Lineage: Capoeira Palmares
- Mestre: Norival Moreira de Oliveira (`Mestre No`)
- Current school-state challenge: good instruction, weak packaging, unclear progression, and insufficient retention architecture

## Linked Strategy Assumptions

- Monday `Angola Fit` is the only cold-entry product: [[01_strategy/source-of-truth|Source of Truth]]
- Tuesday `Foundations Lab` is earned after starter-path completion and readiness confirmation
- Thursday `Game Lab` remains gated
- Saturday and Sunday stay open as belonging and culture layers
- Wednesday Zoom remains optional support, not a replacement for in-person progression

## Integrated Working Prompt

```md
Act as a world-class growth strategist, ethnographer, and martial-arts school operator specializing in Capoeira Angola, customer segmentation, retention, and community-based education.

I need you to design a full customer-profile and development system for a Capoeira school.

## Context
School: Capoeira Angola Palmares Orlando
Location: Orlando, Florida
Lineage: Capoeira Palmares / Mestre Norival Moreira de Oliveira (Mestre No)
Offerings:
- Movement / fitness entry classes
- Foundations classes
- Game / roda classes
- Music and songs classes
- Outdoor / community experiences
- Optional online support

School goal:
- Identify who the real customers are
- Understand how different people enter through movement, music, culture, fitness, identity, or belonging
- Build customer journeys and pipelines that move people from casual interest into deeper school roles
- Improve conversion, retention, disciple development, and long-term school health

## Important framing
Do not stereotype people. Use age, sex/gender, life stage, body condition, and skill level only where they meaningfully affect motivation, confidence, onboarding, communication, and progression.

Treat Capoeira as a multidimensional experience with 3 major entry/value domains:
1. Movement
2. Music
3. Culture / identity / belonging

Also recognize that people may enter for one reason and stay for another.

## Your tasks

### 1. Build customer profiles
Identify and define the main customer segments across:
- Age
- Sex/gender
- Stage of life
- Body condition / fitness baseline
- Athletic confidence
- Music confidence
- Cultural interest
- Social confidence
- Skill level
- Time availability
- Budget sensitivity
- Identity aspiration

For each segment, explain:
- Who they are
- What they want
- What scares or blocks them
- What they think they are buying
- What they are actually buying
- Which part of Capoeira attracts them first: movement, music, culture, belonging, discipline, fitness, artistry, or status
- Which class/day should be their best entry point
- Which message will resonate most
- What would cause them to leave early

### 2. Create a segmentation framework
Create a segmentation model that includes:
- Demographic lens
- Psychographic lens
- Behavioral lens
- Readiness lens
- School-role lens

Organize customers into clear groups such as:
- Client
- Beginner student
- Committed student
- Player
- Cultural participant
- Disciple / advanced practitioner
- Assistant / future teacher

Explain the difference between customer type and school role.

### 3. Build customer journeys
Create customer journeys for each major segment from:
Awareness -> Interest -> First contact -> First class -> Early retention -> Structured progression -> Identity buy-in -> Role in school

For each journey include:
- Trigger
- Hopes
- Friction points
- Needed support
- Best CTA
- Best follow-up
- Best class progression
- Upgrade moment
- Retention risk
- Recovery strategy if they disengage

### 4. Build pipelines into stage of development
Design pipelines that move people from entry to deeper development.

I want pipelines for at least these entry types:
- Fitness-first adult
- Martial-arts / skill seeker
- Music-first / culture-first participant
- Community / belonging seeker
- Out-of-shape or body-conscious beginner
- High-potential advanced practitioner
- Future disciple / leadership candidate

For each pipeline define:
- Entry product
- First 30 days
- First 90 days
- Required exposures
- Skill milestones
- Music milestones
- Cultural milestones
- Relationship milestones
- Commitment markers
- Role transition criteria

### 5. Map roles in the school
Define the roles people can grow into inside the school:
- Client
- Student
- Player
- Cultural bearer
- Disciple
- Assistant
- Instructor candidate
- Community ambassador

For each role define:
- What it means
- Required behaviors
- Required attendance rhythm
- Required movement competency
- Required music competency
- Required cultural competency
- How the school should market to them
- How the school should engage them
- How the school should retain them
- How the school should know they are ready for the next role

### 6. Marketing and engagement strategy by segment
For each customer segment provide:
- Core message
- Emotional hook
- Offer hook
- Best channel
- Best type of content
- Best visual language
- Best testimonial type
- Best conversion CTA
- Best follow-up sequence
- Best community touchpoint
- Best retention mechanism

Separate messaging by:
- Movement-first
- Music-first
- Culture-first
- Identity-first
- Fitness-first
- Advanced / disciple-track

### 7. Build a practical school operating model
Recommend:
- Which classes should be open entry
- Which should be earned / gated
- Which should be retention-focused
- Which should be disciple-forming
- Which moments should trigger invitations into deeper roles

Also define:
- What metrics to track by segment
- What metrics to track by pipeline
- What metrics to track by development stage

### 8. Output format
Structure the answer in this order:
1. Executive summary
2. Segmentation framework
3. Customer profile matrix
4. Journey maps by segment
5. Development pipelines
6. Role ladder inside the school
7. Marketing and engagement strategy
8. Retention risks and interventions
9. KPI dashboard
10. Immediate implementation priorities for the next 30 / 60 / 90 days

## Output requirements
- Be specific, not generic
- Use tables where helpful
- Distinguish between what is ideal and what is realistic
- Flag assumptions clearly
- Show where movement, music, and culture each play a role
- Show how people move from customer to school member to leader
- Make the system usable by a real Capoeira school, not just theoretically interesting
```

## Intended Outputs Inside This Vault

The prompt above should ultimately produce or strengthen:

- a stronger segmentation layer in [[05_marketing/02_gtm-segment-value-prop-matrix|Segment Value Proposition Matrix]]
- clearer first-30-day and first-90-day journeys in [[06_sales/gtm_funnel_playbook|GTM Funnel Playbook]]
- sharper development-stage and unlock logic in [[07_operations/student-progression-tracker|Student Progression Tracker]]
- richer disciple and assistant-path logic in [[08_growth/disciple-development-pipeline|Disciple Development Pipeline]]
- tighter role definitions in [[03_curriculum/road-to-professor-and-beyond|Road to Professor and Beyond]]

## Suggested Follow-On Notes

If this workstream is expanded further, create or deepen:

1. [[05_marketing/03_customer-segment-playbooks|Customer Segment Playbooks]]
2. [[06_sales/customer-journey-maps|Customer Journey Maps]]
3. [[07_operations/development-stage-kpis|Development Stage KPIs]]
4. [[08_growth/assistant-and-community-ambassador-pathways|Assistant and Community Ambassador Pathways]]

## Use This Note When

- you need the school's most complete segmentation brief
- you want a reusable AI prompt grounded in Palmares Orlando reality
- you want GTM, development, and disciple formation to share the same customer model
## Related Notes

- [[Home]]
- [[01_strategy/README|Strategy MOC]]
- [[00_executive/00_gtm_strategy|GTM Strategy]]
