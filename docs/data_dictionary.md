# EV Support Dataset – Data Dictionary

**File:** `backend/datasets/ev_support_dataset.csv`  
**Encoding:** UTF-8 with BOM (`utf-8-sig`)  
**Record Count:** 1,496  
**Data Origin:** Synthetically generated, domain-realistic EV customer support tickets. Clearly distinguished from real, verified production customer support data.

## Schema Definition

| Column Name | Data Type | Nullable | Description | Allowed / Observed Values |
|---|---|---|---|---|
| `ticket_id` | String | No | Unique identifier for each support ticket | Pattern `TKT-00001` to `TKT-01496` |
| `ticket_text` | String | No | Customer support message in native script or English | Free-text EV support scenarios (unique, non-empty) |
| `category` | Categorical (String) | No | Primary EV support domain category | `Battery Issues`, `Charging Issues`, `Payment and Billing`, `Software and Application Issues`, `Vehicle Performance`, `Service and Maintenance` |
| `priority` | Categorical (String) | No | Urgency/severity level of the support issue | `Low`, `Medium`, `High`, `Critical` |
| `sentiment` | Categorical (String) | No | Customer emotional tone | `Positive`, `Neutral`, `Negative` |
| `language` | Categorical (String) | No | Language of `ticket_text` | `English`, `Hindi`, `Marathi`, `Bengali`, `Tamil`, `Telugu`, `Kannada`, `Malayalam`, `Gujarati`, `Punjabi` |

## Category Definitions

1. **Battery Issues:** Traction battery drain, thermal alerts, BMS error codes, state-of-charge (SOC) drops, battery health inquiries, battery module replacements.
2. **Charging Issues:** Home wallbox tripping MCB, DC fast charger timeouts, jammed charging gun latch, onboard charger faults, charging speed drops.
3. **Payment and Billing:** Duplicate wallet debits, missing GST on invoices, failed UPI mandates, pending refunds, unauthorized fleet transactions.
4. **Software and Application Issues:** Mobile app crashes, frozen OTA firmware updates, remote AC command timeouts, digital key pairing, live SOC sync issues.
5. **Vehicle Performance:** Sudden limp mode, weak regenerative braking, motor whining noise, steering stiffness, Eco/Sport torque queries.
6. **Service and Maintenance:** Periodic inspection rescheduling, workshop delays, airbag warning lights post-service, extended warranty certificates, doorstep technician feedback.

## Data Provenance & Limitations

- All 1,496 records were generated deterministically (`SEED = 42`) via `backend/training/generate_dataset.py` using domain-authentic EV scenarios and native-script phrasing across all 10 supported languages.
- Real production tickets should be appended and tagged separately before claiming real-world production generalization.
