---
title: RateFreak documentation
description: Install, maintain and contribute to a self-hosted home for your media interests.
---

RateFreak brings movies, television, music, games and books into one community
catalog, with private libraries, ratings, reviews and collections. Run it on your
own infrastructure and keep control of your instance.

## Start with your next task

| I want to… | Start here |
| --- | --- |
| Run my own instance | [Install RateFreak](self-hosting/guide/#install) |
| Choose between a release and a development checkout | [Choose your path](getting-started/) |
| Enable metadata or external sign-in | [Configuration and providers](configuration/) |
| Back up, upgrade or recover an instance | [Installation and maintenance](self-hosting/guide/#upgrade) |
| Manage accounts and administrators | [Account data](operations/account-data/) · [Staff access](operations/staff-access/) |
| Contribute code | [Development setup](development/contributing/) |
| Understand the design decisions | [Architecture decisions](architecture/) |

## What runs on your host

The reference installation runs the Next.js web app, .NET API, PostgreSQL and
Caddy on one Linux amd64 host. The .NET API owns authentication, authorization
and business rules; the web app acts as a browser-facing proxy. Release bundles
include the tools needed to install and maintain this configuration.

The supported topology uses one HTTPS hostname at the site root and one replica
of each service. Read the [full support limits](self-hosting/guide/) before
choosing infrastructure.

## Begin without provider credentials

Local accounts and custom catalog entries work independently. Metadata providers
and Google/GitHub sign-in are optional and default off. Enable them only after
configuring your own credentials and reviewing the relevant provider requirements.

## Follow the source

These docs contain current-guide snapshots with a source revision on each
imported page. Dated test totals describe their original scope. For release
selection, consult the [project status snapshot](releases/project-status/) and
[published releases](https://github.com/RogelioRomo/ratefreak/releases).

[About these docs](about/) explains how to refresh content and how source
guidance relates to a particular release.
