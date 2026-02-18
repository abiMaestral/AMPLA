# teacher_agent.py
# Teacher Agent with explicit teaching strategies
# and self-evaluation support

import subprocess


class TeacherAgent:
    def __init__(self, student_memory):
        self.student_memory = student_memory

    def choose_strategy(self):
        """
        Choose a teaching strategy based on past success.
        Simple bandit-style logic:
        - Try unused strategies first
        - Otherwise, pick the one with best success rate
        """
        stats = self.student_memory.strategy_stats

        best_strategy = None
        best_rate = -1

        for strategy, data in stats.items():
            # Exploration: try strategies not used yet
            if data["attempts"] == 0:
                return strategy

            # Exploitation: choose best-performing strategy
            rate = data["success"] / data["attempts"]
            if rate > best_rate:
                best_rate = rate
                best_strategy = strategy

        return best_strategy

    def explain(self, topic):
        """
        Generate an explanation using a selected teaching strategy.
        Returns:
        - explanation text
        - strategy used
        """

        strategy = self.choose_strategy()

        # Map strategy to instruction style
        if strategy == "formal":
            style = "Give a precise, formal explanation with definitions and base cases."
        elif strategy == "example":
            style = "Explain using one clear, concrete example suitable for a beginner."
        elif strategy == "structural":
            style = "Explain step by step using a structured flow or tree-like breakdown."
        else:
            style = "Explain clearly to a beginner."

        prompt = f"""
You are a tutor.
Topic: {topic}
Instruction: {style}
"""

        # Call local LLM using Ollama
        result = subprocess.run(
            ["ollama", "run", "phi3"],
            input=prompt.encode("utf-8"),
            capture_output=True,
        )

        explanation = result.stdout.decode("utf-8", errors="ignore")

        return explanation, strategy
