def explain(report):

    answer="👶 Kid Mode Health Report\n\n"

    for test,data in report.items():

        answer+=f"🩺 {test}\n"

        answer+=f"Result : {data['Value']}\n"

        answer+=f"Status : {data['Status']}\n"

        answer+=f"{data['Message']}\n\n"


    answer+="👨‍⚕ Please discuss these results with your doctor."

    return answer