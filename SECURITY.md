# Security Policy

## Current status

App Steward is an early, read-only demonstration shell. It does **not** yet provide production authentication, authorization, CSRF protection for writes, or deployment hardening. Do not connect it to real data or expose it to the public internet.

## Reporting a vulnerability

Please use GitHub's private vulnerability reporting for this repository. Do not open a public issue containing credentials, personal data, exploit payloads against a live installation, or private application details.

## Implementation requirements

Before an adapter is used with real application data, its owner must provide and test:

- operator authentication and least-privilege capabilities;
- private network exposure or an identity-aware access layer;
- server-side authorization on every adapter operation;
- CSRF protection for every state-changing request;
- secure session and cookie configuration;
- audit logging that excludes secrets and unnecessary personal data;
- upload decoding, metadata stripping, quotas, and authorized delivery;
- backup, retention, deletion, and restore procedures;
- rate limits and operational monitoring.

A random filename, hidden button, or private network alone is not authorization.
