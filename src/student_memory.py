# student_memory.py
# Persistent learner memory using JSON

import json
import os


class StudentMemory:
    def __init__(self, memory_file="memory.json"):
        self.memory_file = memory_file

        # Default structures
        self.topics_seen = {}
        self.strategy_stats = {
            "formal": {"attempts": 0, "success": 0},
            "example": {"attempts": 0, "success": 0},
            "structural": {"attempts": 0, "success": 0},
        }

        # Load existing memory if available
        self.load()

    # ---------- Persistence ----------
    def load(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.topics_seen = data.get("topics_seen", self.topics_seen)
                self.strategy_stats = data.get("strategy_stats", self.strategy_stats)

    def save(self):
        data = {
            "topics_seen": self.topics_seen,
            "strategy_stats": self.strategy_stats
        }
        with open(self.memory_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    # ---------- Learner Performance ----------
    def update_topic(self, topic, correct):
        if topic not in self.topics_seen:
            self.topics_seen[topic] = {"attempts": 0, "correct": 0}

        self.topics_seen[topic]["attempts"] += 1
        if correct:
            self.topics_seen[topic]["correct"] += 1

        self.save()

    # ---------- Strategy Self-Evaluation ----------
    def update_strategy(self, strategy, success):
        if strategy in self.strategy_stats:
            self.strategy_stats[strategy]["attempts"] += 1
            if success:
                self.strategy_stats[strategy]["success"] += 1

        self.save()

    # ---------- Summary ----------
    def summary(self):
        return {
            "topics_seen": self.topics_seen,
            "strategy_stats": self.strategy_stats
        }
