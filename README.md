# Cinema Management System Database
## Comprehensive Technical Documentation

---

## 1. Database Purpose and Business Context

### 1.1 Functional Goal

The Cinema Management System Database (CMSD) constitutes a comprehensive relational database architecture designed to support the complete operational workflow of a multi-screen cinema facility. The system serves as the foundational data infrastructure for managing theatrical exhibition, customer relationship management, revenue optimization, and operational analytics within the cinema industry vertical.

### 1.2 Business Domain Classification

This database operates within the **Entertainment & Hospitality** sector, specifically the **Cinema Exhibition Management** domain. It represents an integrated enterprise resource planning (ERP) solution tailored to the unique requirements of cinema operations, encompassing:

- **Content Management System (CMS)** for film catalog administration
- **Point of Sale (POS)** for transaction processing
- **Customer Relationship Management (CRM)** for patron retention
- **Inventory Management System (IMS)** for concession operations
- **Human Resources Management (HRM)** for workforce tracking
- **Business Intelligence (BI)** substrate for analytics

### 1.3 Problem Domain and Solution Space

**Primary Problems Addressed:**

1. **Inventory-Perishability Asymmetry**: Cinema seats represent time-bound inventory with zero salvage value post-screening, necessitating sophisticated yield management
2. **Multi-Revenue Stream Optimization**: Integration of primary revenue (admissions) with ancillary revenue (concessions, memberships)
3. **Operational Complexity**: Coordination of physical resources (screening rooms, seats), temporal resources (screening schedules), and human resources (staff assignments)
4. **Customer Intelligence Gap**: Consolidation of transactional data for predictive analytics and personalization

**Operational Support Mechanisms:**

The database enables:
- Real-time seat inventory management with double-booking prevention
- Dynamic pricing strategies through screening type differentiation
- Customer lifetime value calculation via aggregated transaction histories
- Profitability analysis across content (films), channels (screening types), and products (concessions)
- Workforce productivity metrics through employee-transaction attribution
- Compliance documentation for content ratings and regulatory requirements

### 1.4 Decision Support Capabilities

The schema facilitates strategic decision-making through:
- **Revenue Attribution Analysis**: Disaggregation of revenue by film, genre, screening type, time slot, and customer segment
- **Capacity Utilization Metrics**: Occupancy rate calculations per room, screening, and temporal dimension
- **Customer Segmentation**: Behavioral clustering based on transaction frequency, spend patterns, and membership engagement
- **Inventory Optimization**: Stock-level monitoring and turnover analysis for concession items
- **Content Performance Evaluation**: ROI calculation comparing production costs against box office yield

---

## 2. High-Level Architecture Overview

### 2.1 Logical Structure and Subsystem Decomposition

The database architecture exhibits a **layered modular design** organized into five principal subsystems:

#### 2.1.1 Content Management Layer
**Entities:** `MOVIES`, `PEOPLE`, `MOVIE_CAST`, `GENRES`, `MOVIE_GENRES`

**Responsibility:** Maintains the film catalog, creative talent registry, and content classification metadata. This layer provides the canonical reference for all screening activities.

#### 2.1.2 Physical Infrastructure Layer
**Entities:** `SCREENING_ROOMS`, `SEATS`

**Responsibility:** Models the physical exhibition infrastructure, establishing the capacity constraints and technical capabilities (3D, Dolby) that govern scheduling and pricing decisions.

#### 2.1.3 Temporal Scheduling Layer
**Entities:** `SCREENINGS`

**Responsibility:** Implements the temporal dimension, binding content to physical resources at specific time coordinates. Serves as the central hub connecting inventory (seats), content (movies), and transactions (tickets).

#### 2.1.4 Customer Engagement Layer
**Entities:** `CUSTOMERS`, `MEMBERSHIP_TYPES`, `MEMBERSHIPS`

**Responsibility:** Manages patron relationships, loyalty program administration, and customer identity resolution across transactions.

#### 2.1.5 Transaction Processing Layer
**Entities:** `TICKETS`, `CONCESSION_ITEMS`, `CONCESSION_SALES`, `EMPLOYEES`, `POSITIONS`

**Responsibility:** Records all revenue-generating events with complete audit trails including employee attribution, payment methods, and discount application.

### 2.2 Data Flow Architecture

The system implements a **hub-and-spoke topology** with `screenings` serving as the central integration point:

```
movies → screenings ← screening_rooms
              ↓
         tickets → customers
              ↓         ↓
    concession_sales  memberships
              ↓
         employees
```

**Relationship Flow Details:**
- `movies.id` ← `screenings.movie_id` (FK)
- `screening_rooms.id` ← `screenings.room_id` (FK)
- `screenings.id` ← `tickets.screening_id` (FK)
- `customers.id` ← `tickets.customer_id` (FK)
- `customers.id` ← `memberships.customer_id` (FK)
- `tickets.id` ← `concession_sales.ticket_id` (FK)
- `employees.id` ← `tickets.employee_id` (FK)
- `employees.id` ← `concession_sales.employee_id` (FK)

### 2.3 Interaction Patterns

**Primary Transaction Flow:**
1. Content ingestion: `movies` → `movie_casts` → `movie_genres`
2. Schedule publication: `screenings` creation binding `movies` to `screening_rooms`
3. Reservation processing: `tickets` allocation against `seats` with `customers` attribution
4. Ancillary sales: `concession_sales` creation linked to `tickets`
5. Aggregation: Revenue accumulation in `customers.total_spent`, inventory depletion in `screenings.available_seats`

---

## 3. Entity-Relationship Analysis

### 3.1 Entity Classification Taxonomy

#### 3.1.1 Core Domain Entities

**Strong Entities (Independent Existence):**
- `MOVIES`: Central content entity
- `PEOPLE`: Talent registry
- `SCREENING_ROOMS`: Infrastructure asset registry
- `CUSTOMERS`: Patron identity management
- `CONCESSION_ITEMS`: Product catalog
- `EMPLOYEES`: Workforce registry
- `POSITIONS`: Job classification schema

**Weak Entities (Existence-Dependent):**
- `SEATS`: Cannot exist without `SCREENING_ROOMS`
- `SCREENINGS`: Requires both `MOVIES` and `SCREENING_ROOMS`

#### 3.1.2 Associative Entities (Junction Tables)

- `MOVIE_CAST`: Resolves M:N between `MOVIES` and `PEOPLE` (as actors)
- `MOVIE_GENRES`: Resolves M:N between `MOVIES` and `GENRES`

#### 3.1.3 Lookup/Reference Tables

- `GENRES`: Controlled vocabulary for content classification
- `MEMBERSHIP_TYPES`: Tier definition for loyalty programs
- `POSITIONS`: Job role taxonomy

#### 3.1.4 Transactional/Log Tables

- `TICKETS`: Admission transaction log
- `CONCESSION_SALES`: Concession transaction log
- `MEMBERSHIPS`: Subscription lifecycle records

### 3.2 Relationship Cardinality and Participation Constraints

#### 3.2.1 One-to-Many Relationships (1:N)

**`movies` → `screenings`** (1:N, Mandatory-Optional)
- Each movie may have zero or more screenings (optional participation from movies)
- Each screening must reference exactly one movie (mandatory participation from screenings)
- Business Logic: Supports content reuse across multiple showtimes
- **Correct Relationship Code:**
```python
# In Movie model:
screenings: Mapped[list["Screening"]] = relationship(back_populates="movie")
# In Screening model:
movie: Mapped["Movie"] = relationship(back_populates="screenings")
```

**`screening_rooms` → `seats`** (1:N, Mandatory-Mandatory)
- Each room must contain at least one seat (mandatory participation from screening_rooms)
- Each seat must belong to exactly one room (mandatory participation from seats)
- Business Logic: Establishes capacity constraints per venue
- **Correct Relationship Code:**
```python
# In ScreeningRoom model:
seats: Mapped[list["Seat"]] = relationship(back_populates="room")
# In Seat model:
room: Mapped["ScreeningRoom"] = relationship(back_populates="seats")
```

**`customers` → `tickets`** (1:N, Optional-Mandatory)
- Each customer may purchase zero or more tickets (optional participation from customers)
- Each ticket must be attributed to exactly one customer (mandatory participation from tickets)
- Business Logic: Enables customer analytics and prevents anonymous transactions
- **Correct Relationship Code:**
```python
# In Customer model:
tickets: Mapped[list["Ticket"]] = relationship(back_populates="customer")
# In Ticket model:
customer: Mapped["Customer"] = relationship(back_populates="tickets")
```

**`employees` → `tickets`** (1:N, Optional-Mandatory)
- Each employee may process zero or more ticket sales (optional participation from employees)
- Each ticket must be processed by exactly one employee (mandatory participation from tickets)
- Business Logic: Supports performance tracking and audit trails
- **Correct Relationship Code:**
```python
# In Employee model:
tickets: Mapped[list["Ticket"]] = relationship(back_populates="employee")
# In Ticket model:
employee: Mapped["Employee"] = relationship(back_populates="tickets")
```

**`screening_rooms` → `screenings`** (1:N, Optional-Mandatory)
- Each room may host zero or more screenings (optional participation from screening_rooms)
- Each screening must occur in exactly one room (mandatory participation from screenings)
- Business Logic: Prevents double-booking of physical resources
- **Correct Relationship Code:**
```python
# In ScreeningRoom model:
screenings: Mapped[list["Screening"]] = relationship(back_populates="room")
# In Screening model:
room: Mapped["ScreeningRoom"] = relationship(back_populates="screenings")
```

**`seats` → `tickets`** (1:N, Optional-Mandatory)
- Each seat may be sold zero or more times across different screenings (optional participation from seats)
- Each ticket references exactly one seat (mandatory participation from tickets)
- Business Logic: The same physical seat serves multiple screenings over time
- **Correct Relationship Code:**
```python
# In Seat model:
tickets: Mapped[list["Ticket"]] = relationship(back_populates="seat")
# In Ticket model:
seat: Mapped["Seat"] = relationship(back_populates="tickets")
```

**`membership_types` → `memberships`** (1:N, Optional-Mandatory)
- Each membership type may have zero or more active subscriptions (optional participation from membership_types)
- Each membership must correspond to exactly one membership type (mandatory participation from memberships)
- Business Logic: Enforces tier-based benefit structures
- **Correct Relationship Code:**
```python
# In MembershipType model:
memberships: Mapped[list["Membership"]] = relationship(back_populates="membership_type")
# In Membership model:
membership_type: Mapped["MembershipType"] = relationship(back_populates="memberships")
```

**`customers` → `memberships`** (1:N, Optional-Optional)
- Each customer may hold zero or more memberships over time (optional participation from customers)
- Each membership must belong to exactly one customer (mandatory participation from memberships)
- Business Logic: Supports membership lifecycle tracking (expired, renewed)
- **Correct Relationship Code:**
```python
# In Customer model:
memberships: Mapped[list["Membership"]] = relationship(back_populates="customer")
# In Membership model:
customer: Mapped["Customer"] = relationship(back_populates="memberships")
```

**`people` → `movies` (as director)** (1:N, Optional-Mandatory)
- Each person may direct zero or more movies (optional participation from people)
- Each movie must have exactly one director (mandatory participation from movies)
- Business Logic: Enforces single-director model (simplification of reality)
- **Correct Relationship Code:**
```python
# In Person model:
directed_movies: Mapped[list["Movie"]] = relationship(back_populates="director")
# In Movie model:
director: Mapped["Person"] = relationship(back_populates="directed_movies")
```

