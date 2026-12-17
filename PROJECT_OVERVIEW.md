# KUsphere — Master Project Proposal & Technical Specification

---

## 1. Project Identification
* **Project Title:** KUsphere
* **Academic Level:** 4th Semester Engineering Project (B.E. Computer Engineering / B.Sc. CSIT)
* **Target Institution:** Kathmandu University (KU), Central Campus, Dhulikhel
* **Core Concept:** A hyper-local, unified campus ecosystem blending **Instagram’s visual media feed**, **Reddit’s threaded department discussions**, **an anonymous confession board**, a **peer-to-peer campus marketplace**, and **real-time direct messaging**—secured by **instant, automated student ID card verification** and **NLP-powered content moderation**.

---

## 2. Background & Problem Statement

### 2.1 Context & Background
University students at Kathmandu University actively seek digital spaces to share academic resources, query department-specific information, buy and sell hostel/academic gear, and socialize. However, in the absence of a unified, university-tailored digital platform, the student body has fragmented across various third-party public platforms (Facebook groups, Discord servers, Reddit forums, and unofficial web forms).

### 2.2 Real-World Evidence & Observed Issues
A survey of current student-driven digital channels reveals critical operational shortcomings:

1. **Information Loss & Cluttered Notice Distribution (`r/KathmanduUniversity` & Facebook Groups):**
   * Students constantly query basic campus activities (*e.g., "Sports week??", "B.Econ class timings?"*) on public forums because official website portals are static, non-interactive, and easily overlooked.
2. **Insecure & Unregulated Anonymous Forums (`KU Confesses` Page):**
   * The popular student confession page (with over 17,000 followers) operates via unencrypted third-party forms (Weebly) administered by anonymous individuals, posing severe data privacy and harassment risks.
3. **Chaotic Secondhand Trading & Hostel Hunting (`HamroNiwas` & Open Groups):**
   * Students frequently post to buy/sell furniture, draughting equipment, textbooks, or transfer hostel rooms. In open groups, these posts are buried under irrelevant commercial advertisements.
4. **Lack of Identity Verification & Political/Spam Infiltration (`KUSG` & Public Groups):**
   * Groups with up to 30,000 members lack campus verification. Consequently, external users infiltrate forums with external commercial spam and political campaign content entirely unrelated to university life.

### 2.3 Proposed Solution
**KUsphere** eliminates this fragmentation by introducing a closed-loop, verified mobile ecosystem exclusively for Kathmandu University students and administration. Built with **Flutter (Dart)** and a **Python (FastAPI)** backend, it organizes student activities into distinct visual, academic, commercial, and social modules with automated student verification.

---

## 3. Project Objectives

### 3.1 General Objective
To design, develop, and evaluate a secure, closed-loop mobile application (*KUsphere*) that centralizes campus communication, departmental academic discourse, student peer-to-peer commerce, and anonymous community expression for Kathmandu University.

### 3.2 Specific Objectives
1. **Automated On-Device Identity Verification:** To build an on-device OCR pipeline using Google ML Kit to extract and validate student ID card data against entered registration credentials for instant, zero-wait access approval.
2. **Visual Media & Departmental Feed:** To develop an Instagram-style multimedia feed featuring author department badges, like animations, comments, and peer recommendations.
3. **Departmental Academic Discourse:** To implement department-segregated discussion channels (`/k/docse`, `/k/kusoa`, etc.) with recursive nested threaded comments and an upvote/downvote ranking mechanism.
4. **Moderated Anonymous Confessions:** To develop an anonymous expression board utilizing dynamic randomized personas and an automated Python NLP profanity/toxicity classifier to prevent cyberbullying.
5. **Campus Peer-to-Peer Marketplace:** To construct an in-app classifieds marketplace for textbooks, engineering tools, and hostel utilities with integrated "Chat with Seller" functionality.
6. **Real-Time Communication:** To establish an asynchronous 1-on-1 private messaging module utilizing Python WebSockets for instant message delivery and read receipts.

---

## 4. Stakeholder Analysis

