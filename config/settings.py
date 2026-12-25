def calculate_risk_score(
    high_value=False,
    repeated=False,
    unusual_time=False,
    failed=False,
    abnormal_frequency=False,
    location_anomaly=False
):

    score = 0

    if high_value:
        score += 20

    if repeated:
        score += 15

    if unusual_time:
        score += 10

    if failed:
        score += 20

    if abnormal_frequency:
        score += 25

    if location_anomaly:
        score += 30

    return score

def classify_risk(score):

    if score >= 70:
        return "Critical Risk"

    elif score >= 50:
        return "High Risk"

    elif score >= 25:
        return "Medium Risk"

    else:
        return "Low Risk"