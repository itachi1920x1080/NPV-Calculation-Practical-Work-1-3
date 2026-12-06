def verify_npv(calculated_npv, expected_npv, project_name):

    difference = abs(calculated_npv - expected_npv)

    print(f"\nVerification: {project_name}")

    print(f"Calculated NPV: ${calculated_npv:,.2f}")
    print(f"Expected NPV:   ${expected_npv:,.2f}")

    if difference < 0.01:
        print("Status: PASSED")
        return True

    else:
        print("Status: FAILED")
        print(f"Difference: ${difference:,.2f}")
        return False