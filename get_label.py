def get_label(score):
    if score > 0.5:
        return "POSITIVE"
    elif score < -0.5:
        return "NEGATIVE"
    else:
        return "NEUTRAL"
