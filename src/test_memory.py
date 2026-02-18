from student_memory import StudentMemory

memory = StudentMemory()

# Simulate learning recursion
memory.update_topic("recursion", correct=False)
memory.update_topic("recursion", correct=True)

# Learner prefers precise explanations
memory.set_explanation_preference("formal")

print(memory.summary())
