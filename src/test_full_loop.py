from student_memory import StudentMemory
from teacher_agent import TeacherAgent
from assessment_agent import AssessmentAgent

# Initialize learner memory
memory = StudentMemory()

# Initialize agents
teacher = TeacherAgent(memory)
assessor = AssessmentAgent(memory)

topic = "recursion"

print("\n==============================")
print("      AMPLA LEARNING LOOP     ")
print("==============================\n")

# 1. Teach
print("=== Teaching ===")
explanation, strategy_used = teacher.explain(topic)
print(explanation)
print(f"\n[Strategy used: {strategy_used}]")

# 2. Ask assessment question
print("\n=== Assessment ===")
question = assessor.ask_question(topic)
print("Question:", question)

# 3. Get learner answer (real input)
learner_answer = input("Your answer: ")

# 4. Evaluate answer
is_correct = assessor.evaluate_answer(topic, learner_answer)
print("Correct:", is_correct)

# 5. Update learner memory (topic performance)
memory.update_topic(topic, is_correct)

# 6. Update strategy effectiveness (THIS IS NEW)
memory.update_strategy(strategy_used, is_correct)

# 7. Show learner state
print("\n=== Learner Memory ===")
print(memory.summary())

# 8. Show strategy performance stats (CRITICAL FOR RESEARCH)
print("\n=== Strategy Stats ===")
for strategy, stats in memory.strategy_stats.items():
    attempts = stats["attempts"]
    success = stats["success"]
    rate = (success / attempts) if attempts > 0 else 0
    print(f"{strategy}: attempts={attempts}, success={success}, success_rate={rate:.2f}")
