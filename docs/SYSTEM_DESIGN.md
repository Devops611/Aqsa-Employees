# AL AQSA QATAR — System Design Document (SDD)

**Document Version:** 1.0.0  
**Target Platform:** AL AQSA QATAR Web & Enterprise Logistics Ecosystem  
**Architecture Type:** Multi-tier Distributed Architecture with Secure Integration Boundary  
**Status:** Approved for Staging / Implementation Blueprint  
**Last Updated:** November 2026  

---

## 1. System Architecture Overview

The AL AQSA QATAR digital infrastructure is structured as a decoupled multi-tier architecture designed for high security, horizontal scalability, and zero external dependency risk.

```mermaid
flowchart TD
    subgraph ClientLayer["Client Layer (Browsers & Devices)"]
        Browser["Desktop & Mobile Web (SPA)<br/>HTML5 / CSS3 / Vanilla JS"]
        MobileApp["Capacitor 7 Native Apps<br/>Delivery Rider & Management"]
    end

    subgraph EdgeLayer["Edge / Web Serving Gateway (Port 3000)"]
        NodeServer["Node.js Native HTTP Engine (v24)<br/>server.mjs"]
        SecurityHeaders["Security & CSP Filter<br/>X-Robots, DENY, nosniff"]
        StaticAssets["Static Asset Router<br/>app.js, style.css, hero.svg"]
    end

    subgraph SecurityBoundary["Integration Boundary & Adapter"]
        Adapter["Secure ERP Integration Bridge<br/>/api/v1/* (Staging: Fail-Closed 503)"]
        AuthService["SMS/WhatsApp OTP Provider<br/>(Future Production Gateway)"]
    end

    subgraph ERPLayer["Core ERP Backend & Storage"]
        FastAPI["Python 3.11 FastAPI REST & WS<br/>AsyncPG & SQLAlchemy 2.0"]
        Postgres[(PostgreSQL 16 Enterprise DB<br/>Multi-tenant Partitioning)]
        RedisStore[(Redis Cache & Session Queue)]
        S3Storage[(Encrypted Document Vault<br/>Resumes, QID Scans, Photos)]
    end

    Browser -->|HTTP/HTTPS| NodeServer
    MobileApp -->|Capacitor Bridge| NodeServer
    NodeServer --> SecurityHeaders
    SecurityHeaders --> StaticAssets
    NodeServer -->|Internal Proxy| Adapter
    Adapter -.->|Encrypted mTLS| FastAPI
    Adapter -.-> AuthService
    FastAPI --> Postgres
    FastAPI --> RedisStore
    FastAPI --> S3Storage
```

---

## 2. Component & Subsystem Design

### 2.1 Web Presentation Engine (`server.mjs` + `public/`)
- **Server Core:** Built entirely on Node.js core modules (`node:http`, `node:fs/promises`, `node:url`). Runs without third-party npm packages, eliminating supply-chain vulnerabilities.
- **Client Execution:** Single-page reactive application (`public/app.js`) utilizing standard Web APIs (DOM, `fetch`, `URL.createObjectURL`, `localStorage`).
- **Dynamic Content Injection:** The server dynamically injects locale-specific metadata (`lang="ar" dir="rtl"`) on the initial HTML request before browser rendering, avoiding layout flash.

### 2.2 Security Boundary & Fail-Closed Logic
To safeguard corporate systems during staging, the application enforces a strict **fail-closed integration boundary**:
- `/healthz`: Exposes live operational readiness without disclosing internal system states.
- `/api/v1/integration/status`: Returns `{ "connected": false, "submissionEnabled": false }` to signal inactive synchronization.
- `/api/*`: Explicitly rejects incoming requests with `503 Service Unavailable` or `405 Method Not Allowed`, ensuring no partial, unvalidated data reaches production queues.

---

## 3. End-to-End Sequence Workflows

### 3.1 Candidate Recruitment Submission (Target Production Flow)

```mermaid
sequenceDiagram
    autonumber
    actor Applicant as Candidate (Browser/Mobile)
    participant WebServer as Node.js Web Gateway
    participant Adapter as ERP Secure Bridge
    participant OTP as SMS / WhatsApp Gateway
    participant ERP as Enterprise ERP Engine
    participant DB as PostgreSQL 16 DB

    Applicant->>WebServer: Step 1-3: Fill details, photo, residency & experience
    Applicant->>WebServer: Step 4: Request Mobile OTP Verification
    WebServer->>Adapter: POST /api/v1/auth/otp/request
    Adapter->>OTP: Dispatch 6-digit OTP code to phone
    OTP-->>Applicant: SMS with verification code
    Applicant->>WebServer: Submit form with OTP code
    WebServer->>Adapter: POST /api/v1/applications (Payload + OTP)
    Adapter->>Adapter: Validate OTP & Deduplicate QID/Phone
    alt Verification Successful
        Adapter->>ERP: Ingest validated candidate record
        ERP->>DB: INSERT into candidates & applications
        ERP-->>Adapter: Return Application Ref & Timestamp
        Adapter-->>WebServer: HTTP 201 Created (Ref: AQ-2026-XXXX)
        WebServer-->>Applicant: Display Success Screen & Downloadable PDF Receipt
    else Verification Failed
        Adapter-->>WebServer: HTTP 400 Invalid OTP / Duplicate Application
        WebServer-->>Applicant: Display friendly error message
    end
```

