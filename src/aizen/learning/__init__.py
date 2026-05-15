"""Learning primitive -- router policies, reward functions, learning."""

from __future__ import annotations

from aizen.learning._stubs import (
    QueryAnalyzer,
    RewardFunction,
    RouterPolicy,
    RoutingContext,
)
from aizen.learning.agents.agent_evolver import AgentConfigEvolver
from aizen.learning.learning_orchestrator import LearningOrchestrator
from aizen.learning.optimize.llm_optimizer import LLMOptimizer
from aizen.learning.optimize.optimizer import OptimizationEngine
from aizen.learning.optimize.store import OptimizationStore
from aizen.learning.routing.complexity import (
    ComplexityQueryAnalyzer,
    score_complexity,
)
from aizen.learning.routing.heuristic_reward import HeuristicRewardFunction
from aizen.learning.routing.router import (
    HeuristicRouter,
    build_routing_context,
)
from aizen.learning.training.data import TrainingDataMiner
from aizen.learning.training.lora import HAS_TORCH, LoRATrainer, LoRATrainingConfig


def ensure_registered() -> None:
    """Ensure all learning policies are registered in RouterPolicyRegistry."""
    from aizen.learning.routing.heuristic_policy import (
        ensure_registered as _reg_heuristic,
    )

    _reg_heuristic()

    from aizen.learning.routing.learned_router import (
        ensure_registered as _reg_learned,
    )

    _reg_learned()

    # Intelligence training (optional deps)
    try:
        import aizen.learning.intelligence  # noqa: F401
    except ImportError:
        pass

    # Orchestrator-specific training (optional deps)
    try:
        import aizen.learning.intelligence.orchestrator  # noqa: F401
    except ImportError:
        pass

    # Agent optimizers (optional deps)
    try:
        import aizen.learning.agents.dspy_optimizer  # noqa: F401
    except ImportError:
        pass
    try:
        import aizen.learning.agents.gepa_optimizer  # noqa: F401
    except ImportError:
        pass


__all__ = [
    "AgentConfigEvolver",
    "ComplexityQueryAnalyzer",
    "HAS_TORCH",
    "HeuristicRewardFunction",
    "HeuristicRouter",
    "LLMOptimizer",
    "LearningOrchestrator",
    "LoRATrainer",
    "LoRATrainingConfig",
    "OptimizationEngine",
    "OptimizationStore",
    "QueryAnalyzer",
    "RewardFunction",
    "RouterPolicy",
    "RoutingContext",
    "TrainingDataMiner",
    "build_routing_context",
    "ensure_registered",
    "score_complexity",
]
