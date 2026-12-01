from disease_predictor import predict_disease

sample = {

    "Hemoglobin":10.5,
    "Hemoglobin Status":"Low",

    "WBC":13000,
    "WBC Status":"High"

}

result = predict_disease(sample)

for disease in result:

    print("----------------------")
    print("Disease :", disease["Disease"])
    print("Reason :", disease["Reason"])
    print("Recommendation :", disease["Recommendation"])