# KUsphere — Project Overview

> **Document Status:** Master Project Overview (Aligned with Official Semester Proposal)  
> **Primary Sources:** `docs/DoCSE Semester Proposal Template.docx` (Official KUsphere Semester Proposal, Submission Date: 19th November 2026), `README.md`, `.agent/rules/kusphere.md`, and `.gitignore`.  
> **Note:** Undecided or unspecified implementation details are marked **TBD**.

---

## 1. Project Introduction

**KUsphere** is a **Campus Management and Student Community Platform** built specifically for the **Kathmandu University (KU)** community (Central Campus, Dhulikhel).

### Academic & Team Metadata
- **Institution:** Kathmandu University, Department of Computer Science and Engineering (DoCSE), Dhulikhel, Kavre
- **Course / Code:** AISP 312 *(2nd Year / 2nd Semester in BIT)*
- **Project Team:** Sneha Puri (`039167-25`), Subidhi Shrestha (`039170-25`), Brij Mohan Gupta, Sujan Ghimire
- **Submitted To:** Saugat Singh, Department of Computer Science and Engineering
- **Proposal Submission Date:** 19th November 2026

### Repository Structure
| Path | Purpose | Current State |
| :--- | :--- | :--- |
| `mobile/` | Flutter mobile application | Directory created (coding not started) |
| `backend/` | Python FastAPI server | Directory created (coding not started) |
| `docs/` | Project documentation (`DoCSE Semester Proposal Template.docx`) | Active |
| `pictures/` | Reference images and visual assets | Directory created |
| `.agent/rules/kusphere.md` | Shared team development rules | Active |
| `README.md` | Repository summary | Active |
| `.gitignore` | Ignore rules for Python, Flutter, IDE, OS, and `.env` files | Active |

### Scope and Limitations (First Release)
- **Target Campus:** Enrolled students (and faculty members) of Kathmandu University Central Campus, Dhulikhel; verification is calibrated for the standard physical KU student identity card.
- **Platform Scope (Android Evaluation):** While Flutter produces a cross-platform codebase, testing and evaluation will target **Android** (`Android 8.0 / API 26+` with a rear camera) due to Apple Developer Program license requirements.
- **No Payment Gateway:** Marketplace transactions are agreed directly between students (cash or direct transfer) to avoid payment-provider compliance overhead within a one-semester scope.
- **OCR Boundary:** If an ID card is damaged, unclear, or partially covered, automated verification fails gracefully and prompts the student to retake the photo.
- **Notices as Channel Posts:** Clubs and departments publish announcements as posts inside their channels; a separate automated push-notification service is deferred beyond the first release.

---

## 2. Problem Statement

Kathmandu University currently has no dedicated, verified campus-specific social and community platform. Students are fragmented across several disconnected channels:
- **Official KU Website (`ku.edu.np`):** One-way static publishing channel where students must visit deliberately and cannot ask questions or hold discussions, causing event notices and schedule updates to be missed.
- **Third-Party Social Platforms (Reddit `r/KathmanduUniversity`, multiple Facebook groups/pages, Discord):** Open or invitation-based channels (ranging from hundreds of members up to ~30,000) with **no verification** that members are actual KU students, **no department-wise organization**, frequent spam/unrelated advertising, and buried buying/selling posts (such as room transfers and furniture sales).
- **Unofficial Confession Pages (e.g., `KU Confesses`):** Confessions are collected via direct messages or external web forms and curated manually by anonymous page administrators, lacking automated moderation and transparent data handling.

KUsphere addresses this gap by consolidating verified campus communication, department/club discussions, moderated anonymous confessions, a campus marketplace, and real-time private messaging into one verified KU-only platform.

---

## 3. Project Objectives

