from health_knowledge import health_knowledge


def explain(parameter, mode="simple"):

    if parameter not in health_knowledge:
        return "Sorry, I don't have information about that test."

    info = health_knowledge[parameter]

    if mode.lower() == "kid":
        return info["kid"]

    return f"""
What is it?
{info['what_is_it']}

Normal Range:
{info['normal_range']}

Possible Symptoms:
{', '.join(info['symptoms'])}

General Foods:
{', '.join(info['foods'])}

Doctor Advice:
{info['doctor']}
"""