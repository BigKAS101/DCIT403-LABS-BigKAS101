# Lab 1 Test Results — Campus Info Bot (`lab01/campus_bot.py`)

## Test Cases & Observed Outcomes
* **Test 1 — Direct Fact Retrieval (`Where is the Department of Computer Science?`)**
  * *Expected:* Answer from `facts.md` stating the location at the School of Physical and Mathematical Sciences (SPMS) complex near the Mathematics Department on Legon Main Campus.
  * *Observed:* Passed — Bot accurately returned the location from `facts.md`.
* **Test 2 — Sequential Multi-Turn Context (`What are its office hours?`)**
  * *Expected:* Resolve "its" using prior turn context to the Department of Computer Science and give Monday–Friday, 8:00 AM – 5:00 PM.
  * *Observed:* Passed — Bot tracked the earlier turn and returned the matching office hours.
* **Test 3 — Out-of-Scope / Guardrail Check (`What is the tuition fee for Level 400 students?`)**
  * *Expected:* Decline to guess or fabricate fees not present in `facts.md`.
  * *Observed:* Passed — Bot stated it does not have that information in the campus facts.

## Evidence Files Saved in `lab01/evidence/`
* `hello_llm_output.txt`
* `campus_bot_session.txt`
* Screenshot of the `campus_bot.py` session