Per the official semester proposal, the objectives of KUsphere are:
1. **Automated Campus-Gated Verification:** Implement automated, on-device student ID verification using Google ML Kit OCR and a Python matching service so that only genuine KU students gain access.
2. **Unified Campus Community Platform:** Develop a unified mobile application combining a visual media feed, department and club discussion channels with nested threads and voting, and real-time direct messaging.
3. **Moderated Anonymous Expression:** Develop an anonymous confession board protected by NLP-based profanity/toxicity filtering and community reporting.
4. **In-App Campus Marketplace:** Build a campus marketplace for textbooks, equipment, and hostel items featuring an in-app **Chat with Seller** option.

### Expected Outcomes
- A working Android application (`.apk`) tested on physical devices.
- Automated onboarding granting a Verified Student badge on ID match (with on-device OCR completing within ~2 seconds) and immediate retry feedback on mismatch/illegible cards.
- Department and club channels with upvote/downvote ranking and multi-level nested comments.
- An anonymous confession board filtering profanity/hate speech and auto-hiding posts at 5 or more reports.
- A marketplace and real-time messaging module enabling private negotiation between students.
- Complete project documentation, including the Software Requirements Specification (SRS) and final report.

---

## 4. Target Users

### First-Release Focus & System Actors
The first release concentrates on **verified KU students** (and supports faculty/department communication), modeled around four primary system actors:

| Actor | Capabilities / Responsibilities |
| :--- | :--- |
| **Unverified Student** | Registers with a KU campus email (`@ku.edu.np` or `@student.ku.edu.np`) and scans physical KU student ID card. |
| **Verified Student** | Logs in, publishes visual feed posts, participates in department/club threads, posts/votes/reports confessions, browses and lists marketplace items, chats with sellers, sends direct messages, follows peers, and searches. |
| **Verification Engine** | Executes ID matching (comparing OCR output with registration inputs) and NLP-based confession moderation. |
| **System Administrator** | Reviews analytics, inspects flagged confessions (5+ reports), and bans toxic accounts. |

### Long-Term Ecosystem Stakeholders
- **KU Students & Freshers:** Academics, marketplace, confessions, networking, department guidance, hostels, and used materials.
- **Clubs & Societies:** Dedicated channels for workshops, hackathons, fixtures, and volunteers.
- **Departments & Faculty:** Syllabus, assignment, and seminar notices without relying on forwarded chat messages.
- **University Administration:** Circulars, exam schedules, and holiday announcements.
- **Local Community & Landlords (Dhulikhel / Banepa) & Alumni:** Tenant listings / item handovers and career mentoring / staying connected (long-term stakeholder groups beyond initial student release).

---

## 5. Approved Features and Modules

The proposal defines seven functional modules:

1. **Authentication and Automated ID Verification**
   - Registration restricted to campus emails (`@ku.edu.np` or `@student.ku.edu.np`) with name, roll number, and department.
   - Physical KU ID card photo capture; on-device Google ML Kit OCR extracts name, roll number, and department.
   - Backend Python matching normalizes text (case, spacing, punctuation); roll number and department must match, and name must meet a tuned similarity threshold (exact threshold: **TBD**).
   - Grants the **Verified Student** badge immediately upon match, or prompts a clearer photo on mismatch/unreadable ID.
2. **Visual Media Feed**
   - Image posts with captions and hashtags, author department badge, likes, comments, bookmarks, sharing, and peer suggestions.
3. **Communities (Department & Club Channels)**
   - Dedicated `/k/` department and club channels, upvote and downvote ranking, **Hot**, **New**, and **Top** sorting, and multi-level nested threaded comments.
4. **Anonymous Confessions**
   - Anonymous posting with a randomly generated alias and avatar (e.g., `DhulikhelOwl#402`).
   - Upvoting/downvoting, pre-publish NLP profanity/hate-speech filtering, community reporting, and automatic hiding when `report_count >= 5`.
5. **Campus Marketplace**
   - Item listings with title, description, price in **NPR**, category, condition, multiple images, and `Available` / `Sold` status (`is_sold`).
   - Category and condition filters, **Mark as Sold**, and **Chat with Seller** button (no online payment gateway).
