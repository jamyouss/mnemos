from __future__ import annotations

from dataclasses import dataclass


# Named-vector identifiers used in every collection that supports hybrid retrieval.
DENSE_VECTOR_NAME = "dense"
SPARSE_VECTOR_NAME = "sparse"


@dataclass
class CollectionConfig:
    name: str
    vector_size: int = 384
    path_prefixes: list[str] | None = None
    description: str = ""


COLLECTIONS = [
    CollectionConfig(
        name="mnemos_skills",
        path_prefixes=["skills/"],
        description="Claude Code skills (metadata + instructions)",
    ),
    CollectionConfig(
        name="mnemos_docs",
        path_prefixes=["docs/"],
        description="Architecture and pattern documentation",
    ),
    CollectionConfig(
        name="mnemos_memory",
        path_prefixes=None,
        description="Conversation memory entries",
    ),
    CollectionConfig(
        name="mnemos_code_myproject",
        path_prefixes=["myproject/"],
        description="myproject application codebase",
    ),
    CollectionConfig(
        name="mnemos_code_otherproject",
        path_prefixes=["otherproject/"],
        description="otherproject platform codebase",
    ),
    CollectionConfig(
        name="mnemos_code_infra",
        path_prefixes=["infra/", "github-cicd/"],
        description="Infrastructure and CI/CD",
    ),
]


def get_collection_for_path(file_path: str) -> str | None:
    for config in COLLECTIONS:
        if config.path_prefixes is None:
            continue
        for prefix in config.path_prefixes:
            if file_path.startswith(prefix):
                return config.name
    return None
