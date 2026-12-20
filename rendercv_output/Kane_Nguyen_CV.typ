// Import the rendercv function and all the refactored components
#import "@preview/rendercv:0.3.0": *

// Apply the rendercv template with custom configuration
#show: rendercv.with(
  name: "Kane Nguyen",
  title: "Kane Nguyen - CV",
  footer: context { [#emph[Kane Nguyen -- #str(here().page())\/#str(counter(page).final().first())]] },
  top-note: [ #emph[Last updated in Dec 2026] ],
  locale-catalog-language: "en",
  text-direction: ltr,
  page-size: "us-letter",
  page-top-margin: 0.7in,
  page-bottom-margin: 0.7in,
  page-left-margin: 0.7in,
  page-right-margin: 0.7in,
  page-show-footer: true,
  page-show-top-note: true,
  colors-body: rgb(0, 0, 0),
  colors-name: rgb(0, 79, 144),
  colors-headline: rgb(0, 79, 144),
  colors-connections: rgb(0, 79, 144),
  colors-section-titles: rgb(0, 79, 144),
  colors-links: rgb(0, 79, 144),
  colors-footer: rgb(128, 128, 128),
  colors-top-note: rgb(128, 128, 128),
  typography-line-spacing: 0.6em,
  typography-alignment: "justified",
  typography-date-and-location-column-alignment: right,
  typography-font-family-body: "Source Sans 3",
  typography-font-family-name: "Source Sans 3",
  typography-font-family-headline: "Source Sans 3",
  typography-font-family-connections: "Source Sans 3",
  typography-font-family-section-titles: "Source Sans 3",
  typography-font-size-body: 10pt,
  typography-font-size-name: 30pt,
  typography-font-size-headline: 10pt,
  typography-font-size-connections: 10pt,
  typography-font-size-section-titles: 1.4em,
  typography-small-caps-name: false,
  typography-small-caps-headline: false,
  typography-small-caps-connections: false,
  typography-small-caps-section-titles: false,
  typography-bold-name: true,
  typography-bold-headline: false,
  typography-bold-connections: false,
  typography-bold-section-titles: true,
  links-underline: false,
  links-show-external-link-icon: false,
  header-alignment: center,
  header-photo-width: 3.5cm,
  header-space-below-name: 0.7cm,
  header-space-below-headline: 0.7cm,
  header-space-below-connections: 0.7cm,
  header-connections-hyperlink: true,
  header-connections-show-icons: true,
  header-connections-display-urls-instead-of-usernames: false,
  header-connections-separator: "",
  header-connections-space-between-connections: 0.5cm,
  section-titles-type: "with_partial_line",
  section-titles-line-thickness: 0.5pt,
  section-titles-space-above: 0.5cm,
  section-titles-space-below: 0.3cm,
  sections-allow-page-break: true,
  sections-space-between-text-based-entries: 0.3em,
  sections-space-between-regular-entries: 1.2em,
  entries-date-and-location-width: 4.15cm,
  entries-side-space: 0.2cm,
  entries-space-between-columns: 0.1cm,
  entries-allow-page-break: false,
  entries-short-second-row: true,
  entries-degree-width: 1cm,
  entries-summary-space-left: 0cm,
  entries-summary-space-above: 0cm,
  entries-highlights-bullet:  "•" ,
  entries-highlights-nested-bullet:  "•" ,
  entries-highlights-space-left: 0.15cm,
  entries-highlights-space-above: 0cm,
  entries-highlights-space-between-items: 0cm,
  entries-highlights-space-between-bullet-and-text: 0.5em,
  date: datetime(
    year: 2026,
    month: 12,
    day: 20,
  ),
)


= Kane Nguyen

  #headline([AI-native Fullstack Engineer])

#connections(
  [#connection-with-icon("location-dot")[Ho Chi Minh City, Vietnam]],
  [#link("mailto:nguyenxuankha5371@gmail.com", icon: false, if-underline: false, if-color: false)[#connection-with-icon("envelope")[nguyenxuankha5371\@gmail.com]]],
  [#link("tel:+84-915-421-830", icon: false, if-underline: false, if-color: false)[#connection-with-icon("phone")[0915 421 830]]],
  [#link("https://kanenguyen.com/", icon: false, if-underline: false, if-color: false)[#connection-with-icon("link")[kanenguyen.com]]],
  [#link("https://linkedin.com/in/kha-nguyen-29732a209", icon: false, if-underline: false, if-color: false)[#connection-with-icon("linkedin")[kha-nguyen-29732a209]]],
  [#link("https://github.com/KaneNguyen03", icon: false, if-underline: false, if-color: false)[#connection-with-icon("github")[KaneNguyen03]]],
)


== Summary

AI-native Fullstack Engineer. I direct a team of coding agents: builder agents write the code, a separate Claude Opus agent reviews it, and the merge rule is that CI and that reviewer both pass. Before that, 3 years of production experience across teams in Vietnam, Singapore and Korea: an AP automation platform that processes 4M+ e-invoices a month at Bizzi, a real-time chat and video backend at Cigro, and a canvas annotation workspace at Axpara.

== Projects

#regular-entry(
  [
    #strong[#link("https://github.com/KaneNguyen03/moon-rabbit-tea-garden")[Moon Rabbit Tea Garden]]

    #summary[A cozy idle game for phones in Unity 6 and C\#, built by coding agents.]

    - One GitHub issue is one story and one pull request; a builder agent writes the change and hands over real command output

    - A separate Claude Opus agent reviews the diff on its own checkout and posts a verdict; since 28 Nov 2026 the project's merge rule, a process and not branch protection, is green CI plus an approved QA verdict

  ],
  [
  ],
)

#regular-entry(
  [
    #strong[#link("https://arcade.tropicalphim.com")[Neon Arcade]]

    #summary[A free game hub that runs in the browser, with online play in some of its games, written in Rust and compiled to WebAssembly on macroquad.]

  ],
  [
  ],
)

#regular-entry(
  [
    #strong[#link("https://github.com/not-fl3/macroquad/pull/1089")[macroquad fix]]

    #summary[Reported a bug where a font atlas that grows mid-frame deleted a texture still used by queued text, and wrote the fix, open for review upstream.]

  ],
  [
  ],
)

== Experience

#regular-entry(
  [
    #strong[Bizzi], Software Engineer (Fullstack)

    - B-eInvoice, an enterprise AP automation platform processing 4M+ e-invoices a month for Masan Consumer, Wincommerce, GS25 and KingFoodMart

    - Refactored the Report Service with database streaming and async chunked processing, cutting export time for 1M+ record datasets from 45 minutes to 5 (89\% faster, \~9× throughput)

    - Built the 3-Way Matching UI for invoice-PO-GR reconciliation, used daily by AP teams before payment approval

    - Owned the Processing and Validation Services: XML\/PDF invoice parsing and automated compliance validation rules

    - Architected a unified GraphQL schema layer and webhook endpoints for multi-client integrations

    - Designed the Admin Configuration Panel so non-engineering teams self-serve vendor settings and PO parsing rules

  ],
  [
    Ho Chi Minh City, Vietnam

    Nov 2025 – Nov 2026

    

    1 year 1 month

  ],
)

#regular-entry(
  [
    #strong[Cigro], Software Engineer (Fullstack)

    - Built a real-time chat and video backend with NestJS, WebSockets and the Sendbird SDK for EveryTalk, a P2P communication platform

    - Integrated Firebase for call signaling and handled React reconnection and call-state UI on the frontend

    - Delivered IAP payment flows end to end

  ],
  [
    Aug 2025 – Nov 2025

    

    4 months

  ],
)

#regular-entry(
  [
    #strong[FSoft], Frontend Engineering Intern

    - Developed enterprise frontend modules with React and React Query, contributing to component architecture and the data-fetching layer

  ],
  [
    Dec 2023 – June 2024

    

    7 months

  ],
)

#regular-entry(
  [
    #strong[Axpara], Frontend Engineer

    - Built an image annotation workspace in React 18 and HTML5 Canvas with sub-50ms interaction latency on high-resolution blueprints (Project Claritas)

    - Centralized annotation state with Redux Toolkit and gated admin features with client-side RBAC

    - 30\% increase in on-site engineer productivity by removing manual defect cataloging

  ],
  [
    Sept 2022 – Nov 2023

    

    1 year 3 months

  ],
)

