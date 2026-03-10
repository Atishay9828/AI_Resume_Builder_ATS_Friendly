"""
Skill Knowledge Graph — Maps related skills together for fuzzy matching.

When a JD says "SQL" and the resume has "PostgreSQL", a literal match fails.
The knowledge graph connects them so partial credit is awarded.

Matching weights:
  - Direct match   = 1.0
  - Graph match    = 0.7 (related skill found)
  - No match       = 0.0
"""


# ─── Knowledge Graph ───
# Each key is a "parent" skill. Its values are related/child skills.
# Matching is bidirectional: if JD says "PostgreSQL" and resume has "SQL", it's still a graph match.

SKILL_GRAPH = {
    # Databases & Query Languages
    "sql": ["postgresql", "mysql", "sqlite", "nosql", "mongodb", "mariadb", "sql server", "t-sql", "pl/sql"],
    "nosql": ["mongodb", "redis", "cassandra", "dynamodb", "firebase"],
    "databases": ["sql", "postgresql", "mysql", "sqlite", "mongodb", "redis"],

    # Programming Languages
    "python": ["cpython", "python3", "py"],
    "javascript": ["js", "node.js", "nodejs", "typescript", "es6"],
    "typescript": ["javascript", "ts"],
    "r": ["rstudio", "r programming"],
    "java": ["kotlin", "spring", "spring boot"],
    "c++": ["cpp", "c"],

    # Data Science & ML
    "machine learning": ["ml", "scikit-learn", "sklearn", "xgboost", "lightgbm", "random forest",
                         "deep learning", "neural networks", "classification", "regression"],
    "deep learning": ["neural networks", "cnn", "rnn", "lstm", "transformer", "pytorch", "tensorflow", "keras"],
    "data science": ["machine learning", "statistics", "data analysis", "data modeling", "feature engineering"],
    "nlp": ["natural language processing", "text mining", "sentiment analysis", "transformers", "bert", "gpt", "llm"],
    "llm": ["large language models", "gpt", "gemini", "claude", "transformers", "langchain"],
    "computer vision": ["cv", "opencv", "image processing", "cnn", "yolo", "object detection"],

    # Data Analysis & Visualization
    "data analysis": ["data analytics", "exploratory data analysis", "eda", "statistical analysis", "statistics"],
    "data visualization": ["visualization", "charts", "dashboards", "reporting"],
    "tableau": ["data visualization", "dashboards", "bi tools"],
    "power bi": ["data visualization", "dashboards", "bi tools", "microsoft bi"],
    "excel": ["ms excel", "microsoft excel", "spreadsheets", "google sheets", "vlookup", "pivot tables"],
    "google sheets": ["excel", "spreadsheets"],
    "looker": ["looker studio", "google looker studio", "data studio"],
    "matplotlib": ["data visualization", "plotting", "seaborn"],
    "seaborn": ["data visualization", "matplotlib", "plotting"],

    # Data Libraries
    "pandas": ["dataframes", "data manipulation", "data wrangling"],
    "numpy": ["numerical computing", "arrays", "scipy"],
    "scipy": ["numpy", "scientific computing", "statistics"],
    "spark": ["pyspark", "apache spark", "big data"],

    # Frameworks & Libraries
    "react": ["reactjs", "react.js", "next.js", "nextjs"],
    "angular": ["angularjs", "angular.js"],
    "vue": ["vuejs", "vue.js", "nuxt"],
    "fastapi": ["flask", "django", "python web", "rest api"],
    "flask": ["fastapi", "django", "python web"],
    "django": ["fastapi", "flask", "python web"],
    "express": ["expressjs", "node.js", "nodejs"],
    "spring boot": ["spring", "java web"],

    # Cloud & DevOps
    "aws": ["amazon web services", "s3", "ec2", "lambda", "sagemaker", "cloud"],
    "gcp": ["google cloud", "google cloud platform", "bigquery", "cloud functions"],
    "azure": ["microsoft azure", "azure ml", "cloud"],
    "docker": ["containerization", "containers", "kubernetes", "k8s"],
    "kubernetes": ["k8s", "docker", "container orchestration"],
    "ci/cd": ["github actions", "jenkins", "gitlab ci", "devops", "continuous integration"],
    "git": ["github", "gitlab", "version control", "bitbucket"],

    # APIs & Web
    "rest api": ["rest apis", "restful", "api development", "fastapi", "flask", "express"],
    "graphql": ["api", "apollo"],
    "websockets": ["real-time", "socket.io", "signalr"],

    # BI & Reporting
    "cognos": ["ibm cognos", "bi tools", "reporting"],
    "dashboard development": ["dashboards", "data visualization", "bi tools", "reporting"],

    # ML Deployment
    "onnx": ["model deployment", "model optimization", "tensorrt"],
    "mlops": ["mlflow", "model deployment", "model monitoring", "kubeflow"],

    # Other
    "agile": ["scrum", "kanban", "jira", "sprint"],
    "etl": ["data pipeline", "data engineering", "data integration", "airflow"],
    "data modeling": ["database design", "schema design", "er diagrams"],
}


