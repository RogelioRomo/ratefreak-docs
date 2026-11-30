---
title: Architecture decisions
description: Understand RateFreak's application boundaries and recorded technical decisions.
sidebar:
  order: 0
---

RateFreak uses a .NET modular monolith with PostgreSQL and a separately built
Next.js frontend. The API owns authentication, authorization and business rules.
The frontend provides the interface and a same-origin browser proxy.

## Code boundaries

| Directory in the application repository | Responsibility |
| --- | --- |
| `src/RateFreak.Domain` | Domain rules |
| `src/RateFreak.Application` | Application contracts |
| `src/RateFreak.Infrastructure` | Persistence, accounts and provider integrations |
| `src/RateFreak.Api` | HTTP endpoints and security enforcement |
| `web/` | Next.js interface and browser proxy |
| `deploy/` | Packaging, operations and compliance tools |

## Read the decisions in context

The numbered pages in this section preserve the project's architecture decision
records. Start with [deployment and authentication](0001-deployment-and-authentication/)
and the [foundation](0003-foundation/). For instance operations, read
[self-hosted distribution](0020-self-hosted-open-source-distribution/).

Later decisions and implemented verification take precedence over an earlier
feature baseline. Historical wording is preserved so the reasoning remains
visible. Use [current operational guidance](../self-hosting/guide/) when running
an instance.