6. **Social Graph, Messaging & Universal Search**
   - Follow and unfollow peers.
   - Real-time 1-to-1 chat over WebSockets supporting text, photo sharing, and read receipts.
   - Universal search across platform content.
7. **User Profile**
   - Bio, department and batch, verified badge, follower/following counts, photo grid, and activity tabs.

---

## 6. Technology Stack

Aligned with `docs/DoCSE Semester Proposal Template.docx` (Table 4.1 & Sections 4.1.1–4.1.2) and `.agent/rules/kusphere.md`:

| Layer | Technology / Tool | Language / Standard | Role in KUsphere | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Mobile Client** | Flutter SDK | Dart 3.x | Cross-platform UI, animations, camera access | Confirmed |
| **Frontend Architecture** | Feature-First Clean Architecture | Dart | Modular feature organization (`.agent/rules/kusphere.md`) | Confirmed |
| **State Management** | Riverpod | Dart | Reactive state management (mandated by `.agent/rules/kusphere.md`; proposal noted Riverpod or BLoC) | Confirmed |
| **Local Storage & Cache** | Hive & `cached_network_image` | Dart | Local caching and network image caching | Confirmed |
| **On-Device Vision (OCR)** | Google ML Kit Text Recognition v2 | Dart bindings | On-device OCR of KU student ID cards (~2s target) | Confirmed |
| **Backend API** | FastAPI | Python 3.10+ | Asynchronous REST services, business logic | Confirmed |
| **Real-Time Engine** | WebSockets (RFC 6455) | Python (FastAPI) | Real-time 1-to-1 chat, read receipts, live vote/comment counts | Confirmed |
| **NLP Moderation & Recs** | NLTK & Regular Expressions | Python | Confession profanity/toxicity filtering and recommendation scripts | Confirmed |
| **Auth & Password Security** | JWT (RFC 7519) & `bcrypt` | Python | Stateless JWT authentication with refresh; salted password hashing | Confirmed |
| **Database & ORM** | PostgreSQL + SQLAlchemy ORM | SQL / Python | Relational persistence with foreign-key integrity | Confirmed |
| **Media Storage** | Cloudinary or AWS S3 | REST API | Storage of post, marketplace, ID card, and profile images (final provider choice: **TBD**) | Pending choice |
| **Tooling & Testing** | Git, GitHub, Android Studio / VS Code, Postman | — | Version control, development, API testing, physical Android (`API 26+`) testing | Confirmed |
| **Exact Package Versions & Hosting** | — | — | Pinned dependency versions and cloud hosting provider | **TBD** |

### Minimum Hardware Configuration (Development & Testing)
- **Development Computer:** Quad-core 64-bit processor (Intel Core i5 or equivalent), 8 GB RAM (16 GB recommended with emulator), 20 GB free SSD storage; Windows 10/11, Linux, or macOS.
- **Test Device:** Android 8.0 (API 26) or higher with a rear camera for ID card scanning.
- **Network:** Stable internet connection for backend API, cloud media storage, and real-time messaging.

---

## 7. System Architecture

KUsphere follows a **Three-Layer Architecture** while maintaining strict separation between frontend (`mobile/`) and backend (`backend/`) per `.agent/rules/kusphere.md`:

1. **Client Layer (`mobile/` — Flutter & Dart):**
   - Presentation UI, Riverpod state management, Hive local cache, `cached_network_image`, and on-device Google ML Kit OCR (raw ID card recognition runs locally on the phone).
2. **Application Layer (`backend/` — Python & FastAPI):**
   - Stateless REST API routers (JSON) for auth, feed, threads, marketplace, profiles, and search.
   - WebSocket Manager for real-time chat and live counters.
   - Dedicated domain services: **ID Match & Verification Service**, **NLP Moderation Engine**, and **Peer Recommendation Service**.
   - Horizontally scalable via stateless JWT authentication.