# ─── Matching Engine ───

DIRECT_WEIGHT = 1.0
GRAPH_WEIGHT = 0.7


def _normalize(skill: str) -> str:
    """Normalize a skill string for comparison."""
    return skill.lower().strip().replace("-", " ").replace("_", " ")


def _build_reverse_index() -> dict:
    """Build a reverse lookup: child_skill → set of parent skills."""
    reverse = {}
    for parent, children in SKILL_GRAPH.items():
        parent_norm = _normalize(parent)
        for child in children:
            child_norm = _normalize(child)
            reverse.setdefault(child_norm, set()).add(parent_norm)
            # Also add parent as related to itself
            reverse.setdefault(parent_norm, set()).add(parent_norm)
    return reverse


_REVERSE_INDEX = _build_reverse_index()


def get_related_skills(skill: str) -> set:
    """Get all skills related to the given skill (children + parents)."""
    norm = _normalize(skill)
    related = set()

    # Direct children from graph
    if norm in {_normalize(k) for k in SKILL_GRAPH}:
        for key, children in SKILL_GRAPH.items():
            if _normalize(key) == norm:
                related.update(_normalize(c) for c in children)
                break

    # Parents from reverse index
    if norm in _REVERSE_INDEX:
        related.update(_REVERSE_INDEX[norm])

    related.discard(norm)  # Don't include self
    return related


def match_skills(job_skills: list, resume_skills: list) -> dict:
    """
    Match job skills against resume skills using the knowledge graph.

    Returns:
        {
            "direct_matches": [...],
            "graph_matches": [{"job_skill": ..., "resume_skill": ..., "weight": 0.7}],
            "unmatched": [...],
            "match_score": float,  # weighted 0-100
            "raw_score": float,    # simple percentage
        }
    """
    job_normalized = {_normalize(s): s for s in job_skills}
    resume_normalized = {_normalize(s) for s in resume_skills}

    direct_matches = []
    graph_matches = []
    unmatched = []

    for job_norm, job_original in job_normalized.items():
        # 1. Direct match
        if job_norm in resume_normalized:
            direct_matches.append(job_original)
            continue

        # 2. Graph match — check if any resume skill is related
        related = get_related_skills(job_norm)
        overlap = related & resume_normalized
        if overlap:
            # Pick the best matching resume skill
            matched_resume_skill = next(
                (s for s in resume_skills if _normalize(s) in overlap),
                list(overlap)[0]
            )
            graph_matches.append({
                "job_skill": job_original,
                "resume_skill": matched_resume_skill,
                "weight": GRAPH_WEIGHT,
            })
            continue

        # 3. No match
        unmatched.append(job_original)

    # Compute scores
    total = len(job_normalized)
    if total == 0:
        weighted_score = 0.0
        raw_score = 0.0
    else:
        weighted_sum = (len(direct_matches) * DIRECT_WEIGHT) + (len(graph_matches) * GRAPH_WEIGHT)
        weighted_score = round((weighted_sum / total) * 100, 1)
        raw_score = round(((len(direct_matches) + len(graph_matches)) / total) * 100, 1)

    return {
        "direct_matches": direct_matches,
        "graph_matches": graph_matches,
        "unmatched": unmatched,
        "match_score": weighted_score,
        "raw_score": raw_score,
    }


def extract_all_profile_skills(profile_data: dict) -> list:
    """Extract a flat list of all skills from the master profile."""
    all_skills = []

    # From skills section
    for category, items in profile_data.get("skills", {}).items():
        all_skills.extend(items)

    # From project technologies
    for proj in profile_data.get("projects", []):
        all_skills.extend(proj.get("technologies", []))

    # From experience technologies
    for exp in profile_data.get("experience", []):
        all_skills.extend(exp.get("technologies", []))

    # From education coursework
    for edu in profile_data.get("education", []):
        all_skills.extend(edu.get("coursework", []))

    # Deduplicate while preserving order
    seen = set()
    unique = []
    for s in all_skills:
        norm = _normalize(s)
        if norm not in seen:
            seen.add(norm)
            unique.append(s)

    return unique