| Stakeholder Group | Primary Needs & Use Cases | Value Delivered by KUsphere |
| :--- | :--- | :--- |
| **KU Students (UG & Grad)** | Academic discussions, event updates, buying/selling supplies, anonymous confessions, networking. | Centralized, spam-free, verified student community. |
| **Freshers & New Entrants** | Department guidance, syllabus advice, finding nearby hostels and secondhand materials. | Direct connection to verified department seniors. |
| **University Clubs & Societies**<br>*(KUCC, Robotics, Rotaract, etc.)* | Broadcasting workshops, hackathons, sports fixtures, and call-for-volunteers. | Dedicated club channels (`/k/kucc`) and direct push notifications to the student body. |
| **Academic Departments & Faculty** | Disseminating syllabus updates, assignment notices, and seminar announcements. | Department-targeted reach without reliant WhatsApp chains. |
| **University Administration** | Pushing urgent institutional circulars, exam schedules, and holiday announcements. | Authoritative announcements guaranteed to reach verified students. |
| **Local Community & Landlords** | Finding student tenants for hostel rooms around Dhulikhel/Banepa. | Clean, student-to-student room and furniture handover. |
| **Alumni Network** | Sharing career opportunities, mentoring juniors, staying connected. | Verified institutional bridge between graduates and students. |

---

## 5. Existing Systems vs. Proposed System

| Feature / Metric | Official KU Web Portal | Facebook Groups | Reddit (`r/KU`) | Discord Servers | **KUsphere (Proposed)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Automated ID Verification** | ❌ None | ❌ None | ❌ None | ❌ None | **✅ Instant On-Device OCR** |
| **Domain-Gated Access** | ❌ Public | ❌ Open/Invite | ❌ Public | ❌ Public link | **✅ Verified `@ku.edu.np`** |
| **Department Categorization** | ❌ Cluttered | ❌ Chaotic | ❌ Flat feed | Partial (Roles) | **✅ Dedicated `/k/dept` Channels** |
| **Spam / Politics Filter** | ❌ Irrelevant | ❌ Frequent spam | Partial (Mods) | Partial | **✅ Closed Campus Loop** |
| **Dedicated Marketplace** | ❌ None | ❌ Unstructured | ❌ None | ❌ None | **✅ Categorized In-App Market** |
| **Anonymous Confessions** | ❌ None | ⚠️ Insecure Weebly | Partial | ❌ None | **✅ NLP Auto-Moderated Board** |
| **Event Push Notifications** | ❌ Static Web | ❌ Algorithm-buried | ❌ None | ⚠️ Ping overload | **✅ Targeted Instant Alerts** |

---

## 6. Scope & Limitations

### 6.1 Project Scope
* **Target Audience:** All enrolled students and faculty members of Kathmandu University Central Campus, Dhulikhel.
* **Target Operating System:** Android (compiled natively using Flutter SDK for deployment via APK).
* **ID Processing:** Trained and calibrated for standard physical Kathmandu University Student Identity Cards.
* **Modules Covered:** Onboarding/Verification, Visual Feed, Department Threads, Anonymous Confessions, Marketplace, Real-Time Chat, and User Profiles.

### 6.2 Project Limitations
* **No Integrated Financial Gateway:** To avoid legal, banking, and payment gateway compliance (eSewa/Khalti) within a 4th-semester timeframe, marketplace transactions are handled as peer-to-peer campus agreements (cash/direct transfer).
* **Automated OCR Boundary:** In cases where an ID card is severely damaged, illegible, or obscured, automated verification fails gracefully and requests an immediate re-capture.
* **Platform Exclusivity:** While the Flutter codebase is cross-platform, project evaluation and physical testing will be strictly targeted and benchmarked on Android devices due to Apple Developer license requirements.

---

## 7. Technology Stack & Programming Languages

| Layer | Technology | Programming Language | Role in System |
| :--- | :--- | :--- | :--- |
| **Mobile Client** | **Flutter SDK** | **Dart (v3.x)** | Reactive cross-platform UI, state management, animations, and camera/gallery integration. |
| **Backend API** | **FastAPI** | **Python (v3.10+)** | Asynchronous RESTful API services, JWT authentication, and business logic processing. |
| **Real-Time Communication** | **WebSockets** | **Python** | Bi-directional streaming for 1-on-1 private messaging and real-time upvote/comment counts. |
| **On-Device Vision** | **Google ML Kit** | **Dart bindings** | Client-side Optical Character Recognition (OCR) for student ID card text extraction. |
| **Content Moderation** | **NLP Algorithms** | **Python (NLTK / Regex)** | Automated toxic keyword and profanity classification on confession submissions. |
| **Database** | **PostgreSQL** | **SQL (via SQLAlchemy)** | Relational data persistence with strict foreign-key integrity and schema enforcement. |
| **Media Storage** | **Cloudinary / AWS S3** | REST API | Cloud storage bucket for compressed user photos and marketplace product images. |

