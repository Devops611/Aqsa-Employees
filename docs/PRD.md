# AL AQSA QATAR — Product Requirements Document (PRD)

**Document Version:** 1.0.0  
**Product Name:** AL AQSA QATAR Web & Recruitment Ecosystem  
**Target Market:** State of Qatar (Logistics, Delivery & Corporate Manpower Solutions)  
**Status:** Staging Preview / Production Gatekeeping  
**Author:** Engineering & Product Architecture Team  
**Last Updated:** November 2026  

---

## 1. Executive Summary & Vision

### 1.1 Business Background
AL AQSA QATAR is a premier delivery logistics and workforce solutions enterprise operating in the State of Qatar. The organization powers last-mile delivery services for major regional delivery operators (including **Snoonu**, **Talabat**, **Keeta**, and **Rafeeq**) and supplies corporate clients with vetted logistics workforce personnel, including motorcycle couriers and light vehicle delivery drivers.

### 1.2 Product Vision
The AL AQSA QATAR digital platform serves as the central corporate gateway and automated talent acquisition engine. Its core objectives are:
1. **Corporate Authority & Visibility:** Deliver an authoritative web presence for clients and partners across Qatar.
2. **High-Conversion Candidate Funnel:** Provide a mobile-first, multi-lingual, multi-step job application portal tailored to multi-national delivery drivers and riders.
3. **Enterprise ERP Isolation:** Seamlessly bridge public applicant intake with internal enterprise resource planning (ERP) systems while preserving strict fail-closed security and data privacy.

---

## 2. User Personas & Target Audience

| Persona | Role | Key Needs & Pain Points |
| :--- | :--- | :--- |
| **Applicant (Rider/Driver)** | Job seeker looking for delivery roles in Qatar | Needs simple mobile UI, localized languages (Arabic, Urdu, Bengali, Hindi, English), photo upload from phone camera, clear application tracking. |
| **Corporate Client** | Operations managers at delivery platforms (Snoonu, Talabat, etc.) | Needs fast fleet procurement, manpower request tracking, compliance and SLA assurances. |
| **HR / Recruiter** | Internal talent acquisition team | Needs automated duplicate checks, QID/visa pre-screening, interview scheduling, and export to ERP without manual data entry. |
| **Executive Management** | Company leadership and board members | Real-time visibility into hiring pipelines, client contracts, fleet readiness, and regulatory compliance. |

---

## 3. Scope of Release (v1.0.0 Staging vs. Phase 2 Production)

### 3.1 In-Scope for Current Staging Release (v1.0.0)
- Standalone responsive web architecture with zero external runtime dependencies.
- Multi-lingual shell supporting 5 languages: **English**, **العربية (Arabic)**, **বাংলা (Bengali)**, **اردو (Urdu)**, and **हिन्दी (Hindi)** with bidirectional RTL layout rendering for Arabic and Urdu.
- 4-step progressive recruitment application preview form (Personal Details, Residency & QID, Licence & Experience, Review).
- Dynamic conditional form logic (QID validation, Qatar driving licence verification, delivery experience metrics).
- Local search, dark/light theme switching, and client-side photo capture.
- Fail-closed API stubs (`/healthz`, `/api/v1/integration/status`, `/api/v1/*`) preventing unauthorized data exfiltration or false submission feedback.

### 3.2 Out-of-Scope (Phase 2 Production Gates)
- Live database persistence and real-time backend synchronization.
- SMS / WhatsApp OTP phone verification.
- Biometric verification and signed PDF receipt generation with dynamic QR codes.
- Full localization of body copywriting (content currently English-primary with localized navigation).
- End-to-end ERP bi-directional sync adapter.

---

## 4. Comprehensive Functional Requirements

### 4.1 Corporate Web Portal (AQW-001 to AQW-025)
- **AQW-001 (Homepage):** High-impact hero section, value propositions, client logos, service overview tiles, and quick CTA buttons.
- **AQW-002 (About Us):** Company profile, corporate mission & vision, management structure, and fleet capabilities.
- **AQW-003 (Our Services):** Dedicated modules for Motorcycle Delivery, Car Delivery, Manpower Solutions, and Fleet Support.
- **AQW-004 (Our Clients):** Showcase approved enterprise partnerships (Snoonu, Talabat, Keeta, Rafeeq).
- **AQW-005 to AQW-008 (Workforce & Fleet):** Detailed operational breakdowns for riders, drivers, and fleet management.
- **AQW-009 & AQW-010 (Careers & Vacancies):** Job vacancy category listing, requirements summary, and direct application redirection.
- **AQW-011 (Online Application):** Multi-step progressive form with client-side field validation.
- **AQW-012 (Application Tracking):** Public status lookup interface querying application status by reference code and phone number.
- **AQW-013 & AQW-014 (B2B Portals):** Corporate manpower request form and partner onboarding request workflow.
- **AQW-015 to AQW-018 (Media & Contact):** Photo gallery, announcements, interactive FAQ accordion, office location, and contact cards.
- **AQW-023 (Multilingual System):** Instant locale switcher without page reloads, retaining current route state.
- **AQW-025 (ERP API Integration Boundary):** Standardized REST contract specification for future ERP bridge.