**`positions` → `employees`** (1:N, Optional-Mandatory)
- Each position may have zero or more employees (optional participation from positions)
- Each employee must hold exactly one position (mandatory participation from employees)
- Business Logic: Enforces organizational hierarchy
- **Correct Relationship Code:**
```python
# In Position model:
employees: Mapped[list["Employee"]] = relationship(back_populates="position")
# In Employee model:
position: Mapped["Position"] = relationship(back_populates="employees")
```

**`screenings` → `tickets`** (1:N, Optional-Mandatory)
- Each screening may have zero or more tickets sold (optional participation from screenings)
- Each ticket must reference exactly one screening (mandatory participation from tickets)
- Business Logic: Links ticket sales to specific showtimes
- **Correct Relationship Code:**
```python
# In Screening model:
tickets: Mapped[list["Ticket"]] = relationship(back_populates="screening")
# In Ticket model:
screening: Mapped["Screening"] = relationship(back_populates="tickets")
```

**`tickets` → `concession_sales`** (1:N, Optional-Mandatory)
- Each ticket may have zero or more concession sales (optional participation from tickets)
- Each concession sale must reference exactly one ticket (mandatory participation from concession_sales)
- Business Logic: Links concession purchases to ticket transactions
- **Correct Relationship Code:**
```python
# In Ticket model:
concession_sales: Mapped[list["ConcessionSale"]] = relationship(back_populates="ticket")
# In ConcessionSale model:
ticket: Mapped["Ticket"] = relationship(back_populates="concession_sales")
```

**`concession_items` → `concession_sales`** (1:N, Optional-Mandatory)
- Each item may have zero or more sales (optional participation from concession_items)
- Each sale must reference exactly one item (mandatory participation from concession_sales)
- Business Logic: Tracks which products are being sold
- **Correct Relationship Code:**
```python
# In ConcessionItem model:
concession_sales: Mapped[list["ConcessionSale"]] = relationship(back_populates="item")
# In ConcessionSale model:
item: Mapped["ConcessionItem"] = relationship(back_populates="concession_sales")
```

**`employees` → `concession_sales`** (1:N, Optional-Mandatory)
- Each employee may process zero or more concession sales (optional participation from employees)
- Each sale must be processed by exactly one employee (mandatory participation from concession_sales)
- Business Logic: Tracks employee sales performance
- **Correct Relationship Code:**
```python
# In Employee model:
concession_sales: Mapped[list["ConcessionSale"]] = relationship(back_populates="employee")
# In ConcessionSale model:
employee: Mapped["Employee"] = relationship(back_populates="concession_sales")
```

#### 3.2.2 Many-to-Many Relationships (M:N)

**`movies` ↔ `people` (via `movie_casts`)**
- Cardinality: M:N
- Participation: Optional-Optional
- Semantic: A movie features multiple actors; an actor appears in multiple movies
- Associative Attributes: `role_name`, `role_type` (cannot exist on either entity alone)
- **Correct Relationship Code:**
```python
# In Movie model:
movie_casts: Mapped[list["MovieCast"]] = relationship(back_populates="movie")
# In Person model:
movie_casts: Mapped[list["MovieCast"]] = relationship(back_populates="person")
# In MovieCast model:
movie: Mapped["Movie"] = relationship(back_populates="movie_casts")
person: Mapped["Person"] = relationship(back_populates="movie_casts")
```

**`movies` ↔ `genres` (via `movie_genres`)**
- Cardinality: M:N
- Participation: Mandatory-Optional (enforcing at least one genre per movie)
- Semantic: A movie belongs to multiple genres; a genre categorizes multiple movies
- Design Rationale: Prevents rigid single-genre classification, enabling nuanced content discovery
- **Correct Relationship Code:**
```python
# In Movie model:
movie_genres: Mapped[list["MovieGenre"]] = relationship(back_populates="movie")
# In Genre model:
movie_genres: Mapped[list["MovieGenre"]] = relationship(back_populates="genre")
# In MovieGenre model:
movie: Mapped["Movie"] = relationship(back_populates="movie_genres")
genre: Mapped["Genre"] = relationship(back_populates="movie_genres")
```

#### 3.2.3 One-to-One Relationships (1:1)

**None explicitly modeled.** The schema avoids 1:1 relationships through denormalization where appropriate (e.g., customer demographic data embedded in `CUSTOMERS` rather than separated into `CUSTOMER_PROFILES`).

### 3.3 Referential Integrity Constraints

All foreign key relationships enforce **mandatory referential integrity** with the following implied cascading behaviors:

**ON DELETE RESTRICT:**
- `MOVIES.director_id` → `PEOPLE.person_id`
- `SCREENING_ROOMS.room_id` ← `SEATS.room_id`
- Rationale: Prevents orphaning of critical entities

**ON DELETE CASCADE:**
- `SCREENINGS.screening_id` ← `TICKETS.screening_id`
- `TICKETS.ticket_id` ← `CONCESSION_SALES.ticket_id`
- Rationale: Transaction data should be purged with parent screening

**ON UPDATE CASCADE:**
- All foreign key relationships
- Rationale: Maintains consistency if primary keys are redefined

---

## 4. Table-Level Structural Documentation

### 4.1 Content Management Subsystem

#### Table: `MOVIES`

**Functional Role:** Central repository for film metadata and content management.

**Data Responsibility:** Maintains canonical film information, directorial attribution, financial metadata, and classification data.

**Logical Grouping:** Core Domain Entity

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for film entity | NOT NULL, AUTO_INCREMENT |
| `title` | VARCHAR(127) | Attribute | Official film title for display and search | NOT NULL, UNIQUE |
| `description` | TEXT | Attribute | Plot synopsis or marketing copy | NULLABLE |
| `duration_minutes` | INTEGER | Attribute | Runtime in minutes; critical for schedule optimization | NOT NULL, CHECK > 0 |
| `release_date` | DATETIME | Attribute | Theatrical release date; used for content lifecycle management | NOT NULL |
| `ratings` | DECIMAL(5,2) | Attribute | Numeric rating score (0-100); audience/critic score | NOT NULL, CHECK 0-100 |
| `director_id` | INTEGER | Foreign Key | References `people.id`; establishes creative attribution | NOT NULL |
| `production_cost` | DECIMAL(12,2) | Attribute | Acquisition/production cost for ROI analysis | NOT NULL |
| `language` | VARCHAR(63) | Attribute | Original language; supports internationalization | NOT NULL |
| `country` | VARCHAR(127) | Attribute | Country of origin; used for market segmentation | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Ratings as Numeric Score:** Numeric rating system (0-100) for audience/critic scores with CHECK constraint enforcement
- **Title Uniqueness:** UNIQUE constraint enforces one entry per film title, preventing duplicates
- **Denormalization Decision:** Language and country stored as VARCHAR rather than foreign keys to lookup tables. Justification: Low cardinality, infrequent updates, query performance optimization.
- **director_id as Foreign Key:** Enforces referential integrity while maintaining flexibility for future director-focused queries.
- **production_cost NOT NULL:** Requires cost data for all films (business requirement for ROI analysis)
- **Audit Trail:** All tables include `created_at` and `updated_at` timestamps via `CreatedUpdatedAtMixin` for change tracking

**Relationships:**
```python
# Movie model relationships:
director: Mapped["Person"] = relationship(back_populates="directed_movies")
screenings: Mapped[list["Screening"]] = relationship(back_populates="movie")
movie_genres: Mapped[list["MovieGenre"]] = relationship(back_populates="movie")
movie_casts: Mapped[list["MovieCast"]] = relationship(back_populates="movie")
```

---

#### Table: `PEOPLE`

**Functional Role:** Universal registry for creative talent (directors, actors).

**Data Responsibility:** Stores biographical metadata for individuals involved in film production.

**Logical Grouping:** Core Domain Entity

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for person entity | NOT NULL, AUTO_INCREMENT |
| `first_name` | VARCHAR(255) | Attribute | Given name | NOT NULL |
| `last_name` | VARCHAR(255) | Attribute | Surname; combined with first_name forms candidate key | NOT NULL |
| `birth_date` | DATETIME | Attribute | Date of birth for demographic analysis | NOT NULL |
| `nationality` | VARCHAR(127) | Attribute | Country of citizenship | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Name Storage Strategy:** Separate first_name/last_name fields facilitate sorting, searching, and cultural name formatting (e.g., surname-first for Asian markets).
- **Absence of UNIQUE Constraint on Names:** Acknowledges possibility of homonyms; system relies on `id` for disambiguation.
- **Mandatory Biographical Fields:** All person records require birth_date and nationality (data quality enforcement)

**Relationships:**
```python
# Person model relationships:
directed_movies: Mapped[list["Movie"]] = relationship(back_populates="director")
movie_casts: Mapped[list["MovieCast"]] = relationship(back_populates="person")
```

---

#### Table: `movie_casts`

**Functional Role:** Associative entity resolving many-to-many relationship between films and actors.

**Data Responsibility:** Documents casting information with role-specific metadata.

**Logical Grouping:** Associative/Junction Table

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for cast assignment | NOT NULL, AUTO_INCREMENT |
| `movie_id` | INTEGER | Foreign Key | References `movies.id` | NOT NULL, INDEX |
| `person_id` | INTEGER | Foreign Key | References `people.id` | NOT NULL, INDEX |
| `role_name` | VARCHAR(127) | Associative Attribute | Character name portrayed | NOT NULL |
| `role_type` | VARCHAR(127) | Associative Attribute | Classification: "lead", "supporting", "cameo" | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Surrogate Primary Key:** `id` employed instead of composite key `(movie_id, person_id)` to simplify foreign key references and accommodate edge cases (actor playing multiple roles in same film).
- **Associative Attributes:** `role_name` and `role_type` cannot logically exist on either `movies` or `people` alone, validating junction table necessity.
- **Composite Index Recommendation:** `(movie_id, person_id)` for efficient bidirectional queries.

**Relationships:**
```python
# MovieCast model relationships:
movie: Mapped["Movie"] = relationship(back_populates="movie_casts")
person: Mapped["Person"] = relationship(back_populates="movie_casts")
```

---

#### Table: `GENRES`

**Functional Role:** Controlled vocabulary for content categorization.

**Data Responsibility:** Maintains standardized genre taxonomy.

**Logical Grouping:** Lookup/Reference Table

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for genre | NOT NULL, AUTO_INCREMENT |
| `genre_name` | VARCHAR(127) | Attribute | Genre label (e.g., "Action", "Drama") | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Application-level Uniqueness:** Genre names should be enforced as unique at the application layer to prevent duplicates
- **Normalization Justification:** Separate table eliminates redundancy and enables consistent genre naming across thousands of film records.

**Relationships:**
```python
# Genre model relationships:
movie_genres: Mapped[list["MovieGenre"]] = relationship(back_populates="genre")
```

---

#### Table: `MOVIE_GENRES`

**Functional Role:** Associative entity enabling multi-genre classification.

**Data Responsibility:** Links films to one or more genres.

**Logical Grouping:** Associative/Junction Table

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier | NOT NULL, AUTO_INCREMENT |
| `movie_id` | INTEGER | Foreign Key | References `movies.id` | NOT NULL, INDEX |
| `genre_id` | INTEGER | Foreign Key | References `genres.id` | NOT NULL, INDEX |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Pure Junction Table:** No associative attributes; exists solely to resolve M:N relationship.
- **Composite UNIQUE Constraint Recommended:** `(movie_id, genre_id)` to prevent duplicate genre assignments.

**Relationships:**
```python
# MovieGenre model relationships:
movie: Mapped["Movie"] = relationship(back_populates="movie_genres")
genre: Mapped["Genre"] = relationship(back_populates="movie_genres")
```

---

### 4.2 Physical Infrastructure Subsystem

#### Table: `screening_rooms`

**Functional Role:** Registry of physical exhibition venues within the cinema facility.

**Data Responsibility:** Documents room capacity, technical capabilities, and identification.

