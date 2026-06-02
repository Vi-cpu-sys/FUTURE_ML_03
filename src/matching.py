def calculate_match_score(
    resume_skills,
    jd_skills
):

    matched_skills = (
        set(resume_skills)
        &
        set(jd_skills)
    )

    missing_skills = (
        set(jd_skills)
        -
        set(resume_skills)
    )

    score = (
        len(matched_skills)
        /
        len(jd_skills)
    ) * 100

    return (
        score,
        matched_skills,
        missing_skills
    )