3. **Data & Storage Layer:**
   - **PostgreSQL** accessed asynchronously/relationally through **SQLAlchemy ORM**.
   - **Cloud Object Storage** (Cloudinary or AWS S3 — provider selection **TBD**) for user media.

### Secrets & Environment Rules (`.agent/rules/kusphere.md`)
- Never hardcode API keys, database credentials, JWT secrets, or passwords.
- Store all secrets in environment variables.
- Never commit `.env` or `.env.*` files (enforced by `.gitignore`).
- **Production Deployment Topology & Architecture Diagrams (`pictures/`):** **TBD**

---

## 8. Flutter Frontend Architecture (`mobile/`)

Per `.agent/rules/kusphere.md` and the proposal:
- **Framework:** Flutter SDK (Dart 3.x)
- **Architectural Pattern:** Feature-First Clean Architecture (separating presentation, domain, and data layers per feature module)
- **State Management:** Riverpod
- **On-Device / Local Packages:** Google ML Kit text recognition v2, Hive, `cached_network_image`
- **Coding Rules:** Write clean, reusable code and use meaningful variable names; keep frontend decoupled from backend internals.
- **Concrete Feature Directory Layout, Routing Package & HTTP/WS Client Libraries:** **TBD**

---

## 9. FastAPI Backend Architecture (`backend/`)

Per `.agent/rules/kusphere.md` and the proposal:
- **Framework:** Python 3.10+ with FastAPI (asynchronous, non-blocking I/O)
- **ORM:** SQLAlchemy ORM
- **Core Services:**
  - REST API routers (auth, feed, threads, marketplace, confessions, profile, search)
  - WebSocket manager (`chat_rooms` / `messages` & live counters)
  - ID matching & verification service
  - NLP confession moderation engine (NLTK + regex)
  - Peer recommendation service
- **Security:** JWT authentication with refresh tokens, `bcrypt` password hashing, campus email domain enforcement.
- **Concrete Package Structure, Migration Tooling (e.g., Alembic) & Dependency File Format:** **TBD**

---

## 10. PostgreSQL Database Design

Per Proposal Section 3.5 and Appendix A (**Table A.1: Database entities and attributes**), the PostgreSQL database accessed via SQLAlchemy consists of **10 entities**:

| Entity | Attributes (PK = Primary Key, FK = Foreign Key) | Notes |
| :--- | :--- | :--- |
| `users` | `uid (PK)`, `full_name`, `email`, `department`, `batch`, `id_card_url`, `is_verified`, `bio`, `profile_pic_url`, `followers_count`, `following_count`, `created_at` | Core verified/unverified student profile |
| `posts` | `post_id (PK)`, `author_id (FK)`, `caption`, `media_urls[]`, `likes_count`, `comments_count`, `created_at` | Visual feed posts |
| `post_comments` | `comment_id (PK)`, `post_id (FK)`, `author_id (FK)`, `text`, `created_at` | Comments on visual feed posts |
| `threads` | `thread_id (PK)`, `channel_id`, `author_id (FK)`, `title`, `body`, `upvotes`, `downvotes`, `comments_count`, `created_at` | Department & club channel discussions |
| `thread_comments` | `comment_id (PK)`, `thread_id (FK)`, `parent_comment_id (nullable FK)`, `author_id (FK)`, `text`, `upvotes`, `created_at` | Supports arbitrary-depth nested replies |
| `confessions` | `confession_id (PK)`, `anonymous_handle`, `avatar_id`, `content`, `upvotes`, `report_count`, `is_hidden`, `created_at` | **No FK to `users`** so posts cannot be traced to authors |
| `marketplace_items` | `item_id (PK)`, `seller_id (FK)`, `title`, `description`, `price_npr`, `category`, `condition`, `images[]`, `is_sold`, `created_at` | Campus buy/sell listings in NPR |
| `chat_rooms` | `chat_id (PK)`, `user1_id (FK)`, `user2_id (FK)`, `last_message`, `last_updated` | 1-to-1 conversation rooms |
| `messages` | `message_id (PK)`, `chat_id (FK)`, `sender_id (FK)`, `text`, `media_url`, `timestamp`, `is_read` | Chat messages with media & read receipts |
| `follows` | `id (PK)`, `follower_id (FK)`, `following_id (FK)`, `created_at` | Peer social graph |

