# Lab 1: Agents Then and Now: PEAS and Your First LLM Call: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give the PEAS description of a self-checkout machine at a supermarket.

_Your answer:_Performance Measure: Scanning items accurately and quickly, calculating the right total bill, processing payments without errors, and keeping customers satisfied.
Environment: The supermarket checkout area, customers, grocery items (with barcodes or loose produce), shopping bags, the store's price database, and supervising staff.
Actuators: The touchscreen display, speaker/beeper, receipt printer, status lights, card machine prompts, and cash/change dispenser.
Sensors: The barcode scanner, weight scale for produce and bagging areas, touchscreen, card/NFC reader, cash slot, and overhead camera.


## Q2. Is the Campus Info Bot's environment episodic or sequential? Justify your answer using what the bot needs to remember.

_Your answer:_The environment is sequential because the bot handles multi-turn conversations where later questions depend on earlier ones. For example, if I ask "Where is the Department of Computer Science?" and then ask "What are its office hours?", the bot has to remember what we were just talking about to know what "its" refers to. Since it needs to keep track of the chat history (messages list) to understand follow-up questions, the turns are connected rather than completely independent.


## Q3. Which part of an LLM agent plays the role of the percept sequence?

_Your answer:_The messages list (or prompt context) sent to the LLM acts as the percept sequence. It stores the full history of the conversation—every user question and bot reply so far—along with the system instructions and the facts.md text, which is everything the agent has observed up to that moment.


## Q4. An agent gives a wrong office location because its facts block was out of date. Was it irrational? Explain.

_Your answer:_No, the agent was not irrational. Rationality means making the best possible decision based on the information you currently have, not knowing everything in the real world (omniscience). Since the agent had no way of knowing the office moved and accurately used the facts.md file it was given, it acted rationally—the mistake came from outdated data in its facts file, not bad reasoning.


