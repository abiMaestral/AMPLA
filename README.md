# AMPLA – Autonomous Multi-Agent Personalized Learning Assistant

AMPLA is a research-oriented AI tutoring system that autonomously adapts its teaching strategies based on learner performance over time.

This repository contains **Phase 1** of the project, which establishes the core architecture and novelty.

## 🔍 Key Features (Phase 1)

- Explicit learner modeling with persistent memory
- Multiple pedagogical strategies (formal, example-based, structural)
- Autonomous strategy selection and self-evaluation
- Closed-loop tutoring: Teach → Assess → Adapt
- Fully local and reproducible (no cloud APIs)

## 🧠 Core Idea

Unlike chat-based tutors that generate one-shot explanations, AMPLA explicitly models **how** it teaches and evaluates which strategies work best for a learner over time.

## 🗂 Project Structure

src/
├── teacher_agent.py # Teaching strategy selection & explanation
├── assessment_agent.py # Learner understanding evaluation
├── student_memory.py # Persistent learner & strategy memory
├── test_full_loop.py # End-to-end demonstration


## ▶️ How to Run

### Requirements
- Python 3.10+
- Ollama installed locally
- `phi3` model pulled in Ollama

### Run the system
```bash
cd src
python test_full_loop.py

Project Status

✅ Phase 1 complete
🔜 Phase 2: Evaluation, learner preference modeling, advanced adaptation

License

MIT License — for academic and educational use.

---

Then **save the file**. Done.

---

# Now let me explain the confusing parts (plain English)

## 📌 Project Status

```markdown
## 📌 Project Status

✅ Phase 1 complete  
🔜 Phase 2: Evaluation, learner preference modeling, advanced adaptation
