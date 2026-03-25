# 📘 Learnings — AI Candidate Retrieval System

---

## 🔹 1. Python & Dependency Setup Failed (Poetry + Version Conflict)

The project failed to install dependencies due to Python version incompatibility (pandas requiring Python >=3.11 while system had 3.10).

- Initially tried installing dependencies directly → failed due to version mismatch  
- Attempted reinstalling packages → same issue persisted  
- Realized Poetry uses project-level Python constraints, not system default  

**Final Solution:** Installed Python 3.11 and configured Poetry to use it (`python = "^3.11"`), ensuring dependency compatibility.

---

## 🔹 2. Poetry Environment Misconfiguration

Poetry commands failed because the project was not initialized properly.

- Tried running `poetry add` without `pyproject.toml` → failed  
- Attempted reinstalling Poetry → did not fix issue  
- Misunderstood Poetry as pip replacement instead of project manager  

**Final Solution:** Initialized project using `poetry init` and ensured all dependencies are managed through `pyproject.toml`.

---

## 🔹 3. Google Login Failed in Playwright

LinkedIn login via Google resulted in blank popup or non-functional authentication.

- Tried using "Continue with Google" → popup did not load  
- Retried multiple times assuming network/browser issue → same result  
- Learned OAuth flows are blocked in automated browser environments  

**Final Solution:** Switched to email/password login, which works reliably with Playwright-controlled browsers.

---

## 🔹 4. Browser Launch Worked but Navigation Failed

Profile opened visually but script failed due to timeout errors.

- Used `networkidle` to wait for page load → timed out  
- Increased timeout → still failed  
- Realized LinkedIn continuously loads background requests  

**Final Solution:** Replaced `networkidle` with DOM-based wait (`wait_for_selector("main")`) since LinkedIn is a dynamic SPA.

---

## 🔹 5. Script Could Not Detect Login State Reliably

System assumed successful navigation even when redirected to login or homepage.

- Checked only page load → false positives  
- Used URL checks alone → missed some cases  
- Used DOM checks alone → incomplete detection  

**Final Solution:** Combined multiple signals:
- URL checks (login/feed/home)
- DOM checks (login form presence)
This ensured accurate login detection.

---

## 🔹 6. Deadlock During Login (No Way to Recover)

Script kept retrying when logged out, while manual login was not integrated into flow.

- Retry mechanism kept failing without resolution  
- Manual login done after failure → session not captured  
- Script terminated before login could be used  

**Final Solution:** Introduced manual login recovery:
- Detect login failure  
- Pause execution  
- Allow user to login  
- Save session  
- Resume execution  

---

## 🔹 7. Login Redirect Did Not Return to Profile

After login, LinkedIn redirected to feed/home instead of original profile.

- Assumed LinkedIn would redirect correctly → unreliable  
- Tried continuing from current page → incorrect context  
- Caused scraping of wrong pages  

**Final Solution:** Always re-navigate to original profile URL after login instead of relying on LinkedIn redirects.

---

## 🔹 8. Profile Loaded but "More" Button Missing

Profile appeared visually correct but lacked required actions (like PDF download).

- Assumed page load = valid profile → incorrect  
- Checked for "More" button directly → inconsistent detection  
- Failed due to UI rendering delays and label variations  

**Final Solution:** Waited for stable profile action container (`pvs-profile-actions`) instead of specific button text, ensuring UI is fully loaded.

---

## 🔹 9. False Failures Due to Timing Issues

Elements were checked before UI fully rendered (React hydration delay).

- Immediate checks after page load → frequent failures  
- Increasing retries → did not fix root cause  
- Specific selectors failed intermittently  

**Final Solution:** Introduced explicit wait for stable UI containers before validation, ensuring page readiness.

---

## 🔹 10. Inconsistent Navigation Due to LinkedIn Behavior

LinkedIn behaved unpredictably with redirects and partial loads.

- Relied on expected navigation flow → unreliable  
- Assumed consistent behavior → incorrect  
- Observed different outcomes for same actions  

**Final Solution:** Took full control of navigation:
- Always drive navigation explicitly via code  
- Never rely on LinkedIn redirects  
- Always validate page state after navigation  

---

## 🔹 11. Risk of Silent Failures in Scraping

System could skip profiles or proceed with invalid data without detection.

- Initial idea included skipping on failure → risky  
- Lack of validation could corrupt dataset  
- No visibility into failures  

**Final Solution:** Enforced strict failure handling:
- No silent skips  
- Retry mechanism for transient failures  
- Explicit error logging after retries  

---

## 🔹 12. Data Source Conflict Between Excel and LinkedIn

Potential mismatch between Excel data and LinkedIn data created ambiguity.

- Considered merging data → complex and error-prone  
- Comparison logic increased system complexity  
- Risk of inconsistent data  

**Final Solution:** Defined LinkedIn as single source of truth and used Excel only as input seed, eliminating reconciliation complexity.

---

## 🔹 13. System Design Insight

Initial approach focused on extracting data, ignoring instability of external systems.

- Treated scraping as straightforward data extraction  
- Underestimated variability of real-world systems  
- Faced multiple unpredictable failures  

**Final Solution:** Shifted mindset:
> "Scraping is not data extraction — it is handling instability."

Designed system with retries, validation, and controlled flow.

---

## 🔹 14. Over-Validation Caused False Failures

- Tried validating specific UI elements (e.g., action buttons)
- Failed due to dynamic DOM changes and unstable selectors
- Overly strict validation caused false negatives

**Final Solution:** Switched to minimal validation using stable elements (e.g., profile name), ensuring correctness without fragility

---

---

## 🔹 15. Quick Notes

- Always verify Python version compatibility before installing dependencies to avoid resolver conflicts  

- Use `pipx` for installing global tools (like Poetry) to prevent interference with project environments  

- Treat `pyproject.toml` as the single source of truth for dependency and environment management  

- Validate project setup (environment, dependencies, tooling) before writing application logic  

- Use VS Code Markdown preview to verify README formatting early instead of debugging later  

- Mermaid diagrams require strict syntax; even small deviations break rendering  

- Debug issues in isolation (setup vs code vs external system) instead of mixing multiple problems  

- Avoid assuming external systems (like LinkedIn) behave consistently; always validate behavior explicitly  

- Prefer minimal and stable checks over complex or strict validation logic  

- Build and test incrementally (one profile, one step) before scaling to full dataset  

---