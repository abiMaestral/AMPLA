# assessment_agent.py
# This agent checks learner understanding using simple questions

class AssessmentAgent:
    def __init__(self, student_memory):
        self.student_memory = student_memory

    def ask_question(self, topic):
        """
        Returns a simple assessment question for a topic
        """
        if topic == "recursion":
            return "In one sentence, what does recursion mean in programming?"
        else:
            return f"In one sentence, explain the concept of {topic}."

    def evaluate_answer(self, topic, answer):
        """
        Very simple evaluation logic.
        This will be improved later.
        """
        answer = answer.lower()

        # Simple keyword-based check for recursion
        if topic == "recursion":
            keywords = ["function", "calls", "itself", "base case"]
            score = sum(1 for word in keywords if word in answer)

            # If learner mentions at least 2 key ideas, mark correct
            return score >= 2

        # Default: mark incorrect
        return False