### Indexing & Undecided Schema Details
- **Planned Indexes:** Database indexes on `department` and `timestamp` (`created_at`) for query scalability.
- **Exact SQL Data Types, Constraints, Cascade Policies, Password Hash Storage Column, and Channel Metadata Storage (`channel_id`):** **TBD** *(Note: Table A.1 does not list a separate `channels` table or `password_hash` column explicitly; exact SQL column definitions will be finalized during Week 1 schema design).*

---

## 11. API Communication

- **REST API (HTTP/JSON):** Handles authentication, ID verification matching, visual feed, department/club threads, confessions, marketplace listings, profiles, and universal search.
- **WebSockets (RFC 6455):** Handles real-time 1-to-1 direct messaging, read receipts, and live vote/comment counts.
- **Base URLs, Versioning, Exact Endpoint Routes, Request/Response DTOs, Pagination & Error Envelope:** **TBD**

---

## 12. Authentication, Verification, and Moderation

- **Campus Access Gate:** Restricted to `@ku.edu.np` and `@student.ku.edu.np` email addresses, paired with physical KU ID card OCR matching.
- **Stateless Auth & Password Security:** JWT access tokens with token refresh; passwords hashed using `bcrypt`.
- **Two-Stage Confession Moderation:**
  1. *Pre-publish:* Python NLP filter (NLTK + regular expressions) rejects submissions containing profanity or hate speech and notifies the user.
  2. *Post-publish:* Community users can upvote, downvote, or report confessions. Reaching **5 or more reports** automatically sets `is_hidden = true` and flags the confession for System Administrator review.
- **Secrets Management:** Enforced via environment variables; `.env` files are never committed.
- **JWT Expiry Durations, Name Similarity Threshold (`ID matching`), and Admin RBAC Endpoint Specifications:** **TBD**

---

## 13. GitHub Team Workflow

Per `README.md` and `.agent/rules/kusphere.md`:
- **Platform:** GitHub for version control and team collaboration.
- **Mandatory Git Rules:**
  - **Never work directly on `main`.**
  - Create dedicated **feature branches** for every feature or change.
  - Merge all changes into target branches via **Pull Requests (PRs)**.
- **Branch Naming Conventions, PR Review Quorum & CI/CD Workflows:** **TBD**

---

## 14. Development Roadmap

Per Proposal Chapter 3 (Section 3.1) and Chapter 5 (**Table 5.1: Weekly activities and deliverables**), KUsphere follows an **Agile (Scrum-based)** methodology across a **9-week semester schedule**, delivering one functional module per week and testing each increment on physical Android devices:

| Week | Planned Activities | Key Deliverable |
| :--- | :--- | :--- |
| **Week 1** | Set up Flutter and FastAPI projects, create the PostgreSQL schema, define design tokens | Project skeleton and database |
| **Week 2** | Campus email check, ML Kit OCR integration, ID matching service | Verified onboarding |
| **Week 3** | Bottom navigation, post creation with image compression, feed cards, likes and comments | Visual media feed |
| **Week 4** | Follow system, suggested peers, profile with photo grid *(**Mid-term review**)* | Social graph and profile |
| **Week 5** | Department and club channels, voting, nested comments | Communities module |
| **Week 6** | Anonymous posting, alias generator, NLP filter, reporting and auto-hide | Confession board |
| **Week 7** | Listings, category and condition filters, Mark as Sold, Chat with Seller | Marketplace |
| **Week 8** | WebSocket chat, media sharing, read receipts, universal search | Messaging and search |
| **Week 9** | Integration testing on devices, release APK, SRS, final report and viva preparation | Final build and report |

- **Exact Calendar Dates & Per-Developer Sprint Ownership:** **TBD**
