---
title: API specification
stage: 3
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# API specification

Purpose: every interface the system exposes or consumes, with requests, responses, and errors, so clients and servers can be built separately.

<!-- This is a technical document: it follows the API as built. Write this only for projects with an API. If a machine-readable spec exists (for example OpenAPI), link it and keep this file as the readable summary. -->

## Overview

| Property | Value |
|---|---|
| Style | <REST \| RPC \| GraphQL \| server actions> |
| Base path | <path per environment, without secrets> |
| Format | <JSON> |
| Versioning | <how breaking changes are introduced> |
| Machine-readable spec | <path or "none"> |

## Authentication and authorization

<!-- How a caller proves who it is, how long credentials last, and how permissions are checked. -->

## Conventions

| Topic | Rule |
|---|---|
| Naming | <resource and field naming> |
| Pagination | <method, default and maximum page size> |
| Filtering and sorting | <parameter format> |
| Dates and times | <format and time zone> |
| Idempotency | <which operations, and how> |
| Rate limits | <limit per caller and the response when exceeded> |

## Error format

```json
{
  "error": {
    "code": "<machine_readable_code>",
    "message": "<human-readable message>",
    "details": {}
  }
}
```

| Status | Code | Meaning | Client should |
|---|---|---|---|
| 400 | <code> | <meaning> | <fix the request> |
| 401 | <code> | <meaning> | <sign in again> |
| 403 | <code> | <meaning> | <stop> |
| 404 | <code> | <meaning> | <stop> |
| 429 | <code> | <meaning> | <retry after the stated delay> |
| 500 | <code> | <meaning> | <retry with backoff> |

## Endpoints

### <METHOD> <path>

<!-- One sentence: what it does. -->

| Property | Value |
|---|---|
| Access | <public \| signed-in \| role> |
| Rate limit | <limit> |
| Idempotent | <yes \| no> |

**Request**

| Field | In | Type | Required | Validation |
|---|---|---|---|---|
| `<field>` | <path \| query \| body \| header> | <type> | <yes \| no> | <rule> |

```json
{}
```

**Response: <status>**

| Field | Type | Notes |
|---|---|---|
| `<field>` | <type> | <meaning> |

```json
{}
```

**Errors:** <codes this endpoint can return, and when>

<!-- Copy the endpoint section for each endpoint. -->

## Webhooks and events

<!-- Events the system sends or receives: name, trigger, payload, signature check, retry policy. Delete if none. -->

| Event | Direction | Trigger | Verification | Retries |
|---|---|---|---|---|
| <name> | <incoming \| outgoing> | <what causes it> | <signature method> | <policy> |

## External APIs consumed

| Service | Used for | Failure handling | Documentation (date checked) |
|---|---|---|---|
| <service> | <purpose> | <timeout, retry, fallback> | <link> (<YYYY-MM-DD>) |

## Change log

| Date | Change | Breaking | Commit |
|---|---|---|---|
| <YYYY-MM-DD> | <what changed> | <yes \| no> | <commit> |