### 3.2 Corporate Manpower Request Workflow

```mermaid
sequenceDiagram
    autonumber
    actor Client as Corporate Client (Snoonu/Talabat)
    participant WebServer as Node.js Web Gateway
    participant Adapter as ERP Secure Bridge
    participant ERP as Enterprise ERP Engine
    participant Sales as Sales & Operations Desk

    Client->>WebServer: POST /en/business/request-manpower (Fleet Requirements)
    WebServer->>Adapter: POST /api/v1/business/inquiries
    Adapter->>ERP: Record Corporate Inquiry
    ERP->>Sales: Notify Operations Team (Lead Dashboard)
    ERP-->>WebServer: Acknowledgment Token
    WebServer-->>Client: Display Confirmation with Tracking ID
```

---

## 4. Data Models & Entity Relationships

The core database operates on PostgreSQL 16 with strong relational constraints and multi-tenant partitioning.

```mermaid
erDiagram
    CANDIDATE ||--o{ APPLICATION : submits
    APPLICATION ||--o{ DOCUMENT : contains
    APPLICATION ||--o{ VERIFICATION_LOG : tracks
    CORPORATE_CLIENT ||--o{ MANPOWER_REQUEST : files

    CANDIDATE {
        uuid id PK
        string full_name
        string mobile_phone UK
        string whatsapp_phone
        string email
        string nationality
        string current_country
        string current_city
        string preferred_language
        timestamp created_at
    }

    APPLICATION {
        uuid id PK
        uuid candidate_id FK
        string application_number UK
        string position_category
        string residency_status
        string qid_number
        date qid_expiry
        string driving_licence_type
        date licence_expiry
        int experience_years
        string application_status
        boolean talent_pool_consent
        timestamp submitted_at
    }

    DOCUMENT {
        uuid id PK
        uuid application_id FK
        string document_type
        string file_path_vault
        string mime_type
        int file_size_bytes
        timestamp uploaded_at
    }

    VERIFICATION_LOG {
        uuid id PK
        uuid application_id FK
        string verification_channel
        string otp_hash
        boolean is_verified
        timestamp verified_at
    }

    CORPORATE_CLIENT {
        uuid id PK
        string company_name
        string commercial_registration_no
        string contact_person
        string contact_email
        string contact_phone
    }

    MANPOWER_REQUEST {
        uuid id PK
        uuid client_id FK
        string role_required
        int quantity_requested
        string deployment_urgency
        string status
        timestamp requested_at
    }
```

---

## 5. Security & Privacy Architecture

### 5.1 Defense-in-Depth Implementation
1. **HTTP Security Headers:**
   - `Content-Security-Policy`: Strictly disallows unauthorized inline scripts, styles, and remote iframe embedding.
   - `X-Frame-Options: DENY`: Blocks clickjacking attacks.
   - `X-Content-Type-Options: nosniff`: Prevents MIME-confusion exploits.
2. **Data Minimization & Memory Safety:**
   - Client-side image previews allocate temporary object URLs revoked immediately via `URL.revokeObjectURL(blob)` upon form reset or submission.
   - No sensitive personally identifiable information (PII) is cached in persistent unencrypted browser storage.
3. **Fail-Closed API Gateway:**
   - Production database credentials and ERP connection strings are never exposed to public frontend code. All internal communications occur via authenticated private network proxies.

---

## 6. Deployment & Infrastructure Architecture

### 6.1 Containerized Deployment (`Dockerfile` & `compose.yaml`)
- **Base Image:** Minimal `node:22-bookworm-slim` for lightweight footprint and minimal attack surface.
- **Privilege Dropping:** Runs strictly under unprivileged user `node:node`.
- **Hardening Flags:**
  - `read_only: true` container root filesystem.
  - `cap_drop: [ALL]` to drop all Linux kernel capabilities.
  - `security_opt: [no-new-privileges:true]`.
- **Health Monitoring:** Built-in `HEALTHCHECK` pinging `/healthz` every 30 seconds.

### 6.2 Reverse Proxy & TLS Termination
```text
[Internet / HTTPS 443] 
       │
   [NGINX / Cloudflare TLS Reverse Proxy]
       │
[Local Loopback 127.0.0.1:3000] ──> [Node.js Container / PM2 Service]
```
- Real IP preservation via `X-Forwarded-For` and `X-Real-IP`.
- Automatic gzip/brotli static compression.
- Dedicated rate-limiting zones for `/api/` submission endpoints.