**Logical Grouping:** Core Domain Entity (Infrastructure Asset)

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for screening venue | NOT NULL, AUTO_INCREMENT |
| `room_name` | VARCHAR(127) | Attribute | Display name (e.g., "Theater 1", "IMAX Auditorium") | NOT NULL |
| `capacity` | INTEGER | Attribute | Total seat count; critical for yield management | NOT NULL, CHECK > 0 |
| `screen_type` | VARCHAR(127) | Attribute | Technical classification: "Standard", "IMAX", "Premium" | NOT NULL |
| `has_3d` | BOOLEAN | Attribute | 3D projection capability flag | NOT NULL |
| `has_dolby` | BOOLEAN | Attribute | Dolby Atmos audio capability flag | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Capacity as Attribute vs. Derived Field:** Stored explicitly rather than computed from `seats` count for performance; introduces update anomaly risk requiring trigger-based synchronization.
- **Boolean Capability Flags:** Enable capability-based scheduling (e.g., only schedule 3D screenings in 3D-capable rooms); values must be explicitly set during creation.
- **screen_type as VARCHAR:** Flexible enumeration; alternative would be foreign key to `screen_types` lookup table (over-normalization for limited cardinality).
- **Application-level Uniqueness:** Room names should be enforced as unique at the application layer

**Relationships:**
```python
# ScreeningRoom model relationships:
screenings: Mapped[list["Screening"]] = relationship(back_populates="room")
seats: Mapped[list["Seat"]] = relationship(back_populates="room")
```

---

#### Table: `seats`

**Functional Role:** Granular inventory representation of individual seating positions.

**Data Responsibility:** Models physical seat layout with premium/standard classification.

**Logical Grouping:** Weak Entity (Existence-Dependent on `screening_rooms`)

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for seat position | NOT NULL, AUTO_INCREMENT |
| `room_id` | INTEGER | Foreign Key | References `screening_rooms.id` | NOT NULL, INDEX |
| `row_letter` | VARCHAR(7) | Attribute | Row identifier (e.g., "A", "B", "AA") | NOT NULL |
| `seat_letter` | VARCHAR(7) | Attribute | Seat position identifier within row (e.g., "A", "B", "1") | NOT NULL |
| `seat_type` | VARCHAR(127) | Attribute | Physical seat classification: "standard", "recliner", "loveseat" | NOT NULL |
| `is_premium` | BOOLEAN | Attribute | Premium pricing flag | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Seat Identification System:** Uses `row_letter` + `seat_letter` (letter-based system) supporting flexible seating layouts including alphanumeric identifiers
- **Composite Candidate Key:** `(room_id, row_letter, seat_letter)` uniquely identifies seat within facility; `id` employed as surrogate for simplicity.
- **Granular Seat Modeling:** Enables differential pricing (premium seats), accessibility management (aisle vs. center), and visual seat map generation.
- **Composite UNIQUE Constraint Recommended:** `(room_id, row_letter, seat_letter)` to prevent duplicate seat definitions.

**Relationships:**
```python
# Seat model relationships:
room: Mapped["ScreeningRoom"] = relationship(back_populates="seats")
tickets: Mapped[list["Ticket"]] = relationship(back_populates="seat")
```

---

### 4.3 Temporal Scheduling Subsystem

#### Table: `screenings`

**Functional Role:** Central integration entity binding content, infrastructure, and time.

**Data Responsibility:** Represents scheduled film showings with pricing and availability tracking.

**Logical Grouping:** Core Domain Entity (Central Hub)

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for scheduled showing | NOT NULL, AUTO_INCREMENT |
| `movie_id` | INTEGER | Foreign Key | References `movies.id` | NOT NULL, INDEX |
| `room_id` | INTEGER | Foreign Key | References `screening_rooms.id` | NOT NULL, INDEX |
| `screening_time` | DATETIME | Attribute | Scheduled start time (date + time) | NOT NULL, INDEX |
| `base_price` | DECIMAL(7,2) | Attribute | Standard admission price before discounts | NOT NULL, CHECK > 0 |
| `screening_type` | VARCHAR(127) | Attribute | Format: "Standard", "3D", "IMAX", "Matinee" | NOT NULL |
| `available_seats` | INTEGER | Attribute | Denormalized seat availability counter | NOT NULL, CHECK >= 0 |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Denormalized available_seats:** Duplicates information derivable from `tickets` count. Justification: High-frequency reads (availability checks) justify update anomaly risk; requires trigger-based decrement on ticket sales.
- **screening_type Discriminator:** Enables dynamic pricing and format-based filtering; VARCHAR(127) provides flexibility for new formats
- **Composite Index Requirement:** `(room_id, screening_time)` prevents double-booking; CHECK constraint should validate `screening_time + movie.duration` does not overlap with other screenings in same room.
- **base_price Flexibility:** Allows per-screening price variance (e.g., matinee vs. evening, opening weekend surge pricing); DECIMAL(7,2) supports prices up to 99,999.99

**Relationships:**
```python
# Screening model relationships:
movie: Mapped["Movie"] = relationship(back_populates="screenings")
room: Mapped["ScreeningRoom"] = relationship(back_populates="screenings")
tickets: Mapped[list["Ticket"]] = relationship(back_populates="screening")
```

---

### 4.4 Customer Engagement Subsystem

#### Table: `customers`

**Functional Role:** Customer master data management and identity resolution.

**Data Responsibility:** Maintains patron profiles, contact information, and aggregated spend metrics.

**Logical Grouping:** Core Domain Entity

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for customer entity | NOT NULL, AUTO_INCREMENT |
| `email` | VARCHAR(255) | Candidate Key | Email address for authentication and communication | NOT NULL |
| `first_name` | VARCHAR(255) | Attribute | Given name | NOT NULL |
| `last_name` | VARCHAR(255) | Attribute | Surname | NOT NULL |
| `phone` | VARCHAR(63) | Attribute | Contact phone number | NOT NULL |
| `birth_date` | DATETIME | Attribute | Date of birth for age verification and demographic analysis | NOT NULL |
| `registration_date` | DATETIME | Attribute | Account creation timestamp | NOT NULL |
| `total_spent` | DECIMAL(9,2) | Derived Attribute | Denormalized lifetime value aggregation | NOT NULL, CHECK >= 0 |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Email Field:** Email is NOT NULL but lacks database-level UNIQUE constraint; uniqueness should be enforced at the application layer to prevent duplicate accounts
- **total_spent Denormalization:** Violates 3NF (derived from SUM of tickets.price_paid + concession_sales.total_price); justified by frequent access pattern for customer segmentation; requires trigger-based maintenance. DECIMAL(9,2) supports up to 9,999,999.99
- **Mandatory Demographics:** All personal data fields are NOT NULL; enforces complete customer profiles at registration
- **Registration Date:** Must be explicitly provided during customer creation

**Relationships:**
```python
# Customer model relationships:
tickets: Mapped[list["Ticket"]] = relationship(back_populates="customer")
memberships: Mapped[list["Membership"]] = relationship(back_populates="customer")
```

---

#### Table: `memberships_types`

**Functional Role:** Definition of loyalty program tiers and benefit structures.

**Data Responsibility:** Codifies membership pricing, discount rates, and rewards multipliers.

**Logical Grouping:** Lookup/Reference Table

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for membership tier | NOT NULL, AUTO_INCREMENT |
| `type_name` | VARCHAR(127) | Attribute | Tier label (e.g., "Silver", "Gold", "Platinum") | NOT NULL |
| `monthly_fee` | DECIMAL(7,2) | Attribute | Subscription cost per month | NOT NULL, CHECK >= 0 |
| `discount_percentage` | DECIMAL(5,2) | Attribute | Percentage discount on ticket prices (e.g., 10.00 = 10%) | NOT NULL, CHECK BETWEEN 0 AND 100 |
| `points_multiplier` | INTEGER | Attribute | Loyalty points accumulation factor (e.g., 2 = double points) | NOT NULL, CHECK > 0 |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Separation from memberships:** Enables tier redefinition without impacting historical subscription records.
- **Decimal Precision:** `discount_percentage` as DECIMAL(5,2) supports fractional percentages up to 999.99% (more than adequate for cinema discounts)
- **Type Name Uniqueness:** Application layer should enforce unique type names to prevent duplicate tiers

**Relationships:**
```python
# MembershipType model relationships:
memberships: Mapped[list["Membership"]] = relationship(back_populates="membership_type")
```

---

#### Table: `memberships`

**Functional Role:** Subscription lifecycle tracking for individual customer memberships.

**Data Responsibility:** Records membership enrollment, renewal, expiration, and loyalty point balances.

**Logical Grouping:** Transactional/Lifecycle Table

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for membership instance | NOT NULL, AUTO_INCREMENT |
| `customer_id` | INTEGER | Foreign Key | References `customers.id` | NOT NULL, INDEX |
| `membership_type_id` | INTEGER | Foreign Key | References `memberships_types.id` | NOT NULL |
| `start_date` | DATETIME | Attribute | Membership commencement date | NOT NULL |
| `end_date` | DATETIME | Attribute | Membership expiration date | NOT NULL |
| `status` | VARCHAR(127) | Attribute | Lifecycle state: "active", "expired", "cancelled" | NOT NULL |
| `loyalty_points` | INTEGER | Attribute | Accumulated redeemable points balance | NOT NULL, CHECK >= 0 |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Temporal Validity Pattern:** `start_date`/`end_date` pair enables historical membership analysis; DATETIME type provides timestamp precision
- **Status Field:** Explicit lifecycle state machine; alternative would be derived field computed from end_date vs. CURRENT_DATE.
- **Loyalty Points as Transactional State:** Balance stored here rather than separate POINTS_TRANSACTIONS table (denormalization trade-off).
- **Date Relationship Validation:** Application must enforce end_date > start_date logic

**Relationships:**
```python
# Membership model relationships:
customer: Mapped["Customer"] = relationship(back_populates="memberships")
membership_type: Mapped["MembershipType"] = relationship(back_populates="memberships")
```

---

### 4.5 Transaction Processing Subsystem

#### Table: `tickets`

**Functional Role:** Primary revenue transaction log for admission sales.

**Data Responsibility:** Records ticket purchases with complete audit trail including pricing, discounts, payment methods, and employee attribution.

**Logical Grouping:** Transactional/Log Table

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for ticket transaction | NOT NULL, AUTO_INCREMENT |
| `screening_id` | INTEGER | Foreign Key | References `screenings.id` | NOT NULL, INDEX |
| `customer_id` | INTEGER | Foreign Key | References `customers.id` | NOT NULL, INDEX |
| `seat_id` | INTEGER | Foreign Key | References `seats.id` | NOT NULL, INDEX |
| `employee_id` | INTEGER | Foreign Key | References `employees.id` | NOT NULL, INDEX |
| `purchase_time` | DATETIME | Attribute | Transaction timestamp | NOT NULL |
| `price_paid` | DECIMAL(7,2) | Attribute | Actual amount charged (post-discount) | NOT NULL, CHECK >= 0 |
| `payment_method` | VARCHAR(127) | Attribute | Payment instrument: "credit_card", "cash", "mobile_pay" | NOT NULL |
| `discount_applied` | DECIMAL(5,2) | Attribute | Discount percentage applied (e.g., 10.00 = 10% off) | NOT NULL |
| `ticket_status` | VARCHAR(127) | Attribute | Transaction state: "confirmed", "used", "refunded", "cancelled" | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Immutable Transaction Log:** Updates should be avoided; refunds recorded as status change or compensating transaction.
- **Price Snapshot:** `price_paid` captures actual price at purchase time (may differ from current `screenings.base_price`).
- **Discount as Percentage:** `discount_applied` stores percentage value (DECIMAL(5,2)) for consistent discount calculation across the system
- **Employee Attribution:** Supports commission calculations and fraud detection.
- **Composite UNIQUE Constraint Recommended:** `(screening_id, seat_id)` prevents double-booking of seat for same screening.
- **Transaction Timestamp:** purchase_time must be explicitly set at transaction time

