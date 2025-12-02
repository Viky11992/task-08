# Feature Specification: [FEATURE NAME]

**Feature Branch**: `[###-feature-name]`
**Created**: [DATE]
**Status**: Draft
**Author**: [AUTHOR]

---

## 1. Scope & Dependencies

### 1.1. In Scope
- [List the primary goals and user-facing features to be delivered.]
- [Define what this feature *is*.]

### 1.2. Out of Scope
- [Explicitly list related functionalities that will *not* be built.]
- [Clarify boundaries to prevent scope creep.]

### 1.3. Dependencies
- **External Systems**: [List any other systems, services, or APIs this feature depends on.]
- **Teams**: [Mention any other teams whose work this feature relies on.]

---

## 2. Key Decisions & Rationale

- [This section is primarily filled during the `/sp.plan` phase, but initial thoughts can be captured here.]
- [Example: "Decision: Use asynchronous processing for data imports to avoid blocking UI."]
- [Rationale: Ensures the user experience remains responsive during large operations.]

---

## 3. Interfaces & API Contracts

- [High-level, technology-agnostic description of how this feature interacts with the outside world.]
- **User Interface (UI)**: [Briefly describe new screens or major UI components. No design details.]
- **Programmatic Interfaces (APIs)**: [Define the intent of any new endpoints, not the implementation. e.g., "An endpoint to retrieve user profile data.".]

---

## 4. Non-Functional Requirements (NFRs)

- **Performance**: [e.g., "95% of search queries must return within 500ms."]
- **Reliability**: [e.g., "The feature must have a 99.9% uptime."]
- **Security**: [e.g., "All user data must be encrypted at rest and in transit."]
- **Scalability**: [e.g., "The system must support 10,000 concurrent users."]

---

## 5. Data Management

- **Source of Truth**: [Where will the primary data for this feature reside?]
- **Data Schema (High-Level)**: [Describe key data entities and their relationships, e.g., "A 'User' has one-to-many 'Orders'."]
- **Data Retention**: [e.g., "User activity logs will be retained for 90 days."]