---

## 8. System Architecture

```mermaid
flowchart TD
    subgraph Client["Mobile Client Layer (Flutter / Dart)"]
        UI["Presentation Layer\n(UI Screens & Custom Widgets)"]
        State["State Management Layer\n(Riverpod / BLoC)"]
        MLKit["On-Device AI Engine\n(Google ML Kit OCR)"]
        LocalCache["Local Storage & Cache\n(Hive / CachedNetworkImage)"]
    end

    subgraph Server["Backend Application Layer (Python / FastAPI)"]
        Router["API Gateway / Routers\n(Auth, Feed, Threads, Market, DMs)"]
        WebSockets["WebSocket Manager\n(Real-Time Chat & Live Updates)"]
        VerifyService["ID Match & Verification Service\n(Python Pattern Matcher)"]
        NLPService["NLP Content Moderation Engine\n(Profanity & Toxicity Filter)"]
        RecEngine["Recommendation Service\n(Peer & Content Suggestions)"]
    end

    subgraph Data["Persistence & Storage Layer"]
        DB[("Relational Database\n(PostgreSQL / SQLAlchemy)\nUsers, Posts, Threads, Items, DMs")]
        CloudStorage["Media Object Storage\n(Cloudinary / AWS S3)"]
    end

    UI --> State
    State --> MLKit
    State --> LocalCache
    State <-->|"REST APIs (JSON)"| Router
    State <-->|"Bi-directional WebSockets"| WebSockets
    Router --> VerifyService
    Router --> NLPService
    Router --> RecEngine
    Router --> DB
    WebSockets --> DB
    Router --> CloudStorage
```

---

## 9. Functional Modules Breakdown

### Module 1: Authentication & Automated Identity Verification (Onboarding)
* University email restriction (`@ku.edu.np` / `@student.ku.edu.np`).
* On-device OCR scanning of physical student ID card via Google ML Kit.
* Automated pattern-matching engine comparing ID card name, roll number, and department against registration input.
* Instant Blue Checkmark badge assignment upon match; instant rejection upon mismatch.

### Module 2: Visual Media Feed (Instagram-Style)
* Photo/media uploads with captions, hashtags, and author's verified department badge.
* Double-tap like animation, slide-up comment tray, bookmarking, and post sharing.
* Feed tray suggesting peers to follow from matching departments and batches.

### Module 3: Communities & Academic Discourse (Reddit-Style)
* Department-segregated channels (`/k/docse`, `/k/civil`, etc.) and club hubs (`/k/kucc`, `/k/robotics`).
* Upvote/downvote ranking system for helpful academic notes, questions, and answers.
* Recursive multi-level nested threaded comments (`Comment -> Reply -> Reply`).

### Module 4: Anonymous Campus Confessions
* 100% anonymous posting with system-generated pseudonyms and avatars (e.g., `DhulikhelOwl#402`).
* Upvoting and downvoting on confessions.
* Automated Python NLP profanity filter combined with a community "Report" button (auto-hides at $\ge 5$ flags).

### Module 5: Campus Marketplace (Buy & Sell)
* Classified listings for textbooks, calculators, engineering drafters, cycles, and hostel vacancies.
* Condition tags (`Brand New`, `Like New`, `Used`), pricing in NPR, and category filters.
* 1-tap "Chat with Seller" button linking directly to private DMs.

### Module 6: Social Graph & Direct Messaging (DMs)
* Follow/Unfollow system with follower/following lists and profile search.
* Real-time 1-on-1 private messaging powered by Python WebSockets with read receipts and photo sharing.

### Module 7: User Profile & Activity Hub
* Profile customization (bio, department tag, verified badge, avatar).
* Instagram-style 3-column photo grid of all user uploads.
* Activity tabs tracking user posts, started threads, and active marketplace listings.

---

## 10. Database Schema & Entities (PostgreSQL)