**Relationships:**
```python
# Ticket model relationships:
screening: Mapped["Screening"] = relationship(back_populates="tickets")
customer: Mapped["Customer"] = relationship(back_populates="tickets")
seat: Mapped["Seat"] = relationship(back_populates="tickets")
employee: Mapped["Employee"] = relationship(back_populates="tickets")
concession_sales: Mapped[list["ConcessionSale"]] = relationship(back_populates="ticket")
```

---

#### Table: `concession_items`

**Functional Role:** Product catalog for food and beverage inventory.

**Data Responsibility:** Maintains concession item metadata including pricing, cost basis, and stock levels.

**Logical Grouping:** Core Domain Entity (Inventory Master)

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for product SKU | NOT NULL, AUTO_INCREMENT |
| `item_name` | VARCHAR(127) | Attribute | Product display name | NOT NULL |
| `category` | VARCHAR(127) | Attribute | Product classification: "popcorn", "drinks", "candy", "hot_food" | NOT NULL |
| `price` | DECIMAL(7,2) | Attribute | Current selling price | NOT NULL |
| `cost` | DECIMAL(7,2) | Attribute | Unit cost (for margin analysis) | NOT NULL |
| `stock_quantity` | INTEGER | Attribute | Current inventory level | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Price vs. Cost Separation:** Enables gross margin calculation (`(price - cost) / price`).
- **stock_quantity Denormalization:** Should be decremented via triggers on `concession_sales` inserts.
- **Historical Pricing Challenge:** Schema lacks price history; sales at different prices over time not tracked (acceptable trade-off for simplicity).
- **Validation Requirements:** Price and cost validation enforced at application layer
- **Initial Stock:** stock_quantity must be explicitly set during item creation

**Relationships:**
```python
# ConcessionItem model relationships:
concession_sales: Mapped[list["ConcessionSale"]] = relationship(back_populates="item")
```

---

#### Table: `concession_sales`

**Functional Role:** Transaction log for concession purchases.

**Data Responsibility:** Records food/beverage sales with quantity, pricing snapshots, and transaction metadata.

**Logical Grouping:** Transactional/Log Table

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for sale line item | NOT NULL, AUTO_INCREMENT |
| `ticket_id` | INTEGER | Foreign Key | References `tickets.id`; links concession to admission | NOT NULL, INDEX |
| `item_id` | INTEGER | Foreign Key | References `concession_items.id` | NOT NULL, INDEX |
| `employee_id` | INTEGER | Foreign Key | References `employees.id` | NOT NULL, INDEX |
| `quantity` | INTEGER | Attribute | Number of units purchased | NOT NULL |
| `unit_price` | DECIMAL(7,2) | Attribute | Price per unit at time of sale (snapshot) | NOT NULL |
| `total_price` | DECIMAL(7,2) | Derived Attribute | Computed as quantity × unit_price | NOT NULL |
| `sale_time` | DATETIME | Attribute | Transaction timestamp | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Mandatory ticket_id:** All concession sales are linked to a ticket (no standalone purchases). This enforces business rule that concessions require movie ticket purchase.
- **unit_price Snapshot:** Captures price at transaction time, preventing data integrity issues when `concession_items.price` is updated.
- **total_price Denormalization:** Violates 3NF (derivable as `quantity × unit_price`); justified by reporting query simplification; should be enforced via CHECK constraint or trigger.
- **Employee Attribution:** Supports individual sales performance tracking and potential commission structures.
- **Validation Requirements:** Quantity and price validation enforced at application layer
- **Transaction Timestamp:** sale_time must be explicitly set at transaction time

**Relationships:**
```python
# ConcessionSale model relationships:
ticket: Mapped["Ticket"] = relationship(back_populates="concession_sales")
item: Mapped["ConcessionItem"] = relationship(back_populates="concession_sales")
employee: Mapped["Employee"] = relationship(back_populates="concession_sales")
```

---

#### Table: `employees`

**Functional Role:** Human resources registry for cinema workforce.

**Data Responsibility:** Maintains employee master data, compensation information, and employment status.

**Logical Grouping:** Core Domain Entity (HR Master)

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for employee | NOT NULL, AUTO_INCREMENT |
| `position_id` | INTEGER | Foreign Key | References `positions.id` | NOT NULL, INDEX |
| `first_name` | VARCHAR(127) | Attribute | Given name | NOT NULL |
| `last_name` | VARCHAR(127) | Attribute | Surname | NOT NULL |
| `email` | VARCHAR(127) | Candidate Key | Work email address | NOT NULL |
| `hire_date` | DATETIME | Attribute | Employment commencement date | NOT NULL |
| `hourly_rate` | DECIMAL(7,2) | Attribute | Compensation rate per hour | NOT NULL |
| `status` | VARCHAR(127) | Attribute | Employment status: "active", "on_leave", "terminated" | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **position_id Foreign Key:** Links to job classification for organizational hierarchy and base pay standards.
- **hourly_rate Override:** Permits individual compensation variance from position base rate.
- **Status Field:** Soft-delete pattern preserving historical transaction integrity (terminated employees remain in database for audit trails).
- **Email Uniqueness:** Application layer should enforce unique employee emails to prevent duplicate accounts
- **No Sensitive Data:** Absence of SSN, bank details suggests HR system integration via employee id.
- **Status Management:** status must be explicitly set during employee creation
- **Compensation Validation:** hourly_rate validation enforced at application layer

**Relationships:**
```python
# Employee model relationships:
position: Mapped["Position"] = relationship(back_populates="employees")
tickets: Mapped[list["Ticket"]] = relationship(back_populates="employee")
concession_sales: Mapped[list["ConcessionSale"]] = relationship(back_populates="employee")
```

---

#### Table: `positions`

**Functional Role:** Job classification taxonomy and compensation standards.

**Data Responsibility:** Defines organizational roles with base compensation benchmarks.

**Logical Grouping:** Lookup/Reference Table

**Column Specifications:**

| Column | Data Type | Role | Semantics | Constraints |
|--------|-----------|------|-----------|-------------|
| `id` | INTEGER | Primary Key | Unique identifier for job role | NOT NULL, AUTO_INCREMENT |
| `position_name` | VARCHAR(127) | Attribute | Job title (e.g., "Cashier", "Manager", "Projectionist") | NOT NULL |
| `base_hourly_rate` | DECIMAL(7,2) | Attribute | Standard compensation for position | NOT NULL |
| `created_at` | DATETIME | Audit | Record creation timestamp | NOT NULL, DEFAULT NOW() |
| `updated_at` | DATETIME | Audit | Record last modification timestamp | NOT NULL, DEFAULT NOW(), ON UPDATE NOW() |

**Design Rationale:**

- **Normalization Justification:** Separates job definition from individual employee records, enabling mass compensation adjustments.
- **Position Name Uniqueness:** Application layer should enforce unique position names to prevent duplicate roles
- **Rate Validation:** base_hourly_rate validation enforced at application layer

**Relationships:**
```python
# Position model relationships:
employees: Mapped[list["Employee"]] = relationship(back_populates="position")
```

---

## 5. Key Constraints and Data Integrity Rules

### 5.1 Primary Key Constraints

All tables employ **surrogate integer primary keys** with AUTO_INCREMENT semantics:

**Advantages:**
- Uniform foreign key data type (INTEGER) across schema
- Immutability (values never change, unlike natural keys)
- Performance optimization (narrow index footprint)
- Simplification of ORM mapping

**Disadvantages:**
- Lack of business meaning
- Potential for duplicate business entities if natural key validation absent

**Recommendation:** Implement UNIQUE constraints on candidate keys (e.g., `CUSTOMERS.email`, `EMPLOYEES.email`, `SCREENING_ROOMS.room_name`) to prevent logical duplicates.

---

### 5.2 Foreign Key Constraints

#### 5.2.1 Mandatory Relationships (NOT NULL Foreign Keys)

**Purpose:** Enforce referential integrity and prevent orphaned records.

**Examples:**
- `TICKETS.screening_id` → `SCREENINGS.screening_id`: Every ticket must reference valid screening
- `TICKETS.customer_id` → `CUSTOMERS.customer_id`: Every ticket must be attributed to customer
- `MOVIES.director_id` → `PEOPLE.person_id`: Every movie must have director

**Cascading Behavior Recommendation:**

```sql
-- Prevent deletion of referenced entities
ALTER TABLE MOVIES 
  ADD CONSTRAINT fk_movies_director 
  FOREIGN KEY (director_id) 
  REFERENCES PEOPLE(person_id) 
  ON DELETE RESTRICT 
  ON UPDATE CASCADE;

-- Cascade deletion of dependent entities
ALTER TABLE TICKETS 
  ADD CONSTRAINT fk_tickets_screening 
  FOREIGN KEY (screening_id) 
  REFERENCES SCREENINGS(screening_id) 
  ON DELETE CASCADE 
  ON UPDATE CASCADE;
```

#### 5.2.2 Optional Relationships (NULLABLE Foreign Keys)

**CONCESSION_SALES.ticket_id:**
- Nullability permits standalone concession purchases
- Business Rule: If NULL, customer_id should be captured separately (schema gap)

---

### 5.3 Unique Constraints

**Single-Column Uniqueness:**
- `CUSTOMERS.email`: Prevents duplicate accounts
- `EMPLOYEES.email`: Enforces one work email per employee
- `GENRES.genre_name`: Ensures controlled vocabulary consistency
- `MEMBERSHIP_TYPES.type_name`: Prevents duplicate tier definitions
- `SCREENING_ROOMS.room_name`: Unique venue identification

**Composite Uniqueness (Recommended Additions):**

```sql
-- Prevent duplicate seat definitions
ALTER TABLE SEATS 
  ADD CONSTRAINT uk_seats_location 
  UNIQUE (room_id, row_letter, seat_number);

-- Prevent duplicate genre assignments
ALTER TABLE MOVIE_GENRES 
  ADD CONSTRAINT uk_movie_genres 
  UNIQUE (movie_id, genre_id);

-- Prevent double-booking
ALTER TABLE TICKETS 
  ADD CONSTRAINT uk_tickets_seat_screening 
  UNIQUE (screening_id, seat_id);
```

---

### 5.4 Check Constraints

**Numeric Range Validation:**

```sql
-- Ensure positive values
ALTER TABLE MOVIES ADD CONSTRAINT chk_movies_duration 
  CHECK (duration_minutes > 0);

ALTER TABLE SCREENING_ROOMS ADD CONSTRAINT chk_rooms_capacity 
  CHECK (capacity > 0);

ALTER TABLE TICKETS ADD CONSTRAINT chk_tickets_price 
  CHECK (price_paid >= 0 AND discount_applied >= 0);

-- Percentage bounds
ALTER TABLE MEMBERSHIP_TYPES ADD CONSTRAINT chk_discount_range 
  CHECK (discount_percentage BETWEEN 0 AND 100);
```

**Temporal Logic Constraints:**

```sql
-- Membership validity
ALTER TABLE MEMBERSHIPS ADD CONSTRAINT chk_membership_dates 
  CHECK (end_date > start_date);

-- Registration before transaction
ALTER TABLE CUSTOMERS ADD CONSTRAINT chk_customer_registration 
  CHECK (registration_date <= CURRENT_DATE);
```

**Derived Value Validation:**

```sql
-- Ensure total_price consistency
ALTER TABLE CONCESSION_SALES ADD CONSTRAINT chk_concession_total 
  CHECK (total_price = quantity * unit_price);
```

