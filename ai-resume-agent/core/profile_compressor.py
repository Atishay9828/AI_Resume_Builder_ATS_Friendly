class ProfileCompressor:
    """
    Compresses the master profile JSON into a token-efficient text format.
    Reduces ~3k tokens down to ~800 tokens while preserving all essential info.
    """
    
    def compress(self, profile_data: dict) -> str:
        sections = []
        
        # Personal Info (1 line)
        info = profile_data.get("personal_info", {})
        name = info.get("name", "")
        email = info.get("email", "")
        phone = info.get("phone", "")
        location = info.get("location", "")
        github = info.get("github", "")
        linkedin = info.get("linkedin", "")
        sections.append(f"Name: {name}")
        sections.append(f"Contact: {email} | {phone} | {location}")
        sections.append(f"Links: {github} | {linkedin}")
        
        # Education (compact)
        edu_lines = []
        for edu in profile_data.get("education", []):
            degree = edu.get("degree", "")
            uni = edu.get("university", "")
            year = edu.get("year", "")
            score = edu.get("cgpa", edu.get("percentage", ""))
            coursework = ", ".join(edu.get("coursework", []))
            line = f"{degree} | {uni} | {year} | {score}"
            if coursework:
                line += f"\n  Coursework: {coursework}"
            edu_lines.append(line)
        if edu_lines:
            sections.append("Education:\n" + "\n".join(edu_lines))
        
        # Skills (flat grouped)
        skills = profile_data.get("skills", {})
        skill_lines = []
        for category, items in skills.items():
            label = category.replace("_", " ").title()
            skill_lines.append(f"{label}: {', '.join(items)}")
        if skill_lines:
            sections.append("Skills:\n" + "\n".join(skill_lines))
        
        # Experience (compressed bullets)
        exp_lines = []
        for exp in profile_data.get("experience", []):
            role = exp.get("role", "")
            company = exp.get("company", "")
            date = exp.get("date", "")
            location = exp.get("location", "")
            header = f"{role} | {company} | {location} | {date}"
            bullets = exp.get("bullets", [])
            if not bullets:
                desc = exp.get("description", "")
                if desc:
                    bullets = [desc]
            bullet_text = "\n".join(f"  - {b}" for b in bullets)
            tech = ", ".join(exp.get("technologies", []))
            entry = header
            if bullet_text:
                entry += "\n" + bullet_text
            if tech:
                entry += f"\n  Tech: {tech}"
            exp_lines.append(entry)
        if exp_lines:
            sections.append("Experience:\n" + "\n".join(exp_lines))
        
        # Projects (compressed)
        proj_lines = []
        for proj in profile_data.get("projects", []):
            name = proj.get("name", "")
            desc = proj.get("description", "")
            impact = proj.get("impact", "")
            tech = ", ".join(proj.get("technologies", []))
            github = proj.get("github", "")
            line = f"{name} – {desc}"
            if impact:
                line += f" | Impact: {impact}"
            line += f"\n  Tech: {tech}"
            if github:
                line += f"\n  GitHub: {github}"
            proj_lines.append(line)
        if proj_lines:
            sections.append("Projects:\n" + "\n".join(proj_lines))
        
        # Certifications (compact)
        cert_lines = []
        for cert in profile_data.get("certifications", []):
            name = cert.get("name", "")
            provider = cert.get("provider", "")
            date = cert.get("date", "")
            cert_lines.append(f"{name} | {provider} | {date}")
        if cert_lines:
            sections.append("Certifications:\n" + "\n".join(cert_lines))
        
        return "\n\n".join(sections)
