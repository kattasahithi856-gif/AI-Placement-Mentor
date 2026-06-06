from agents.Resume_agent import run_resume_agent
from agents.Roadmap_agent import run_roadmap_agent
from agents.Interview_agent import run_interview_agent
from agents.ProjectRecommendation_agent import run_projectrecommendation_agent
from agents.CompanyMatcher_agent import run_companymatcher_agent
while True:
    print("\n========================")
    print("AI PLACEMENT MENTOR")
    print("========================")
    print("1. Resume Analysis")
    print("2. Roadmap Generator")
    print("3. Interview Preparation")
    print("4. Project Suggestions")
    print("5. Company Matcher")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        run_resume_agent()


    elif choice == "2":
        run_roadmap_agent()
    elif choice == "3":
        run_interview_agent()

    elif choice == "4":
        run_projectrecommendation_agent()

    elif choice == "5":
        run_companymatcher_agent()


    elif choice == "6":
        print("Thank you for using AI Placement Mentor!")
        break

    else:
        print("Invalid Choice")