---

### 5.5 Referential Integrity Enforcement Strategy

**Cascade Rules by Entity Type:**

| Parent Table | Child Table | ON DELETE | ON UPDATE | Rationale |
|--------------|-------------|-----------|-----------|-----------|
| PEOPLE | MOVIES (director_id) | RESTRICT | CASCADE | Prevent director deletion if movies exist |
| MOVIES | SCREENINGS | CASCADE | CASCADE | Remove screenings if movie withdrawn |
| SCREENING_ROOMS | SEATS | CASCADE | CASCADE | Remove seats if room decommissioned |
| SCREENING_ROOMS | SCREENINGS | RESTRICT | CASCADE | Prevent room deletion with active screenings |
| SCREENINGS | TICKETS | CASCADE | CASCADE | Remove tickets if screening cancelled |
| CUSTOMERS | TICKETS | RESTRICT | CASCADE | Preserve customer for historical analysis |
| SEATS | TICKETS | RESTRICT | CASCADE | Prevent seat deletion with sold tickets |
| EMPLOYEES | TICKETS | RESTRICT | CASCADE | Preserve employee records for audit |
| MEMBERSHIP_TYPES | MEMBERSHIPS | RESTRICT | CASCADE | Prevent tier deletion with active members |

---

## 6. Normalization and Design Justification

### 6.1 Normalization Level Assessment

#### 6.1.1 First Normal Form (1NF) Compliance

**Criteria:**
- ✅ All attributes contain atomic values (no repeating groups or arrays)
- ✅ Each table has a primary key
- ✅ No multi-valued attributes

**Validation:**
- `MOVIE_CAST.role_name` stores single character name (not comma-separated list)
- Genre assignments handled via junction table `MOVIE_GENRES` rather than genre_list column
- Contact information (phone, email) stored as single values per customer

---

#### 6.1.2 Second Normal Form (2NF) Compliance

**Criteria:**
- ✅ Must be in 1NF
- ✅ All non-key attributes fully functionally dependent on entire primary key (no partial dependencies)

**Analysis:**

**Compliant Tables:**
- Tables with surrogate keys (all tables) trivially satisfy 2NF as single-column PKs cannot have partial dependencies

**Potential Violations (if composite keys were used):**

If `MOVIE_CAST` used composite PK `(movie_id, person_id)`:
- `role_name` depends on full key ✅
- If we added `person.birth_date` here, it would depend only on `person_id` (partial dependency) ❌

**Current Design:** No 2NF violations due to surrogate key strategy.

---

#### 6.1.3 Third Normal Form (3NF) Compliance

**Criteria:**
- ✅ Must be in 2NF
- ✅ No transitive dependencies (non-key attributes depend only on PK, not on other non-key attributes)

**Violations Identified:**

**1. CUSTOMERS.total_spent (Intentional Denormalization)**

```
customer_id → total_spent (violates 3NF)
```

- `total_spent` is derivable: `SUM(TICKETS.price_paid) + SUM(CONCESSION_SALES.total_price)`
- Transitive dependency: `customer_id → transactions → total_spent`

**Justification:** Performance optimization for frequent customer segmentation queries; maintained via triggers.

**2. SCREENINGS.available_seats (Intentional Denormalization)**

```
screening_id → available_seats (violates 3NF)
```

- Derivable: `SCREENING_ROOMS.capacity - COUNT(TICKETS where screening_id = X)`
- Transitive dependency: `screening_id → room_id → capacity, screening_id → tickets → sold_count`

**Justification:** Critical for high-frequency availability checks; updated atomically with ticket sales via triggers.

**3. CONCESSION_SALES.total_price (Intentional Denormalization)**

```
sale_id → quantity, unit_price → total_price (violates 3NF)
```

- Derivable: `quantity × unit_price`
- Transitive dependency through intermediate computation

**Justification:** Query simplification; enforced via CHECK constraint or trigger.

**Properly Normalized Examples:**

- `EMPLOYEES.hourly_rate` is NOT a violation even though it relates to `position_id → base_hourly_rate` because employees can have individual rates differing from position baseline
- `MOVIES` language/country stored directly (not via foreign keys to COUNTRIES table) is acceptable denormalization for low-cardinality, stable data

---

#### 6.1.4 Boyce-Codd Normal Form (BCNF) Assessment

**Criteria:** For every non-trivial functional dependency X → Y, X must be a superkey.

**Potential Violations:**

**SEATS Table:**
- Candidate Key: `(room_id, row_letter, seat_number)`
- Actual PK: `seat_id` (surrogate)
- Functional Dependencies:
  - `seat_id → room_id, row_letter, seat_number` ✅ (PK determines all)
  - `(room_id, row_letter, seat_number) → seat_id` ✅ (candidate key determines PK)

**Conclusion:** BCNF satisfied; surrogate key design prevents BCNF violations.

---

### 6.2 Functional Dependency Analysis

#### 6.2.1 Primary Dependencies (PK → Attributes)

```
MOVIES:
  movie_id → {title, description, duration_minutes, release_date, rating, 
               director_id, production_cost, language, country}

CUSTOMERS:
  customer_id → {email, first_name, last_name, phone, birth_date, 
                 registration_date, total_spent}

TICKETS:
  ticket_id → {screening_id, customer_id, seat_id, employee_id, 
               purchase_time, price_paid, payment_method, 
               discount_applied, ticket_status}
```

#### 6.2.2 Candidate Key Dependencies

```
CUSTOMERS:
  email → {customer_id, first_name, last_name, ...}
  (email could serve as primary key; surrogate chosen for stability)

EMPLOYEES:
  email → {employee_id, first_name, last_name, ...}

SCREENING_ROOMS:
  room_name → {room_id, capacity, screen_type, ...}

GENRES:
  genre_name → {genre_id}
```

#### 6.2.3 Multi-Valued Dependencies (Resolved via Junction Tables)

```
MOVIES ↔ GENRES (M:N):
  movie_id →→ genre_id (multi-valued dependency)
  Resolved via MOVIE_GENRES junction table

MOVIES ↔ PEOPLE (M:N via MOVIE_CAST):
  movie_id →→ person_id (multi-valued dependency)
  Resolved with associative attributes (role_name, role_type)
```

---

### 6.3 Design Trade-offs and Justifications

#### 6.3.1 Denormalization Decisions

**Strategic Redundancy:**

| Denormalized Field | Source of Truth | Justification | Maintenance Strategy |
|--------------------|-----------------|---------------|----------------------|
| `CUSTOMERS.total_spent` | Aggregation of TICKETS + CONCESSION_SALES | 95% read, 5% write pattern; frequent segmentation queries | UPDATE trigger on TICKETS/CONCESSION_SALES INSERT |
| `SCREENINGS.available_seats` | ROOMS.capacity - COUNT(TICKETS) | Sub-second availability checks; inventory management | DECREMENT trigger on TICKETS INSERT; recalc on DELETE |
| `CONCESSION_SALES.total_price` | quantity × unit_price | Reporting query simplification | CHECK constraint enforcement |

**Benefits:**
- Query performance optimization (no JOINs or aggregations in hot path)
- Simplified application logic
- Direct indexing on derived values

**Costs:**
- Update anomaly risk (data inconsistency if triggers fail)
- Increased storage footprint (marginal given field sizes)
- Maintenance complexity (trigger debugging)

---

#### 6.3.2 Normalization Decisions

**Genre Separation (GENRES + MOVIE_GENRES):**

*Alternative:* Store genre as VARCHAR in MOVIES (e.g., "Action, Sci-Fi")

**Rejection Rationale:**
- Violates 1NF (multi-valued attribute)
- Complicates genre-based queries (LIKE searches unreliable)
- Prevents genre analytics (e.g., "most popular genre")
- Eliminates controlled vocabulary enforcement

**Membership Type Separation (MEMBERSHIP_TYPES + MEMBERSHIPS):**

*Alternative:* Embed discount_percentage, monthly_fee in MEMBERSHIPS

**Rejection Rationale:**
- Updating tier benefits would require mass UPDATE across all active memberships
- Violates 3NF (tier benefits transitively dependent on membership_type_name)
- Prevents tier comparison analysis
- Complicates tier redefinition

---

## 7. Indexing Strategy and Performance Considerations

### 7.1 Recommended Index Definitions

#### 7.1.1 Primary Key Indexes (Automatic)

All primary keys automatically receive clustered indexes (InnoDB) or unique indexes (MyISAM):

```sql
-- Automatically created
PK_movies (movie_id)
PK_customers (customer_id)
PK_tickets (ticket_id)
-- ... all other tables
```

---

#### 7.1.2 Foreign Key Indexes (Mandatory)

**Critical for Join Performance:**

```sql
CREATE INDEX idx_movies_director ON MOVIES(director_id);
CREATE INDEX idx_movie_cast_movie ON MOVIE_CAST(movie_id);
CREATE INDEX idx_movie_cast_person ON MOVIE_CAST(person_id);
CREATE INDEX idx_movie_genres_movie ON MOVIE_GENRES(movie_id);
CREATE INDEX idx_movie_genres_genre ON MOVIE_GENRES(genre_id);

CREATE INDEX idx_seats_room ON SEATS(room_id);
CREATE INDEX idx_screenings_movie ON SCREENINGS(movie_id);
CREATE INDEX idx_screenings_room ON SCREENINGS(room_id);

CREATE INDEX idx_memberships_customer ON MEMBERSHIPS(customer_id);
CREATE INDEX idx_memberships_type ON MEMBERSHIPS(membership_type_id);

CREATE INDEX idx_tickets_screening ON TICKETS(screening_id);
CREATE INDEX idx_tickets_customer ON TICKETS(customer_id);
CREATE INDEX idx_tickets_seat ON TICKETS(seat_id);
CREATE INDEX idx_tickets_employee ON TICKETS(employee_id);

CREATE INDEX idx_concession_ticket ON CONCESSION_SALES(ticket_id);
CREATE INDEX idx_concession_item ON CONCESSION_SALES(item_id);
CREATE INDEX idx_concession_employee ON CONCESSION_SALES(employee_id);

CREATE INDEX idx_employees_position ON EMPLOYEES(position_id);
```

**Rationale:** Foreign key indexes prevent table scans during JOIN operations and accelerate referential integrity checks.

---

#### 7.1.3 Unique Constraint Indexes

```sql
CREATE UNIQUE INDEX uk_customers_email ON CUSTOMERS(email);
CREATE UNIQUE INDEX uk_employees_email ON EMPLOYEES(email);
CREATE UNIQUE INDEX uk_genres_name ON GENRES(genre_name);
CREATE UNIQUE INDEX uk_membership_types_name ON MEMBERSHIP_TYPES(type_name);
CREATE UNIQUE INDEX uk_rooms_name ON SCREENING_ROOMS(room_name);
CREATE UNIQUE INDEX uk_positions_name ON POSITIONS(position_name);

-- Composite unique indexes
CREATE UNIQUE INDEX uk_seats_location 
  ON SEATS(room_id, row_letter, seat_number);

CREATE UNIQUE INDEX uk_movie_genres 
  ON MOVIE_GENRES(movie_id, genre_id);

CREATE UNIQUE INDEX uk_tickets_seat_screening 
  ON TICKETS(screening_id, seat_id);
```

---

#### 7.1.4 Query-Optimized Indexes

**Temporal Queries:**

```sql
-- Screening schedule lookups
CREATE INDEX idx_screenings_time ON SCREENINGS(screening_time);

-- Transaction date range queries
CREATE INDEX idx_tickets_purchase_time ON TICKETS(purchase_time);
CREATE INDEX idx_concession_sale_time ON CONCESSION_SALES(sale_time);

-- Customer registration cohort analysis
CREATE INDEX idx_customers_registration ON CUSTOMERS(registration_date);
```

