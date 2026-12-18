# Data Model

<!-- sdlc:auto:start entities -->
### users

| Field | Type | PK | FK | Nullable |
|---|---|---|---|---|
| id | uuid | True | — | False |
| email | citext | False | — | False |
| password_hash | text | False | — | False |
| locale | varchar(16) | False | — | True |
| theme_preference | varchar(8) | False | — | True |
| created_at | timestamptz | False | — | False |

### sessions

| Field | Type | PK | FK | Nullable |
|---|---|---|---|---|
| id | uuid | True | — | False |
| user_id | uuid | False | users.id | False |
| token_hash | text | False | — | False |
| expires_at | timestamptz | False | — | False |
| revoked_at | timestamptz | False | — | True |
| created_at | timestamptz | False | — | False |

### list_values

| Field | Type | PK | FK | Nullable |
|---|---|---|---|---|
| id | uuid | True | — | False |
| user_id | uuid | False | users.id | False |
| kind | varchar(16) | False | — | False |
| value | varchar(80) | False | — | False |
| is_custom | boolean | False | — | False |

### items

| Field | Type | PK | FK | Nullable |
|---|---|---|---|---|
| id | uuid | True | — | False |
| user_id | uuid | False | users.id | False |
| name | varchar(120) | False | — | False |
| category | varchar(80) | False | — | False |
| unit | varchar(40) | False | — | False |
| storage_location | varchar(80) | False | — | False |
| on_hand_quantity | numeric(12,3) | False | — | False |
| minimum_stock | numeric(12,3) | False | — | False |
| purchase_date | date | False | — | True |
| expiry_date | date | False | — | True |
| cost | numeric(12,2) | False | — | True |
| is_archived | boolean | False | — | False |
| created_at | timestamptz | False | — | False |
| updated_at | timestamptz | False | — | False |

### batches

| Field | Type | PK | FK | Nullable |
|---|---|---|---|---|
| id | uuid | True | — | False |
| user_id | uuid | False | users.id | False |
| item_id | uuid | False | items.id | False |
| quantity | numeric(12,3) | False | — | False |
| expiry_date | date | False | — | True |
| created_at | timestamptz | False | — | False |

### stock_transactions

| Field | Type | PK | FK | Nullable |
|---|---|---|---|---|
| id | uuid | True | — | False |
| user_id | uuid | False | users.id | False |
| item_id | uuid | False | items.id | False |
| batch_id | uuid | False | batches.id | True |
| type | varchar(16) | False | — | False |
| quantity | numeric(12,3) | False | — | False |
| resulting_on_hand | numeric(12,3) | False | — | False |
| occurred_at | timestamptz | False | — | False |

### shopping_list_entries

| Field | Type | PK | FK | Nullable |
|---|---|---|---|---|
| id | uuid | True | — | False |
| user_id | uuid | False | users.id | False |
| item_id | uuid | False | items.id | True |
| name | varchar(120) | False | — | False |
| quantity | numeric(12,3) | False | — | False |
| source | varchar(16) | False | — | False |
| status | varchar(16) | False | — | False |
| purchased_at | timestamptz | False | — | True |
| created_at | timestamptz | False | — | False |
<!-- sdlc:auto:end entities -->

<!-- sdlc:auto:start relationships -->
| Source | Target | Type |
|---|---|---|
| users | sessions | one-to-many |
| users | list_values | one-to-many |
| users | items | one-to-many |
| users | batches | one-to-many |
| users | stock_transactions | one-to-many |
| users | shopping_list_entries | one-to-many |
| items | batches | one-to-many |
| items | stock_transactions | one-to-many |
| batches | stock_transactions | one-to-many |
| items | shopping_list_entries | one-to-many |
<!-- sdlc:auto:end relationships -->

<!-- sdlc:auto:start er-diagram -->
```mermaid
erDiagram
  users {
    uuid id PK
    citext email
    text password_hash
    varchar_16_ locale
    varchar_8_ theme_preference
    timestamptz created_at
  }
  sessions {
    uuid id PK
    uuid user_id FK
    text token_hash
    timestamptz expires_at
    timestamptz revoked_at
    timestamptz created_at
  }
  list_values {
    uuid id PK
    uuid user_id FK
    varchar_16_ kind
    varchar_80_ value
    boolean is_custom
  }
  items {
    uuid id PK
    uuid user_id FK
    varchar_120_ name
    varchar_80_ category
    varchar_40_ unit
    varchar_80_ storage_location
    numeric_12_3_ on_hand_quantity
    numeric_12_3_ minimum_stock
    date purchase_date
    date expiry_date
    numeric_12_2_ cost
    boolean is_archived
    timestamptz created_at
    timestamptz updated_at
  }
  batches {
    uuid id PK
    uuid user_id FK
    uuid item_id FK
    numeric_12_3_ quantity
    date expiry_date
    timestamptz created_at
  }
  stock_transactions {
    uuid id PK
    uuid user_id FK
    uuid item_id FK
    uuid batch_id FK
    varchar_16_ type
    numeric_12_3_ quantity
    numeric_12_3_ resulting_on_hand
    timestamptz occurred_at
  }
  shopping_list_entries {
    uuid id PK
    uuid user_id FK
    uuid item_id FK
    varchar_120_ name
    numeric_12_3_ quantity
    varchar_16_ source
    varchar_16_ status
    timestamptz purchased_at
    timestamptz created_at
  }
  users ||--o{ sessions : "one-to-many"
  users ||--o{ list_values : "one-to-many"
  users ||--o{ items : "one-to-many"
  users ||--o{ batches : "one-to-many"
  users ||--o{ stock_transactions : "one-to-many"
  users ||--o{ shopping_list_entries : "one-to-many"
  items ||--o{ batches : "one-to-many"
  items ||--o{ stock_transactions : "one-to-many"
  batches ||--o{ stock_transactions : "one-to-many"
  items ||--o{ shopping_list_entries : "one-to-many"
```
<!-- sdlc:auto:end er-diagram -->
