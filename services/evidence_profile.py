def create_evidence_profile(
    candidate_id,
    semantic_similarity,
    technology_evidence,
    development_evidence,
    contribution_evidence
):
    """
    Create a complete evidence profile.

    This function only organises evidence.
    It does NOT calculate a final candidate score.
    """

    profile = {
        "candidate_id": candidate_id,

        "semantic_project_similarity":
            semantic_similarity,

        "technology_evidence":
            technology_evidence,

        "development_evidence":
            development_evidence,

        "contribution_evidence":
            contribution_evidence
    }

    return profile