### 4.2 Recruitment Engine & Application Funnel (REC-F01 to REC-F21)
- **REC-F01 (Position Preselection):** Auto-populate position via URL query parameters (`?position=motorcycle` or `?position=car`).
- **REC-F02 (Profile Photo Capture):** HTML5 file capture with instant client-side preview and memory-safe `revokeObjectURL` cleanup.
- **REC-F03 (Personal Information):** Full name, international phone with regex validation (`[+][1-9][0-9]{7,14}`), WhatsApp, nationality, current residence, and preferred language.
- **REC-F04 (Residency & Visa Workflow):** Dynamic branch based on status:
  - *Local Transfer:* Requires Qatar ID (Valid/Expired/Under Process), QID expiry date, Visa Type, and Transfer Readiness.
  - *New Visa Required:* Passport validity status.
  - *Family Residence:* Work authorization verification.
- **REC-F05 (Driving Licence Details):** Qatar Motorcycle, Qatar Car, Both, Foreign, or Under Process with dynamic expiry validation.
- **REC-F06 (Delivery Experience):** Years of delivery experience (0–60 years), previous operational countries, and previous delivery companies (Snoonu, Talabat, Keeta, Rafeeq, Outside Qatar).
- **REC-F07 (CV Attachment):** Local client-side file upload support for PDF and DOCX documents.
- **REC-F08 to REC-F16 (Production Integration Features):**
  - *REC-F09 (Mobile OTP):* Two-factor authentication via SMS/WhatsApp before final submission.
  - *REC-F10 (Deduplication):* Prevent duplicate active submissions per QID / Phone number within 90 days.
  - *REC-F15 & REC-F16 (PDF & QR):* Automated PDF application receipt generation with tamper-proof verification QR code.
- **REC-F17 (Referral Tracking):** Optional corporate or employee referral code attribution.
- **REC-F19 (Talent Pool Consent):** Candidate consent checkbox to store profile for future operational vacancies.

---

## 5. Non-Functional Requirements (NFR)

### 5.1 Security & Compliance
- **Content Security Policy (CSP):** Strict whitelist (`default-src 'self'; img-src 'self' blob:; style-src 'self'; script-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'`).
- **Anti-Clickjacking:** Enforce `X-Frame-Options: DENY`.
- **MIME Sniffing Prevention:** `X-Content-Type-Options: nosniff`.
- **Staging Indexing Protection:** Strict `X-Robots-Tag: noindex, nofollow` and `robots.txt` disallow rule.
- **Data Privacy:** Full adherence to Qatar Law No. 13 of 2016 concerning Personal Data Privacy Protection. Zero PII retention on client browsers without explicit encryption.

### 5.2 Performance & Reliability
- **Zero Third-Party Dependency:** Web assets bundle vanilla JavaScript and modular CSS with zero external CDN dependencies.
- **First Contentful Paint (FCP):** < 0.8 seconds on standard 4G mobile connections.
- **Zero Layout Shift (CLS):** < 0.05 across mobile and desktop viewports.
- **High Availability Target:** 99.9% uptime with automated health-check monitoring via `/healthz`.

---

## 6. Release Gates & Production Blockers

Before v1.0.0 is promoted from Staging to Production, the following criteria must be satisfied:
1. **Legal & Branding:** Replacement of temporary monogram with official Ministry-registered trademarks and approved bilingual legal copy.
2. **Translation Completion:** 100% Arabic and regional language translations for all submenus, FAQ answers, and service descriptions.
3. **ERP Live Bridge:** Deployment of the secure ERP adapter supporting transactional queues, OTP validation, and resume blob storage.
4. **End-to-End Testing:** Completion of the full 80-scenario regression test matrix and final sign-off by the AQSA Executive Board.
