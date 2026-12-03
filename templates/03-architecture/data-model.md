---
title: Data model
stage: 3
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Data model

Purpose: the data the system stores, how it relates, who may access it, and how it changes over time.

<!-- This is a technical document: it follows the schema as built. Write this only for projects that store data. -->

## Overview

<!-- Two or three sentences: the main entities and how they relate. -->

```mermaid
erDiagram
  ENTITY_A ||--o{ ENTITY_B : has
```

## Entities

### <entity_name>

<!-- What one row represents, in a sentence. -->

| Field | Type | Required | Default | Constraints | Notes |
|---|---|---|---|---|---|
| `id` | <type> | yes | <generated> | primary key | |
| `<field>` | <type> | <yes \| no> | <default> | <unique, check, foreign key> | <meaning> |

**Indexes**

| Index | Fields | Reason |
|---|---|---|
| <name> | <fields> | <the query it serves> |

<!-- Copy the entity section for each entity. -->

## Relationships

| From | To | Cardinality | On delete | Notes |
|---|---|---|---|---|
| <entity> | <entity> | <one-to-many> | <cascade \| restrict \| set null> | |

## Access rules

<!-- Who can read and write each entity, and where the rule is enforced. -->

| Entity | Role | Read | Create | Update | Delete | Enforced by |
|---|---|---|---|---|---|---|
| <entity> | <role> | <own \| all \| none> | <yes \| no> | <own \| all \| none> | <own \| all \| none> | <mechanism> |

## Data lifecycle

| Data | Created by | Retained for | Deleted how | Personal data |
|---|---|---|---|---|
| <entity or field> | <event> | <duration> | <hard delete \| soft delete \| anonymized> | <yes \| no> |

## Migrations

<!-- Where migration files live, how they are named, how they are applied in each environment, and how one is reversed. -->

1. <step>
2. <step>

## Seed and test data

<!-- What data a fresh environment needs to be usable, and where it comes from. No real personal data. -->

## Expected volume

| Entity | Rows at launch | Rows in a year | Growth driver |
|---|---|---|---|
| <entity> | <number> | <number> | <what makes it grow> |
