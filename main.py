from pyscript import display, document

def general_weighted_average(event):
    # Step 1: Clear outputs before showing new results
    display('', target="student_info", append=False)
    display('', target="summary", append=False)
    display('', target="output", append=False)

    # Step 2: Get the student's name
    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value

    # Step 3: Get grades and convert them to numbers
    try:
        science = float(document.getElementById('science').value)
        math = float(document.getElementById('math').value)
        english = float(document.getElementById('english').value)
        filipino = float(document.getElementById('filipino').value)
        ict = float(document.getElementById('ict').value)
        pe = float(document.getElementById('pe').value)
    except ValueError:
        # Handles missing or invalid input
        display('⚠️ Please enter valid numeric grades.', target='output', append=False)
        return

    # Step 4: Compute weighted average
    weighted_sum = (
        science * 5 +
        math * 5 +
        english * 5 +
        filipino * 3 +
        ict * 2 +
        pe * 1
    )
    total_units = 5 + 5 + 5 + 3 + 2 + 1
    gwa = weighted_sum / total_units

    # Step 5: Format summary with real line breaks
    summary = (
        f"Science: {science:.0f}\n"
        f"Math: {math:.0f}\n"
        f"English: {english:.0f}\n"
        f"Filipino: {filipino:.0f}\n"
        f"ICT: {ict:.0f}\n"
        f"PE: {pe:.0f}\n"
    )

    # Step 6: Display all results — append=False ensures it *replaces* old output
    display(f"Name: {first_name} {last_name}", target="student_info", append=False)
    display(summary, target="summary", append=False)
    display(f"Your General Weighted Average is: {gwa:.2f}", target="output", append=False)
