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

        # Skills (Flattened)
        skills = profile_data.get("skills", {})
        flat_skills = []
        for items in skills.values():
            flat_skills.extend(items)

        if flat_skills:
            sections.append("Skills: " + ", ".join(sorted(set(flat_skills))))

        # Experience (Max 2 bullets)
        exp_lines = []
        for exp in profile_data.get("experience", []):
            header = f"{exp.get('role','')} @ {exp.get('company','')} ({exp.get('date','')})"
            bullets = exp.get("bullets") or [exp.get("description","")]
            bullet_line = "; ".join(bullets[:2])  # limit bullet count
            tech = ", ".join(exp.get("technologies", []))
            exp_lines.append(f"{header} | {bullet_line} | Tech: {tech}")

        if exp_lines:
            sections.append("Exp: " + " || ".join(exp_lines))

        # Projects
        proj_lines = []
        for proj in profile_data.get("projects", []):
            tech = ", ".join(proj.get("technologies", []))
            proj_lines.append(f"{proj.get('name','')} ({tech})")

        if proj_lines:
            sections.append("Projects: " + " | ".join(proj_lines))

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
            sections.append("Education: " + " || ".join(edu_lines))

        # Certifications
        cert_lines = []
        for cert in profile_data.get("certifications", []):
            cert_lines.append(f"{cert.get('name','')} ({cert.get('provider','')}, {cert.get('date','')})")
        if cert_lines:
            sections.append("Certs: " + " | ".join(cert_lines))

        return "\n".join(sections)