from student_memory import StudentMemory
from teacher_agent import TeacherAgent


# Create learner memory
memory = StudentMemory()
memory.set_explanation_preference("formal")

# Create teacher agent
teacher = TeacherAgent(memory)

# Ask AMPLA to teach
response = teacher.explain("recursion")
print(response)
