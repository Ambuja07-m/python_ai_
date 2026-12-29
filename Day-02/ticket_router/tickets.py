tickets = [
    {
        "id": "T101",
        "message": "I was charged twice for the same monthly subscription. Please refund the extra payment.",
        "category": "Billing",
        "priority": "High",
        "assigned_team": "Finance Team"
    },
    {
        "id": "T102",
        "message": "My parcel has not arrived even though the tracking page says it was delivered.",
        "category": "Delivery",
        "priority": "High",
        "assigned_team": "Logistics Team"
    },
    {
        "id": "T103",
        "message": "I cannot reset my password because the verification email never reaches my inbox.",
        "category": "Account Access",
        "priority": "Medium",
        "assigned_team": "Account Support"
    },
    {
        "id": "T104",
        "message": "The headphones I received have no sound in the left ear.",
        "category": "Product Issue",
        "priority": "Medium",
        "assigned_team": "Technical Team"
    },
    {
        "id": "T105",
        "message": "Please update the phone number linked to my customer account.",
        "category": "Account Access",
        "priority": "Low",
        "assigned_team": "Account Support"
    }
]

if __name__ == "__main__":
    for ticket in tickets:
        print(f"\nTicket: {ticket['id']}")
        print(f"Message: {ticket['message']}")
        print(f"Category: {ticket['category']}")
        print(f"Priority: {ticket['priority']}")
        print(f"Assigned Team: {ticket['assigned_team']}")
