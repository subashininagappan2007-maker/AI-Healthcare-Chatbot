def generate_explanation(report):

    explanation = []


    # Hemoglobin explanation
    if "Hemoglobin Status" in report:

        status = report["Hemoglobin Status"]


        if "Low" in status:

            explanation.append(
                "Your hemoglobin level is low. "
                "This may indicate anemia. "
                "Foods rich in iron like spinach, dates, and legumes may help."
            )


        elif "Normal" in status:

            explanation.append(
                "Your hemoglobin level is within the normal range."
            )


        else:

            explanation.append(
                "Your hemoglobin level is higher than the expected range."
            )


    # WBC explanation

    if "WBC Status" in report:

        status = report["WBC Status"]


        if "High" in status:

            explanation.append(
                "Your WBC count is elevated. "
                "It may indicate infection or inflammation."
            )


        elif "Normal" in status:

            explanation.append(
                "Your WBC count is within the normal range."
            )


        else:

            explanation.append(
                "Your WBC count is lower than normal."
            )


    return "\n\n".join(explanation)