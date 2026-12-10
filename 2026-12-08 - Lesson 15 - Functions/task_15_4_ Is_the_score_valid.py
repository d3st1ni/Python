def valid_score(score):
    if score <= 100:
        return True
    elif score >= 0:
        return True
    else:
        return False
    
print(valid_score(100))
print(valid_score(0))
print(valid_score(101))