def opportunity_score(velocity:float,fit:float,competition:float,originality:float=75,monetization:float=60)->float:
    """Transparent V1 score: reward momentum, fit, originality and revenue; penalize saturation."""
    values=(velocity,fit,competition,originality,monetization)
    if any(v<0 or v>100 for v in values): raise ValueError("score inputs must be from 0 to 100")
    return round(.30*velocity+.30*fit+.15*(100-competition)+.15*originality+.10*monetization,1)

