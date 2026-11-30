---
title: Choose your path
description: Pick a supported release installation or a development checkout.
---

## Install an instance

Use this path when your goal is to run RateFreak for yourself or a community.
Start with a matching published release and the supported single-host Linux
amd64 reference configuration.

1. Review the [installation requirements](../self-hosting/guide/).
2. Follow the [downloaded release bundle instructions](../self-hosting/guide/#downloaded-release-bundles).
3. Configure an HTTPS hostname and a private instance directory outside Git.
4. Use the matching operator tool to initialize, prepare, migrate and start.
5. Complete first-run administrator setup in the running application.
6. Set up backups and test an isolated restore before relying on the instance.

The [self-hosting guide](../self-hosting/guide/) contains the complete commands,
including offline loading, secret handling and recovery prerequisites. Keep the
release tooling and images matched; do not combine files from different releases.

## Work on the code

Use this path to change the application, run tests or investigate behavior.

You need .NET 10, Node.js 24, pnpm 10, Python 3 and Docker with Compose.
Follow [contributing](../development/contributing/), then the
[backend setup](../development/api-and-setup/#1-prerequisites) and
[web setup](../development/web/#local-accounts-setup).

The development Compose file starts PostgreSQL only. The API does not read
`.env` automatically or migrate the database on startup. Apply migrations
explicitly and use a disposable development database.

## Keep the two setups distinct

Production reference packaging provides its own ingress, private storage,
service credentials and operator workflow. Local development uses loopback
listeners and SDK processes. Use the instructions for the environment you are
actually running.
