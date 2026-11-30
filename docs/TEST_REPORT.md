# LifeLink — Test Report

**Execution date:** 30 November 2026  
**Test suite:** `tests/test_project.py`  
**Result:** 20 passed, 0 failed.

| TC | Test case | Expected result | Actual result | Status |
|---|---|---|---|---|
| 01 | Page title | LifeLink title exists | Found | PASS |
| 02 | Responsive viewport | Viewport meta tag exists | Found | PASS |
| 03 | Brand | LifeLink brand is present | Found | PASS |
| 04 | Donor directory | Directory section exists | Found | PASS |
| 05 | Blood group control | Blood group filter exists | Found | PASS |
| 06 | City control | City input exists | Found | PASS |
| 07 | Availability control | Availability filter exists | Found | PASS |
| 08 | Emergency action | Emergency request action exists | Found | PASS |
| 09 | Donor registration action | Registration action exists | Found | PASS |
| 10 | Safety section | Safety guidance section exists | Found | PASS |
| 11 | Blood group options | All eight ABO/Rh groups are present | 8 groups found | PASS |
| 12 | Sample directory data | At least eight sample donors exist | 8 records found | PASS |
| 13 | Blood group filtering logic | Exact group comparison is implemented | Found | PASS |
| 14 | City filtering logic | Case-insensitive city matching is implemented | Found | PASS |
| 15 | Availability filtering logic | Status comparison is implemented | Found | PASS |
| 16 | No-result behavior | Empty-state message is implemented | Found | PASS |
| 17 | Donor persistence | Donor localStorage key is implemented | Found | PASS |
| 18 | Request persistence | Emergency request localStorage key is implemented | Found | PASS |
| 19 | Phone validation | Phone input pattern is implemented | Found | PASS |
| 20 | Mobile layout | Small-screen CSS breakpoint exists | Found | PASS |

## How to reproduce
From the project root, run:

```bash
python -m unittest discover -s tests -v
```

## Testing limitation (important)
These 20 executed checks are automated source/structure checks. They verify that the required interface elements and implementation logic are present in the delivered source. They are **not** a full end-to-end browser test of clicks, visual rendering, mobile devices, network behavior or real notifications. A headless browser run was blocked by the execution environment, so no claim of 20 live browser interaction tests is made. The demo script describes the manual demonstration steps to perform in a normal browser.
