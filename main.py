import sys

def classify_ai_system_risk(
    used_in_critical_infrastructure: bool,
    used_for_employment_decisions: bool,
    used_for_law_enforcement_justice: bool,
    is_safety_component: bool,
    used_for_biometric_identification: bool
) -> str:
    """
    Classifies an AI system's risk level based on simplified EU AI Act criteria.
    This is a simplified model for demonstration purposes.
    """
    # The EU AI Act defines 'high-risk' systems based on their intended purpose
    # and the potential harm they can cause to fundamental rights. Annex III lists
    # specific areas. This function simulates a basic check against some common high-risk categories.

    if used_in_critical_infrastructure:
        # Example: AI systems used in the management and operation of critical infrastructure
        # (e.g., water, gas, electricity, transport) are typically high-risk under the EU AI Act.
        return "High-Risk (Critical Infrastructure)"
    if used_for_employment_decisions:
        # Example: AI systems intended to be used for recruitment or selection of persons,
        # making decisions affecting terms of work-related relationships, promotion,
        # or task allocation are high-risk.
        return "High-Risk (Employment Decisions)"
    if used_for_law_enforcement_justice:
        # Example: AI systems used by law enforcement or judicial authorities for
        # risk assessment of individuals, polygraphs, or evidence evaluation are high-risk.
        return "High-Risk (Law Enforcement/Justice)"
    if is_safety_component:
        # Example: AI systems intended to be used as a safety component of products
        # (e.g., medical devices, aviation, vehicles) are high-risk.
        return "High-Risk (Safety Component)"
    if used_for_biometric_identification:
        # Example: AI systems intended for real-time and post-remote biometric identification
        # of natural persons in publicly accessible spaces are generally high-risk.
        return "High-Risk (Biometric Identification)"

    # If none of the simplified high-risk criteria are met, it might fall into
    # limited or minimal risk categories, or require further detailed assessment.
    return "Potentially Not High-Risk (Requires Further Assessment)"

def get_user_input(prompt: str) -> bool:
    while True:
        response = input(f"{prompt} (yes/no): ").strip().lower()
        if response in ['yes', 'y']:
            return True
        elif response in ['no', 'n']:
            return False
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

if __name__ == "__main__":
    print("\n--- EU AI Act Simplified Risk Assessment Tool ---")
    print("Answer the following questions to assess if your AI system is High-Risk under simplified criteria.\n")

    q_critical_infra = get_user_input("Is the AI system used in critical infrastructure (e.g., energy, transport, water)?")
    q_employment = get_user_input("Is the AI system used for employment decisions (e.g., hiring, promotion, task allocation)?")
    q_law_enforcement = get_user_input("Is the AI system used for law enforcement or justice administration?")
    q_safety_component = get_user_input("Is the AI system a safety component in a product (e.g., medical device, vehicle)?")
    q_biometric = get_user_input("Is the AI system used for biometric identification of individuals?")

    risk_level = classify_ai_system_risk(
        used_in_critical_infrastructure=q_critical_infra,
        used_for_employment_decisions=q_employment,
        used_for_law_enforcement_justice=q_law_enforcement,
        is_safety_component=q_safety_component,
        used_for_biometric_identification=q_biometric
    )

    print(f"\n--- Assessment Result ---")
    print(f"Based on your answers, the AI system is classified as: {risk_level}")
    if "High-Risk" in risk_level:
        print("\nThis classification implies significant compliance obligations under the EU AI Act.")
        print("Further detailed assessment against the full Annex III criteria is strongly recommended.")
    else:
        print("\nWhile not classified as High-Risk by these simplified criteria, other risk categories (Limited, Minimal) still apply.")
        print("A full compliance assessment is always advisable for any AI system operating in the EU.")
