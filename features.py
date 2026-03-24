def extract_features(speed):
    if speed > 0:
        direction = "towards_road"
    else:
        direction = "away"
    
    return speed, direction