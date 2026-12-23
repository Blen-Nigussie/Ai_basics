def predict_score(study_hours):
    if study_hours < 0:
        raise ValueError("Study hours cannot be negative.")
    weight = 8
    bias = 30

    predict = weight * study_hours + bias

    return predict

hours = [1,2,3,4,5]


for hour in hours:

    prediction = predict_score(hour)
    print(hour, prediction)