from medical_explainer import generate_explanation


sample_result = {

"Hemoglobin":10.5,

"Hemoglobin Status":
"Low - Possible anemia",

"WBC":13000,

"WBC Status":
"High - Possible infection"

}


answer = generate_explanation(sample_result)


print(answer)