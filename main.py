from dotenv import load_dotenv
from chains.interviewer import create_interviewer_chain

load_dotenv()

# Create the chain
interviewer = create_interviewer_chain()

# Start the interview
response = interviewer.invoke({
    "interview_type": "technical Python",
    "level": "senior",
    "focus_area": "Python fundamentals and best practices",
    "question_number": 1,
    "total_questions": 5,
    "input": "Please start the interview with your first question."
})

print(f"Interviewer: {response}")


