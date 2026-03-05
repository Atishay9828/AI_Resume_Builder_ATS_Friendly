class KeywordMatcher:
    def match(self, job_criteria: dict, profile_data: dict) -> dict:
        """
        Compare job keywords vs master profile skills.
        Also ranks projects by relevance to the job description.
        """
        job_skills = set(x.lower() for x in job_criteria.get("required_skills", []) + job_criteria.get("preferred_skills", []))
        
        # Flatten all skills from profile
        profile_skills = set()
        for category, skills in profile_data.get("skills", {}).items():
            for skill in skills:
                profile_skills.add(skill.lower())

        matched_skills = job_skills.intersection(profile_skills)
        missing_skills = job_skills.difference(profile_skills)
        
        match_score = 0
        if job_skills:
            match_score = (len(matched_skills) / len(job_skills)) * 100

        # Score and rank projects by relevance to job description
        scored_projects = []
        for project in profile_data.get("projects", []):
            proj_tech = set(x.lower() for x in project.get("technologies", []))
            overlap = proj_tech.intersection(job_skills)
            score = len(overlap)
            scored_projects.append((score, project))
        
        # Sort by score descending (most relevant first)
        scored_projects.sort(key=lambda x: x[0], reverse=True)
        ranked_projects = [p for _, p in scored_projects]
        project_order = [p.get("name", "") for p in ranked_projects]

        return {
            "match_score": round(match_score, 2),
            "matched_skills": sorted(list(matched_skills)),
            "missing_skills": sorted(list(missing_skills)),
            "relevant_projects": ranked_projects,
            "project_order": project_order
        }