**Search and Filter Indexes:**

```sql
-- Movie search by title
CREATE INDEX idx_movies_title ON MOVIES(title);

-- Customer lookup by email (already covered by UNIQUE index)

-- Active screening filtering
CREATE INDEX idx_screenings_type ON SCREENINGS(screening_type);

-- Employee status filtering
CREATE INDEX idx_employees_status ON EMPLOYEES(status);

-- Membership status queries
CREATE INDEX idx_memberships_status ON MEMBERSHIPS(status);
```

---

#### 7.1.5 Composite Indexes for Complex Queries

**Double-Booking Prevention:**

```sql
-- Check room availability at specific time
CREATE INDEX idx_screenings_room_time 
  ON SCREENINGS(room_id, screening_time);
```

**Customer Transaction History:**

```sql
-- Retrieve all purchases by customer chronologically
CREATE INDEX idx_tickets_customer_time 
  ON TICKETS(customer_id, purchase_time DESC);
```

**Revenue Analysis by Movie:**

```sql
-- Aggregate ticket sales per movie
CREATE INDEX idx_tickets_screening_price 
  ON TICKETS(screening_id, price_paid);
```

**Employee Performance Tracking:**

```sql
-- Sales attribution by employee and date
CREATE INDEX idx_tickets_employee_time 
  ON TICKETS(employee_id, purchase_time);

CREATE INDEX idx_concession_employee_time 
  ON CONCESSION_SALES(employee_id, sale_time);
```

---

### 7.2 Covering Indexes for Read-Heavy Queries

**Dashboard Statistics (Most Frequent Query):**

```sql
-- Total revenue by screening
CREATE INDEX idx_tickets_covering 
  ON TICKETS(screening_id, price_paid, purchase_time) 
  INCLUDE (customer_id, ticket_status);
```

**Membership Revenue Calculation:**

```sql
-- Active memberships by type
CREATE INDEX idx_memberships_covering 
  ON MEMBERSHIPS(membership_type_id, status, end_date) 
  INCLUDE (loyalty_points);
```

---

### 7.3 Performance Considerations

#### 7.3.1 Expected Data Volumes

**High-Volume Tables (requiring partition consideration at scale):**

- `TICKETS`: 500-2000 transactions/day × 365 days = 182K-730K rows/year
- `CONCESSION_SALES`: 1000-4000 transactions/day = 365K-1.46M rows/year
- `SCREENINGS`: 30-50 screenings/day × 365 = 11K-18K rows/year

**Medium-Volume Tables:**
- `CUSTOMERS`: 5K-50K active customers
- `SEATS`: 500-2000 seats across all rooms (static)

**Low-Volume Tables:**
- `MOVIES`: 200-500 films in active catalog
- `EMPLOYEES`: 20-100 staff members
- `SCREENING_ROOMS`: 5-15 theaters

#### 7.3.2 Query Pattern Analysis

**Read-Heavy Operations (95%+ reads):**
- Screening schedule display
- Seat availability checks
- Movie catalog browsing
- Customer transaction history

**Write-Heavy Operations:**
- Ticket purchase transactions (peak during evening/weekend)
- Concession sales (coincident with screenings)

**Optimization Strategy:**
- Denormalized fields (`available_seats`, `total_spent`) reduce JOIN overhead
- Covering indexes eliminate table lookups for dashboard queries
- Temporal partitioning for `TICKETS` and `CONCESSION_SALES` (e.g., monthly partitions with automatic archival)

---

## 8. Security and Access Control Implications

### 8.1 Sensitive Data Classification

**Personally Identifiable Information (PII):**

| Table | Columns | Sensitivity Level | Protection Requirement |
|-------|---------|-------------------|------------------------|
| CUSTOMERS | email, phone, birth_date | HIGH | Encryption at rest; restricted access |
| EMPLOYEES | email, hourly_rate | HIGH | Role-based access; HR-only visibility |

**Financial Data:**

| Table | Columns | Sensitivity Level | Protection Requirement |
|-------|---------|-------------------|------------------------|
| TICKETS | price_paid, payment_method | MEDIUM | Encrypted transmission; audit logging |
| CONCESSION_SALES | total_price | MEDIUM | Financial audit trail |
| CUSTOMERS | total_spent | MEDIUM | Aggregated data; less sensitive than transactions |

**Business Intelligence:**

| Table | Columns | Sensitivity Level | Protection Requirement |
|-------|---------|-------------------|------------------------|
| MOVIES | production_cost | LOW-MEDIUM | Competitive intelligence; management-only |
| CONCESSION_ITEMS | cost | MEDIUM | Supplier pricing; restricted access |

---

### 8.2 Authentication and Authorization

**Missing Schema Elements (Intentional Omission):**

The schema deliberately excludes authentication tables (`USERS`, `ROLES`, `PERMISSIONS`) under the assumption of:
1. External identity provider integration (OAuth, SAML)
2. Separation of concerns (authentication handled by application layer)
3. Customer/Employee distinction (customers authenticate via email/external; employees via separate HR system)

**Recommended Security Architecture:**

```
Application Layer (FastAPI):
  ├── JWT-based authentication
  ├── CUSTOMERS.email as principal identifier
  └── EMPLOYEES.email as staff principal

Database Layer:
  ├── MySQL GRANT system for role-based access
  ├── Separate schemas: customer_facing, staff_operations, admin_analytics
  └── Row-level security policies (future consideration)
```

---

### 8.3 Role-Based Access Control (RBAC) Design

**Recommended Database Roles:**

**1. Public Role (Unauthenticated)**
```sql
GRANT SELECT ON MOVIES TO role_public;
GRANT SELECT ON GENRES TO role_public;
GRANT SELECT ON SCREENINGS TO role_public;
GRANT SELECT ON SCREENING_ROOMS TO role_public;
```

**2. Customer Role (Authenticated Patron)**
```sql
GRANT SELECT ON MOVIES, GENRES, SCREENINGS TO role_customer;
GRANT INSERT ON TICKETS TO role_customer;
GRANT INSERT ON CONCESSION_SALES TO role_customer;
GRANT SELECT ON CUSTOMERS TO role_customer 
  WHERE customer_id = CURRENT_USER();
GRANT UPDATE (phone, birth_date) ON CUSTOMERS TO role_customer;
```

**3. Cashier Role (Point-of-Sale Staff)**
```sql
GRANT SELECT ON MOVIES, SCREENINGS, SEATS, CUSTOMERS TO role_cashier;
GRANT INSERT, UPDATE ON TICKETS TO role_cashier;
GRANT INSERT ON CONCESSION_SALES TO role_cashier;
GRANT SELECT, UPDATE ON CONCESSION_ITEMS TO role_cashier;
```

**4. Manager Role (Operational Management)**
```sql
GRANT ALL ON MOVIES, SCREENINGS, SCREENING_ROOMS TO role_manager;
GRANT SELECT ON TICKETS, CONCESSION_SALES TO role_manager;
GRANT SELECT, UPDATE ON EMPLOYEES TO role_manager;
GRANT SELECT ON ALL VIEWS TO role_manager;
```

**5. Admin Role (System Administrator)**
```sql
GRANT ALL PRIVILEGES ON cinema_db.* TO role_admin;
```

---

### 8.4 Audit Logging Strategy

**Recommended Audit Tables (Not in Current Schema):**

```sql
CREATE TABLE AUDIT_LOG (
  audit_id BIGINT PRIMARY KEY AUTO_INCREMENT,
  table_name VARCHAR(50) NOT NULL,
  record_id INT NOT NULL,
  action ENUM('INSERT', 'UPDATE', 'DELETE') NOT NULL,
  user_id INT,  -- CUSTOMERS or EMPLOYEES
  user_type ENUM('customer', 'employee', 'system'),
  changed_fields JSON,  -- Before/after values
  ip_address VARCHAR(45),
  timestamp DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX idx_audit_table_record (table_name, record_id),
  INDEX idx_audit_timestamp (timestamp)
);
```

**Trigger-Based Auditing for Sensitive Operations:**

```sql
-- Audit ticket refunds
CREATE TRIGGER trg_audit_ticket_refund
AFTER UPDATE ON TICKETS
FOR EACH ROW
WHEN (NEW.ticket_status = 'refunded' AND OLD.ticket_status != 'refunded')
BEGIN
  INSERT INTO AUDIT_LOG (table_name, record_id, action, user_type, changed_fields)
  VALUES ('TICKETS', NEW.ticket_id, 'UPDATE', 'employee', 
          JSON_OBJECT('status', OLD.ticket_status, 'new_status', NEW.ticket_status));
END;
```

---

## 9. Scalability and Maintainability Analysis

### 9.1 Horizontal Scaling Considerations

**Read Replica Strategy:**

Given the 95% read workload, the architecture supports:

1. **Master-Slave Replication:**
   - Master: Handles all writes (TICKETS, CONCESSION_SALES, CUSTOMERS)
   - Slaves: Handle read queries (movie browsing, schedule display, reporting)
   - Application-level read/write splitting in connection pool

2. **Functional Partitioning:**
   - Database 1: Content catalog (MOVIES, GENRES, PEOPLE) - mostly static
   - Database 2: Transactions (TICKETS, CONCESSION_SALES) - high write volume
   - Database 3: Customer data (CUSTOMERS, MEMBERSHIPS) - moderate updates

**Challenges:**
- Distributed transactions (e.g., updating `CUSTOMERS.total_spent` while inserting `TICKETS`)
- Cross-database JOIN limitations
- Eventual consistency trade-offs

---

### 9.2 Vertical Scaling Opportunities

**Table-Level Partitioning:**

```sql
-- Partition TICKETS by purchase date (monthly)
ALTER TABLE TICKETS
PARTITION BY RANGE (YEAR(purchase_time) * 100 + MONTH(purchase_time)) (
  PARTITION p202401 VALUES LESS THAN (202402),
  PARTITION p202402 VALUES LESS THAN (202403),
  ...
  PARTITION p_future VALUES LESS THAN MAXVALUE
);

-- Partition CONCESSION_SALES by sale date
ALTER TABLE CONCESSION_SALES
PARTITION BY RANGE (YEAR(sale_time) * 100 + MONTH(sale_time)) (...);
```

**Benefits:**
- Partition pruning accelerates date-range queries
- Archival simplification (drop old partitions)
- Parallel query execution

---

### 9.3 Schema Evolution and Migration Readiness

**Forward Compatibility Considerations:**

**1. Adding New Screening Formats (e.g., "VR", "4DX"):**
- No schema change required; `SCREENINGS.screening_type` VARCHAR accommodates new values
- Alternative: Migrate to `SCREENING_TYPES` lookup table for controlled vocabulary

**2. Multi-Currency Support:**
- Add `currency_code VARCHAR(3)` to `TICKETS`, `CONCESSION_SALES`
- Add `exchange_rate DECIMAL(10,4)` for historical conversion
- Migrate existing records: `UPDATE SET currency_code = 'USD'`

**3. Dynamic Pricing (Surge/Off-Peak):**
- Current schema supports via `SCREENINGS.base_price` variance
- Enhancement: Add `PRICING_RULES` table with time-of-day multipliers

**4. Multi-Location Support (Cinema Chain):**
- Add `LOCATIONS` table
- Migrate `SCREENING_ROOMS` to include `location_id` foreign key
- Partition data by location for geo-distributed databases

---

### 9.4 Backward Compatibility Strategies

**Non-Breaking Changes:**
- Adding nullable columns (e.g., `CUSTOMERS.preferred_language VARCHAR(10)`)
- Adding new tables (e.g., `LOYALTY_REDEMPTIONS`)
- Adding indexes

