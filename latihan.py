scores = [80,90,70,60,50,30]

def check_score(score):
    if score >= 90:
        return "A" 
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

for score in scores:
    print(f"Score: {score}, Grade: {check_score(score)}")