class KeywordMatcher:
    def match(self, job_criteria: dict, profile_data: dict) -> dict:
        """
        Compare job keywords vs master profile skills.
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

        # Find relevant projects
        relevant_projects = []
        for project in profile_data.get("projects", []):
            proj_tech = set(x.lower() for x in project.get("technologies", []))
            if proj_tech.intersection(job_skills):
                relevant_projects.append(project)

        return {
            "match_score": round(match_score, 2),
            "matched_skills": list(matched_skills),
            "missing_skills": list(missing_skills),
            "relevant_projects": relevant_projects
        }