**Breaking Changes (Require Application Updates):**
- Renaming columns: Use database views as compatibility shim
- Changing data types: Deploy staged migration with dual-write period
- Removing columns: Deprecate first, then remove after application migration

**Example Migration Path (Adding Online Booking Support):**

```sql
-- Phase 1: Add new columns (backward compatible)
ALTER TABLE TICKETS ADD COLUMN booking_source VARCHAR(20) DEFAULT 'in_person';
ALTER TABLE TICKETS ADD COLUMN booking_reference VARCHAR(50) UNIQUE;

-- Phase 2: Application deployment supports new fields
-- (Applications write to new columns but don't require them)

-- Phase 3: Backfill historical data
UPDATE TICKETS SET booking_source = 'in_person' WHERE booking_source IS NULL;

-- Phase 4: Enforce constraints
ALTER TABLE TICKETS MODIFY booking_source VARCHAR(20) NOT NULL;
```

---

### 9.5 Modularity and Extensibility

**Subsystem Independence:**

The schema exhibits **loose coupling** between subsystems:

1. **Content Layer** (MOVIES, PEOPLE, GENRES) can be independently updated without impacting transaction processing
2. **Infrastructure Layer** (SCREENING_ROOMS, SEATS) represents static configuration
3. **Transaction Layer** (TICKETS, CONCESSION_SALES) references but doesn't modify content/infrastructure

**Extension Points:**

**1. Promotions and Discounting System:**
```sql
CREATE TABLE PROMOTIONS (
  promotion_id INT PRIMARY KEY,
  promotion_code VARCHAR(50) UNIQUE NOT NULL,
  discount_type ENUM('percentage', 'fixed_amount'),
  discount_value DECIMAL(6,2),
  valid_from DATE,
  valid_until DATE,
  applicable_to ENUM('tickets', 'concessions', 'both')
);

CREATE TABLE PROMOTION_USAGE (
  usage_id INT PRIMARY KEY,
  promotion_id INT,
  ticket_id INT,
  concession_sale_id INT,
  applied_discount DECIMAL(6,2),
  FOREIGN KEY (promotion_id) REFERENCES PROMOTIONS(promotion_id)
);
```

**2. Reservations System (Pre-Purchase Hold):**
```sql
CREATE TABLE RESERVATIONS (
  reservation_id INT PRIMARY KEY,
  screening_id INT,
  seat_id INT,
  customer_id INT,
  reservation_time DATETIME NOT NULL,
  expiration_time DATETIME NOT NULL,
  status ENUM('active', 'converted', 'expired'),
  FOREIGN KEY (screening_id, seat_id) REFERENCES TICKETS(screening_id, seat_id) 
    ON DELETE CASCADE,
  INDEX idx_reservations_expiration (expiration_time, status)
);
```

**3. Reviews and Ratings System:**
```sql
CREATE TABLE MOVIE_REVIEWS (
  review_id INT PRIMARY KEY,
  movie_id INT,
  customer_id INT,
  rating TINYINT CHECK (rating BETWEEN 1 AND 5),
  review_text TEXT,
  review_date DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (movie_id) REFERENCES MOVIES(movie_id),
  FOREIGN KEY (customer_id) REFERENCES CUSTOMERS(customer_id),
  UNIQUE KEY uk_customer_movie_review (customer_id, movie_id)
);
```

---

## 10. Data Flow and Operational Workflow Description

### 10.1 Primary Business Workflows

#### 10.1.1 Workflow: Movie Acquisition and Scheduling

**Sequence Diagram (Conceptual):**

```
Content Manager → MOVIES (INSERT)
                → MOVIE_CAST (INSERT for each actor)
                → MOVIE_GENRES (INSERT for each genre)
                
Schedule Manager → SCREENINGS (INSERT)
                   ├─ Validate: movie_id EXISTS in MOVIES
                   ├─ Validate: room_id EXISTS in SCREENING_ROOMS
                   ├─ Validate: No time conflict (room_id, screening_time)
                   └─ Initialize: available_seats = SCREENING_ROOMS.capacity
```

**Database Operations:**

1. **Content Ingestion:**
```sql
BEGIN TRANSACTION;

INSERT INTO PEOPLE (first_name, last_name, nationality)
VALUES ('Denis', 'Villeneuve', 'Canadian');
SET @director_id = LAST_INSERT_ID();

INSERT INTO MOVIES (title, duration_minutes, rating, director_id, release_date, language, country)
VALUES ('Dune: Part Two', 166, 'PG-13', @director_id, '2024-03-01', 'English', 'USA');
SET @movie_id = LAST_INSERT_ID();

INSERT INTO MOVIE_GENRES (movie_id, genre_id)
VALUES (@movie_id, (SELECT genre_id FROM GENRES WHERE genre_name = 'Sci-Fi'));

COMMIT;
```

2. **Screening Scheduling:**
```sql
BEGIN TRANSACTION;

-- Validate no conflict
SELECT screening_id FROM SCREENINGS
WHERE room_id = 2 
  AND screening_time BETWEEN '2024-03-15 19:00:00' AND '2024-03-15 22:00:00'
FOR UPDATE;  -- Lock to prevent race conditions

-- If no conflict:
INSERT INTO SCREENINGS (movie_id, room_id, screening_time, base_price, screening_type, available_seats)
VALUES (@movie_id, 2, '2024-03-15 19:30:00', 15.00, 'IMAX',
        (SELECT capacity FROM SCREENING_ROOMS WHERE room_id = 2));

COMMIT;
```

---

#### 10.1.2 Workflow: Ticket Purchase Transaction

**Sequence Diagram:**

```
Customer → API: Select screening + seat
API → SCREENINGS: Check available_seats > 0
API → TICKETS: Check seat not already sold for screening
API → CUSTOMERS: Retrieve customer_id (or create new)
API → MEMBERSHIPS: Check active membership for discount
API → TICKETS: INSERT with calculated price
API → SCREENINGS: DECREMENT available_seats
API → CUSTOMERS: INCREMENT total_spent
```

**Atomic Transaction:**

```sql
BEGIN TRANSACTION;

-- 1. Lock screening row
SELECT available_seats FROM SCREENINGS
WHERE screening_id = 123
FOR UPDATE;

-- 2. Verify seat availability
SELECT seat_id FROM TICKETS
WHERE screening_id = 123 AND seat_id = 456
FOR UPDATE;  -- Should return empty set

-- 3. Calculate price (with membership discount)
SET @base_price = (SELECT base_price FROM SCREENINGS WHERE screening_id = 123);
SET @discount_pct = COALESCE(
  (SELECT mt.discount_percentage 
   FROM MEMBERSHIPS m
   JOIN MEMBERSHIP_TYPES mt ON m.membership_type_id = mt.membership_type_id
   WHERE m.customer_id = 789 AND m.status = 'active'
   LIMIT 1),
  0
);
SET @discount_amount = @base_price * @discount_pct / 100;
SET @final_price = @base_price - @discount_amount;

-- 4. Insert ticket
INSERT INTO TICKETS (screening_id, customer_id, seat_id, employee_id, 
                     price_paid, payment_method, discount_applied, ticket_status)
VALUES (123, 789, 456, 5, @final_price, 'credit_card', @discount_amount, 'confirmed');

-- 5. Update denormalized fields (via triggers or explicit)
UPDATE SCREENINGS 
SET available_seats = available_seats - 1
WHERE screening_id = 123;

UPDATE CUSTOMERS
SET total_spent = total_spent + @final_price
WHERE customer_id = 789;

-- 6. Update loyalty points
UPDATE MEMBERSHIPS
SET loyalty_points = loyalty_points + FLOOR(@final_price)
WHERE customer_id = 789 AND status = 'active';

COMMIT;
```

**Failure Scenarios:**

- **Seat already sold:** Transaction aborts at step 2 (SELECT FOR UPDATE detects conflict)
- **Insufficient seats:** Application-level check before transaction
- **Payment failure:** Transaction rolled back, no database changes persist

---

#### 10.1.3 Workflow: Concession Sale

**Bundled with Ticket:**

```sql
BEGIN TRANSACTION;

-- After ticket purchase (ticket_id = 999):
INSERT INTO CONCESSION_SALES (ticket_id, item_id, employee_id, quantity, unit_price, total_price, sale_time)
VALUES 
  (999, 12, 5, 1, 8.50, 8.50, CURRENT_TIMESTAMP),  -- Large popcorn
  (999, 24, 5, 1, 5.00, 5.00, CURRENT_TIMESTAMP);  -- Coca-Cola

-- Update customer lifetime value
UPDATE CUSTOMERS
SET total_spent = total_spent + 13.50
WHERE customer_id = (SELECT customer_id FROM TICKETS WHERE ticket_id = 999);

-- Decrement inventory
UPDATE CONCESSION_ITEMS SET stock_quantity = stock_quantity - 1 WHERE item_id = 12;
UPDATE CONCESSION_ITEMS SET stock_quantity = stock_quantity - 1 WHERE item_id = 24;

COMMIT;
```

**Standalone Concession Purchase:**

```sql
-- ticket_id is NULL for walk-in concession sales
INSERT INTO CONCESSION_SALES (ticket_id, item_id, employee_id, quantity, unit_price, total_price)
VALUES (NULL, 12, 5, 2, 8.50, 17.00);
```

---

#### 10.1.4 Workflow: Membership Enrollment

```sql
BEGIN TRANSACTION;

-- Customer selects "Gold" tier
SET @type_id = (SELECT membership_type_id FROM MEMBERSHIP_TYPES WHERE type_name = 'Gold');
SET @monthly_fee = (SELECT monthly_fee FROM MEMBERSHIP_TYPES WHERE membership_type_id = @type_id);

INSERT INTO MEMBERSHIPS (customer_id, membership_type_id, start_date, end_date, status, loyalty_points)
VALUES (789, @type_id, CURRENT_DATE, DATE_ADD(CURRENT_DATE, INTERVAL 1 YEAR), 'active', 0);

-- Process initial payment (separate payment processing system)
-- Update customer record
UPDATE CUSTOMERS
SET total_spent = total_spent + (@monthly_fee * 12)
WHERE customer_id = 789;

COMMIT;
```

---

### 10.2 Reporting and Analytics Workflows

#### 10.2.1 Daily Revenue Report

```sql
SELECT 
  DATE(t.purchase_time) AS report_date,
  COUNT(DISTINCT t.ticket_id) AS tickets_sold,
  SUM(t.price_paid) AS ticket_revenue,
  COALESCE(SUM(cs.total_price), 0) AS concession_revenue,
  SUM(t.price_paid) + COALESCE(SUM(cs.total_price), 0) AS total_revenue,
  SUM(t.discount_applied) AS total_discounts,
  COUNT(DISTINCT t.customer_id) AS unique_customers,
  COUNT(DISTINCT t.screening_id) AS screenings_with_sales
FROM TICKETS t
LEFT JOIN CONCESSION_SALES cs ON t.ticket_id = cs.ticket_id
WHERE t.purchase_time >= CURRENT_DATE
  AND t.ticket_status != 'refunded'
GROUP BY DATE(t.purchase_time);
```

---

#### 10.2.2 Movie Performance Analysis

```sql
SELECT 
  m.title,
  m.production_cost,
  COUNT(DISTINCT s.screening_id) AS total_screenings,
  COUNT(t.ticket_id) AS tickets_sold,
  SUM(t.price_paid) AS gross_revenue,
  SUM(t.price_paid) - m.production_cost AS net_profit,
  ROUND(AVG((SELECT capacity FROM SCREENING_ROOMS sr WHERE sr.room_id = s.room_id) - s.available_seats) * 100.0 / 
        AVG((SELECT capacity FROM SCREENING_ROOMS sr WHERE sr.room_id = s.room_id)), 2) AS avg_occupancy_pct
FROM MOVIES m
LEFT JOIN SCREENINGS s ON m.movie_id = s.movie_id
LEFT JOIN TICKETS t ON s.screening_id = t.screening_id
WHERE s.screening_time >= DATE_SUB(CURRENT_DATE, INTERVAL 30 DAY)
GROUP BY m.movie_id, m.title, m.production_cost
ORDER BY gross_revenue DESC;
```