== Education

#education-entry(
  [
    #strong[FSB], Engineering

    - In progress, expected Nov 2027

  ],
  [
    Apr 2026 – Nov 2027

  ],
  degree-column: [
    #strong[MSE]
  ],
)

#education-entry(
  [
    #strong[FPT University], Software Engineering

    - GPA 3.21\/4, Honors (Distinction)

  ],
  [
    Sept 2020 – June 2024

  ],
  degree-column: [
    #strong[BSE]
  ],
)

== Certifications

- #link("https://www.credly.com/badges/4169d8df-6e83-41ed-a9c4-9a5246bfc991/public_url")[AWS Certified Solutions Architect – Associate (SAA-C03)], Amazon Web Services, Nov 2026

== Skills

#strong[Languages:] TypeScript, JavaScript, C\#, Go, Rust

#strong[Frontend:] React, Next.js, React Query, Redux, Zustand, Tailwind CSS, Angular, HTML5 Canvas

#strong[Backend:] Node.js, NestJS, Express, Fastify, GraphQL, REST APIs, WebSockets, Microservices

#strong[Data:] PostgreSQL, MongoDB, MySQL, Redis

#strong[Cloud & DevOps:] AWS, Docker, Nginx, Grafana, Prometheus, Git

#strong[Games:] Unity 6, macroquad, WebAssembly

#strong[Architecture:] CQRS, Saga Pattern, Clean Architecture
