
VALID_INCIDENT_TYPES = ["lost id", "room issue", "lab equipment damage", "bullying"]
ALLOWED_STATUSES = ["On Progress", "For Review", "Completed", "Rejected", "Needs Revision"]


reports = []
next_report_id = 1


def main():
    while True:
        print("==STUDENT INCIDENT REPORT MANAGEMENT SYSTEM==")
        print("1. Submit a new report")
        print("2. Review all submitted reports")
        print("3. Update report status")
        print("4. Count reports by status")
        print("5. Exit")
        
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            submit_report()
        elif choice == "2":
            review_all_reports()
        elif choice == "3":
            update_report_status()
        elif choice == "4":
            count_reports_by_status()
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid selection. Please enter a number from 1 to 5.\n")


if __name__ == "__main__":
    main()


def evaluate_initial_status(incident_type, priority, description, evidence_attached):
    """
    Evaluates business logic rules to assign initial status upon submission:
    - Invalid incident type -> Rejected
    - Short description (< 15 chars) -> Needs Revision
    - High priority + evidence attached -> For Review
    - Complete & non-urgent -> On Progress
    """
    if incident_type.strip().lower() not in VALID_INCIDENT_TYPES:
        return "Rejected"
    
    if len(description.strip()) < 15:
        return "Needs Revision"
    
    if priority.strip().lower() == "high" and evidence_attached:
        return "For Review"
    
    return "On Progress"


def submit_report():
    global next_report_id

    print("==SUBMIT NEW REPORT==")
    reporter_name = input("Enter reporter name: ").strip()
    incident_type = input("Enter incident type (lost id / room issue / lab equipment damage / bullying):\n").strip()
    priority = input("Enter priority (low / medium / high):\n").strip()
    description = input("Enter incident description:\n").strip()
    evidence_input = input("Is there evidence attached? (yes/no):\n").strip().lower()

    evidence_attached = (evidence_input == "yes")

    
    status = evaluate_initial_status(incident_type, priority, description, evidence_attached)

   
    report = {
        "id": next_report_id,
        "reporter_name": reporter_name,
        "incident_type": incident_type,
        "priority": priority,
        "description": description,
        "evidence_attached": evidence_attached,
        "status": status
    }

    reports.append(report)
    print("Report submitted successfully.")
    print(f"Assigned Report ID: {next_report_id}")
    print(f"Current Status: {status}")

    next_report_id += 1


def review_all_reports():
    print("==ALL SUBMITTED REPORTS==")
    if not reports:
        print("No reports found.\n")
        return

    for report in reports:
        print(f"Report ID: {report['id']}")
        print(f"Reporter Name: {report['reporter_name']}")
        print(f"Incident Type: {report['incident_type']}")
        print(f"Priority: {report['priority']}")
        print(f"Description: {report['description']}")
        print(f"Evidence Attached: {report['evidence_attached']}")
        print(f"Current Status: {report['status']}\n")


def update_report_status():
    print("==UPDATE REPORT STATUS==")
    if not reports:
        print("No reports available to update.\n")
        return

    review_all_reports()

    try:
        report_id = int(input("Enter Report ID to update: "))
    except ValueError:
        print("Invalid Report ID input.\n")
        return

    target_report = None
    for r in reports:
        if r["id"] == report_id:
            target_report = r
            break

    if not target_report:
        print("Report ID not found.\n")
        return

    print(f"Current Status: {target_report['status']}")
    print(f"Allowed New Status: {', '.join(ALLOWED_STATUSES)}")
    new_status = input("Enter new status: ").strip()

   
    matched_status = next((s for s in ALLOWED_STATUSES if s.lower() == new_status.lower()), None)

    if matched_status:
        target_report["status"] = matched_status
        print("Status updated successfully.")
        print(f"New Status: {matched_status}\n")
    else:
        print("Invalid status choice.\n")


def count_reports_by_status():
    print("==REPORT STATUS COUNTS==")
    for_review = sum(1 for r in reports if r["status"] == "For Review")
    completed = sum(1 for r in reports if r["status"] == "Completed")
    on_progress = sum(1 for r in reports if r["status"] == "On Progress")

    print(f"For Review: {for_review}")
    print(f"Completed: {completed}")
    print(f"On Progress: {on_progress}\n")