---

#### 10.2.3 Customer Segmentation (RFM Analysis)

```sql
-- Recency, Frequency, Monetary segmentation
SELECT 
  c.customer_id,
  c.email,
  c.total_spent AS monetary,
  COUNT(t.ticket_id) AS frequency,
  DATEDIFF(CURRENT_DATE, MAX(t.purchase_time)) AS recency_days,
  CASE 
    WHEN COUNT(t.ticket_id) >= 10 AND c.total_spent >= 500 THEN 'VIP'
    WHEN COUNT(t.ticket_id) >= 5 AND c.total_spent >= 200 THEN 'Loyal'
    WHEN DATEDIFF(CURRENT_DATE, MAX(t.purchase_time)) <= 30 THEN 'Active'
    WHEN DATEDIFF(CURRENT_DATE, MAX(t.purchase_time)) > 90 THEN 'At Risk'
    ELSE 'Occasional'
  END AS segment
FROM CUSTOMERS c
LEFT JOIN TICKETS t ON c.customer_id = t.customer_id
GROUP BY c.customer_id, c.email, c.total_spent
HAVING COUNT(t.ticket_id) > 0;
```

---

### 10.3 Scheduled Maintenance Operations

#### 10.3.1 Membership Expiration Processing (Daily Cron Job)

```sql
-- Expire memberships past end_date
UPDATE MEMBERSHIPS
SET status = 'expired'
WHERE end_date < CURRENT_DATE 
  AND status = 'active';

-- Notification query (feed to email service)
SELECT 
  c.email,
  c.first_name,
  m.end_date
FROM MEMBERSHIPS m
JOIN CUSTOMERS c ON m.customer_id = c.customer_id
WHERE m.end_date BETWEEN CURRENT_DATE AND DATE_ADD(CURRENT_DATE, INTERVAL 7 DAY)
  AND m.status = 'active';
```

---

#### 10.3.2 Screening Availability Recalculation (Integrity Check)

```sql
-- Recalculate available_seats in case of trigger failures
UPDATE SCREENINGS s
SET available_seats = (
  SELECT sr.capacity - COALESCE(COUNT(t.ticket_id), 0)
  FROM SCREENING_ROOMS sr
  LEFT JOIN TICKETS t ON t.screening_id = s.screening_id AND t.ticket_status != 'refunded'
  WHERE sr.room_id = s.room_id
  GROUP BY sr.capacity
)
WHERE s.screening_time >= CURRENT_DATE;
```

---

#### 10.3.3 Historical Data Archival (Monthly)

```sql
-- Archive old screenings and tickets to separate table
CREATE TABLE TICKETS_ARCHIVE LIKE TICKETS;

INSERT INTO TICKETS_ARCHIVE
SELECT * FROM TICKETS
WHERE purchase_time < DATE_SUB(CURRENT_DATE, INTERVAL 2 YEAR);

DELETE FROM TICKETS
WHERE purchase_time < DATE_SUB(CURRENT_DATE, INTERVAL 2 YEAR);

-- Vacuum/optimize tables
OPTIMIZE TABLE TICKETS;
OPTIMIZE TABLE CONCESSION_SALES;
```

---

## 11. Summary of Architectural Strengths

### 11.1 Design Quality Assessment

#### 11.1.1 Strengths

**1. Comprehensive Business Logic Coverage**
- Schema captures all critical cinema operations: content management, scheduling, transactions, customer relationship management, and workforce tracking
- No obvious missing entities for core business functions
- Clear separation of concerns between subsystems

**2. Referential Integrity Robustness**
- Extensive use of foreign key constraints prevents orphaned records
- Well-defined cardinality relationships with appropriate participation constraints
- Composite unique constraints prevent logical duplicates (seat double-booking, genre duplication)

**3. Normalization with Pragmatic Denormalization**
- Adheres to 3NF for most entities, preventing update anomalies
- Strategic denormalization (total_spent, available_seats) justified by performance requirements
- Junction tables properly resolve many-to-many relationships

**4. Scalability Foundations**
- Surrogate keys throughout enable efficient indexing and future partitioning
- Temporal data (timestamps) supports time-series partitioning strategies
- Stateless transaction design (no session tables) facilitates horizontal scaling

**5. Audit Trail Completeness**
- Employee attribution on all transactions supports accountability
- Timestamp tracking on purchases enables forensic analysis
- Ticket status field preserves refund/cancellation history

**6. Extensibility**
- VARCHAR fields for enumerated types (screening_type, payment_method) allow new values without schema changes
- Clear extension points for loyalty programs, promotions, online booking
- Modular subsystem design permits independent evolution

---

#### 11.1.2 Identified Weaknesses

**1. Missing Multi-Tenancy Support**
- No `LOCATIONS` table to support cinema chain operations
- Room names and seat identifiers not scoped to location
- **Impact:** Schema redesign required for expansion beyond single location

**2. Limited Historical Price Tracking**
- `CONCESSION_ITEMS.price` overwritten on updates, losing historical context
- `SCREENINGS.base_price` not versioned
- **Impact:** Inability to analyze price elasticity over time

**3. Absence of Formal Audit Logging**
- No `AUDIT_LOG` table for tracking data modifications
- Reliance on application-level logging for security events
- **Impact:** Compliance gaps for PCI-DSS, GDPR right-to-explanation requirements

**4. Weak Temporal Integrity Constraints**
- No CHECK constraint preventing screening time overlaps in same room
- No validation that screening_time + movie.duration doesn't exceed room availability
- **Impact:** Application must enforce business rules; risk of data anomalies

**5. Incomplete Customer Data Model**
- Missing address information (billing/shipping for online sales)
- No opt-in/opt-out preferences for marketing communications
- No data privacy consent tracking (GDPR compliance gap)
- **Impact:** Limited personalization capabilities; regulatory risk

**6. Denormalization Maintenance Burden**
- `total_spent`, `available_seats`, `total_price` require trigger-based synchronization
- No versioning strategy for handling concurrent updates
- **Impact:** Potential data inconsistency if triggers disabled or fail

---

### 11.2 Structural Consistency Evaluation

**Naming Conventions:** Excellent
- Consistent table naming (UPPERCASE, plural nouns)
- Clear column naming (lowercase_with_underscores)
- Predictable primary key naming (table_name_id)

**Data Type Consistency:** Good
- Money values uniformly DECIMAL(appropriate precision)
- Dates vs. DATETIME appropriately distinguished
- Boolean flags consistently implemented

**Constraint Naming:** Needs Improvement
- Foreign keys not explicitly named (rely on auto-generation)
- Recommendation: Adopt fk_childtable_parenttable convention

**Index Strategy:** Well-Planned
- All foreign keys indexed
- Temporal columns indexed for range queries
- Composite indexes for frequent join patterns

---

### 11.3 Data Integrity Robustness

**Primary Key Coverage:** Complete (all tables have PKs)

**Foreign Key Enforcement:** Comprehensive
- All relationships explicitly defined
- Cascading rules logically sound

**Unique Constraints:** Adequate
- Natural keys (emails, names) enforced where appropriate
- Composite uniqueness prevents logical duplicates

**Check Constraints:** Partial
- Positive value checks present (prices, quantities)
- Missing: temporal logic (start < end dates), screening overlap prevention
- Recommendation: Add application-level validation triggers

**Nullability Discipline:** Strong
- Required fields marked NOT NULL
- Optional fields appropriately nullable with clear semantics

---

### 11.4 Maintainability Analysis

**Schema Clarity:** Excellent
- Self-documenting table/column names
- Clear entity relationships
- Minimal cryptic abbreviations

**Migration Friendliness:** Good
- Surrogate keys simplify foreign key updates
- Nullable columns facilitate incremental rollouts
- No circular dependencies

**Documentation Support:** Improvable
- Schema lacks inline comments (COMMENT ON TABLE/COLUMN)
- No data dictionary included
- Recommendation: Add metadata tables documenting business rules

**Testing Harness:** Absent
- No sample data scripts
- No constraint validation test cases
- Recommendation: Develop comprehensive seed data for development environments

---

### 11.5 Overall Architecture Grade

**Assessment Matrix:**

| Criterion | Grade | Justification |
|-----------|-------|---------------|
| **Functional Completeness** | A | Covers all core cinema operations comprehensively |
| **Normalization Discipline** | A- | Excellent 3NF compliance with justified exceptions |
| **Referential Integrity** | A | Robust foreign key enforcement throughout |
| **Scalability Design** | B+ | Strong foundations; lacks multi-location support |
| **Security Posture** | B | Good role separation; missing audit logging |
| **Extensibility** | A- | Clear extension points; some rigid design elements |
| **Maintainability** | B+ | Clean design; documentation gaps |
| **Performance Optimization** | A | Strategic denormalization and comprehensive indexing |

**Overall Grade: A- (Excellent with Minor Improvements Needed)**

---

### 11.6 Recommended Enhancements

**High Priority:**

1. **Add Audit Logging Infrastructure**
   - Create `AUDIT_LOG` table with trigger-based population
   - Track all modifications to financial and PII data

2. **Implement Temporal Overlap Prevention**
   - Add CHECK constraint or trigger preventing screening conflicts
   - Validate seat availability before ticket insertion

3. **Enhance Multi-Location Readiness**
   - Add `LOCATIONS` table
   - Scope `SCREENING_ROOMS` and operations to locations

**Medium Priority:**

4. **Historical Price Tracking**
   - Create `PRICE_HISTORY` tables for items and screenings
   - Maintain current price in main table for performance

5. **Customer Privacy Compliance**
   - Add `DATA_CONSENT` table tracking GDPR consents
   - Implement data retention policies

6. **Promotions System**
   - Add `PROMOTIONS` and `PROMOTION_USAGE` tables
   - Enable flexible discount campaigns

**Low Priority:**

7. **Enhanced Reporting Views**
   - Materialize complex analytical queries as views
   - Consider materialized views for dashboard KPIs

8. **Schema Metadata**
   - Add COMMENT ON statements for all tables/columns
   - Generate data dictionary from metadata

---

---

## 12. Conclusion

The Cinema Management System Database represents a **professionally architected relational database** suitable for production deployment in a single-location cinema facility. The schema demonstrates:

- **Strong adherence to normalization principles** with pragmatic performance-driven exceptions
- **Comprehensive entity-relationship modeling** capturing complex business logic
- **Robust data integrity enforcement** through constraints and foreign keys
- **Scalability foundations** via surrogate keys, indexing strategy, and partitioning readiness
- **Clear operational workflows** supporting transactional processing and analytical reporting

The architecture successfully balances **theoretical database design rigor** with **practical operational requirements**, positioning the system for reliable operation in a high-transaction cinema environment while maintaining extensibility for future business needs.

**Primary Achievement:** The schema provides a **complete, normalized, and performant foundation** for cinema operations, requiring only incremental enhancements (audit logging, multi-location support) to achieve enterprise-grade robustness.

---

**Document Metadata:**
- **Schema Version:** 1.0
- **Documentation Date:** January 2026
- **Author Role:** Database Student
- **Review Status:** Academic Technical Review
- **Normalization Level:** Third Normal Form (3NF) with Strategic Denormalization
- **Target Deployment:** MSSQL

---

**END OF TECHNICAL DOCUMENTATION**