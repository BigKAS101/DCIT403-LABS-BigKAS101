# PEAS Specification: University of Ghana Campus Info Bot

## PEAS Components
* **Performance Measure:** Factual accuracy grounded in facts.md, zero invented campus details, clear refusal when asked about facts not in facts.md, and helpful follow-up continuity.
* **Environment:** Text-based student Q&A session at the University of Ghana (Legon), student prompts, and lab01/facts.md.
* **Actuators:** Text replies printed to the terminal/chat interface.
* **Sensors:** Student keyboard text input, stored conversation `messages`, and `lab01/facts.md`.

## Environment Properties
* **Sequential vs. Episodic:** Sequential for multi-turn chat because follow-up questions depend on earlier turns in messages.
* **Partially Observable:** The bot only sees typed text and facts.md, not the student's location or student records.
* **Stochastic:** Model outputs can vary across prompts and runs.