* **`users`**: `uid` (PK), `full_name`, `email`, `department`, `batch`, `id_card_url`, `is_verified`, `bio`, `profile_pic_url`, `followers_count`, `following_count`, `created_at`
* **`posts`**: `post_id` (PK), `author_id` (FK $\rightarrow$ `users.uid`), `caption`, `media_urls[]`, `likes_count`, `comments_count`, `created_at`
* **`post_comments`**: `comment_id` (PK), `post_id` (FK $\rightarrow$ `posts.post_id`), `author_id` (FK), `text`, `created_at`
* **`threads`**: `thread_id` (PK), `channel_id`, `author_id` (FK), `title`, `body`, `upvotes`, `downvotes`, `comments_count`, `created_at`
* **`thread_comments`**: `comment_id` (PK), `thread_id` (FK), `parent_comment_id` (Nullable for recursive nesting), `author_id` (FK), `text`, `upvotes`, `created_at`
* **`confessions`**: `confession_id` (PK), `anonymous_handle`, `avatar_id`, `content`, `upvotes`, `report_count`, `is_hidden`, `created_at`
* **`marketplace_items`**: `item_id` (PK), `seller_id` (FK), `title`, `description`, `price_npr`, `category`, `condition`, `images[]`, `is_sold`, `created_at`
* **`chat_rooms`**: `chat_id` (PK), `user1_id` (FK), `user2_id` (FK), `last_message`, `last_updated`
* **`messages`**: `message_id` (PK), `chat_id` (FK), `sender_id` (FK), `text`, `media_url`, `timestamp`, `is_read`
* **`follows`**: `id` (PK), `follower_id` (FK), `following_id` (FK), `created_at`

---

## 11. Software Development Methodology

The project adheres to the **Agile / Scrum Methodology**, organized into iterative 1-to-2 week sprints. This allows rapid prototyping of individual modules, immediate testing on physical Android devices, and continuous integration of feedback before final project evaluation.

```mermaid
flowchart LR
    A["Sprint Planning"] --> B["Development (Flutter + Python)"]
    B --> C["Device Testing & Review"]
    C --> D["Module Integration"]
    D --> E["Next Sprint Increment"]
    E --> A
```

---

## 12. 8–9 Week Development Timeline & Milestones

* **Week 1: Project Setup & Architecture Foundation**
  * Initialize Flutter project and setup Python FastAPI server skeleton.
  * Configure PostgreSQL database and design schema tables.
  * Establish UI design tokens (KU brand colors, dark/light theme).
* **Week 2: Auth & Automated OCR Verification Module**
  * Implement `@ku.edu.np` domain check and registration screens.
  * Integrate Google ML Kit OCR on device camera.
  * Connect Python verification pattern matcher for zero-wait blue badge approval.
* **Week 3: Instagram-Style Home Feed**
  * Setup Bottom Navigation Bar.
  * Build post creation screen with image compression.
  * Implement feed card UI with department badge, double-tap like, and comments.
* **Week 4: Social Graph & Profile Module *(🎯 Mid-Term Review Milestone)***
  * Follow / Unfollow system with follower counters.
  * Suggested peers recommendation tray.
  * Profile screen with 3-column photo grid and bio.
* **Week 5: Reddit-Style Communities**
  * Department channels (`/k/docse`, `/k/civil`, etc.) and club hubs.
  * Thread creation, upvote/downvote state handling.
  * Nested threaded comments (recursive multi-level replies).
* **Week 6: Anonymous Confessions & NLP Safety**
  * Anonymous posting screen with randomized persona generator.
  * Python NLP profanity filter and toxicity detection.
  * Community report action (auto-hides at $\ge 5$ flags).
* **Week 7: Campus Marketplace (Buy & Sell)**
  * Classifieds grid with category and condition filters.
  * Item listing creation with photo uploads and price in NPR.
  * "Mark as Sold" toggle and "Chat with Seller" direct shortcut.
* **Week 8: Direct Messaging (DMs) & Universal Search**
  * 1-on-1 private real-time chat via Python WebSockets.
  * In-chat media sharing, timestamps, and read receipts.
  * Universal search bar across students, channels, and marketplace.
* **Week 9: Testing, Final Report & Viva Preparation**
  * End-to-end integration testing and bug fixing on physical devices.
  * Generate release APK.
  * Complete Software Requirements Specification (SRS) and final documentation.
  * Prepare viva demonstration deck and presentation slides.
