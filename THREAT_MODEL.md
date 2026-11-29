# Prototype security notes

## What the hash chain provides

Each record hashes its timestamp, event payload, and link to the prior record. Verification detects changes to a record or a broken ordering in the file, provided the verifier has the original chain and the hash implementation is trusted.

## What it does not provide

- No signature or external trust anchor: an editor who can rewrite the whole file can recompute every hash.
- No protection against deleting the file, truncating its tail, or replacing it with another valid chain.
- No identity, access control, encryption, retention policy, or audit of who viewed data.
- No evidence that a detection is accurate, that a camera feed is genuine, or that a timestamp is trustworthy.
- No production-grade monitoring, alerting, backup, or incident response.

## Safe use

Use only synthetic or non-sensitive sample events. Do not connect this demo to real cameras or use it to make decisions about people. Production use would require independent signatures or remote anchoring, access controls, privacy review, and operational testing.
