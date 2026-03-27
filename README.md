# QuantWarden SSL Scanner Service

A lightweight TLS/SSL scanning worker that extracts raw certificate data and cipher suite information for downstream processing by the CBOM API Service.

---

## Overview

The Scanner Service handles all direct TLS interactions with target domains — establishing connections, pulling X.509 certificates, and enumerating supported cipher suites via SSLyze. It is intentionally scoped to **data collection only** and does not perform analysis or formatting.

It operates as one half of a two-service architecture:

| Service | Role |
|---|---|
| **Scanner Service** *(this service)* | TLS data collection |
| **CBOM API Service** | Analysis, PQC risk assessment & CBOM generation |

---

## Features

- TLS handshake and certificate extraction
- X.509 certificate retrieval (PEM format)
- TLS protocol and cipher suite detection via SSLyze
- TLS 1.3 cipher suite enumeration
- JSON output for downstream consumption

---

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

> **Note:** SSLyze requires `cryptography < 42`. This service is intentionally isolated to avoid dependency conflicts with the CBOM API Service.

---

## Running the Service

```bash
python -m uvicorn app.main:app --port 8001
```

This service is designed to run alongside the CBOM API Service. The API connects to it at:

```
http://localhost:8001/scan
```

This URL can be overridden via the `SCANNER_URL` environment variable, or by editing `scanner_client.py` in the CBOM API Service directly.

---

## API

### `GET /scan`

Scans a domain and returns raw TLS data.

**Query Parameters**

| Parameter | Type | Description |
|---|---|---|
| `domain` | `string` | Target domain to scan (e.g. `google.com`) |

**Example Request**

```
GET /scan?domain=google.com
```

**Example Response**

```json
{
  "basic": {
    "protocol": "TLSv1.3",
    "cipher": ["TLS_AES_256_GCM_SHA384", "TLSv1.3", 256],
    "certificate": "-----BEGIN CERTIFICATE-----..."
  },
  "full_scan": {
    "supported_ciphers": [
      "TLS_AES_256_GCM_SHA384",
      "TLS_CHACHA20_POLY1305_SHA256"
    ]
  }
}
```

---

## Current Limitations

- Synchronous implementation (not async)
- Data collection only — no analysis or formatting logic

---

## Related

See the **CBOM API Service** for cryptographic analysis, PQC risk assessment, and structured CBOM output.
