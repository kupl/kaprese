class Eval:
    """Aggregated evaluation result of a single APR tool.

    Each benchmark result is counted once: call `increase_correct_count` when
    the tool produced a correct patch, otherwise `increase_total_count`.
    """

    def __init__(self, tool: str):
        self.tool = tool
        self.total_count = 0
        self.correct_count = 0

    def increase_total_count(self):
        """Count one more evaluated benchmark."""
        self.total_count += 1

    def increase_correct_count(self):
        """Count one more correctly repaired benchmark (also counted in total)."""
        self.correct_count += 1
        self.increase_total_count()

    @property
    def get_total_count(self):
        """Number of evaluated benchmarks."""
        return self.total_count

    @property
    def get_correct_count(self):
        """Number of correctly repaired benchmarks."""
        return self.correct_count

    @property
    def accuracy(self):
        """Ratio of correct to total, in [0, 1] (0 if nothing was evaluated)."""
        return self.correct_count / self.total_count if self.total_count > 0 else 0
