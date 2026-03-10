class ProfileCompressor:
    """
    Compress profile JSON into minimal text context for LLM.
    """

    def compress(self, profile_data: dict) -> str:
        sections = []

        # Personal Info
        info = profile_data.get("personal_info", {})
        sections.append(
            f"{info.get('name','')} | {info.get('email','')} | {info.get('phone','')} | {info.get('location','')}"
        )

        # Skills (Categorized)
        skills = profile_data.get("skills", {})
        skill_lines = []
        for category, items in skills.items():
            if items:
                # Capitalize category name (e.g. data_analysis -> Data Analysis)
                cat_name = category.replace('_', ' ').title()
                skill_lines.append(f"{cat_name}: " + ", ".join(items))
                
        if skill_lines:
            sections.append("Skills:\n" + "\n".join(skill_lines))

        # Experience
        exp_lines = []
        for exp in profile_data.get("experience", []):
            header = f"Role: {exp.get('role','')} | Company: {exp.get('company','')} | Date: {exp.get('date','')}"
            bullets = exp.get("bullets") or [exp.get("description","")]
            bullet_line = "\n".join([f"* {b}" for b in bullets])
            tech = ", ".join(exp.get("technologies", []))
            exp_lines.append(f"{header}\n{bullet_line}\nTech: {tech}")

        if exp_lines:
            sections.append("Experience:\n" + "\n\n".join(exp_lines))

        # Projects
        proj_lines = []
        for proj in profile_data.get("projects", []):
            name = proj.get("name", "")
            github = proj.get("github", "")
            if github and not github.startswith("http"):
                github = "https://" + github
            header = f"[{name}]({github})" if github else name
            
            tech = ", ".join(proj.get("technologies", []))
            bullets = []
            if proj.get("description"): bullets.append(proj.get("description"))
            if proj.get("impact"): bullets.append(proj.get("impact"))
            bullet_line = "\n".join([f"* {b}" for b in bullets])
            
            proj_lines.append(f"{header}\n{bullet_line}\nTech: {tech}")

        if proj_lines:
            sections.append("Projects:\n" + "\n\n".join(proj_lines))

        # Education
        edu_lines = []
        for edu in profile_data.get("education", []):
            score = edu.get("cgpa", edu.get("percentage", ""))
            coursework = ", ".join(edu.get("coursework", []))
            line = f"{edu.get('degree','')} | {edu.get('university','')} | {edu.get('year','')} | {score}"
            if coursework:
                line += f" | Coursework: {coursework}"
            edu_lines.append(line)
        if edu_lines:
            sections.append("Education:\n" + "\n".join(edu_lines))

        # Certifications
        cert_lines = []
        for cert in profile_data.get("certifications", []):
            name = cert.get("name", "")
            provider = cert.get("provider", "")
            date = cert.get("date", "")
            url = cert.get("url", "")
            cert_data = f"{name}\n{provider} | {date}"
            if url:
                cert_data += f"\n[View Certificate]({url})"
            cert_lines.append(cert_data)
        if cert_lines:
            sections.append("Certifications:\n" + "\n\n".join(cert_lines))

        return "\n".join(sections)