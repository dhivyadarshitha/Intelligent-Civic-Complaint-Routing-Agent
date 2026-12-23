# Intelligent Civic Complaint Routing Agent

## Project Overview
The Intelligent Civic Complaint Routing Agent is a system designed to classify civic complaints and automatically route them to the appropriate department. It helps simplify complaint management and reduce manual classification.

## Technologies Used
- Python – Complaint processing and classification logic
- Streamlit – User interface
- LangGraph – Complaint processing workflow
- SQLite – Database storage
- Rule-Based Classification – Keyword-based complaint categorization

## Features
- Citizen complaint submission
- Automatic complaint category classification
- Department assignment
- Automatic Ticket ID generation
- Complaint history
- Reports and analytics
- Category-wise complaint statistics

## Complaint Categories
- Road Maintenance
- Sanitation
- Electricity
- Water Supply
- Unknown / Clarification Required

## Project Workflow
1. Citizen enters name, location, and complaint.
2. Complaint is submitted through Streamlit.
3. LangGraph manages the classification workflow.
4. Rule-based logic identifies the category and department.
5. Complaint details are saved in SQLite.
6. A unique Ticket ID is generated.
7. Complaint history and analytics are displayed.

## Installation and Execution

### Requirements
- Python
- Streamlit
- LangGraph
- SQLite

### Steps
1. Clone the repository.
2. Install the required packages:
   `pip install -r requirements.txt`
3. Run the application:
   `streamlit run app.py`

## Future Enhancements
- Machine Learning or LLM-based complaint classification
- Real-time complaint tracking
- Admin dashboard
- Email and SMS notifications
- Integration with actual municipal departments
- Online deployment

## Current Implementation
The current implementation uses rule-based keyword classification within a LangGraph workflow. Complaint submission, department routing, Ticket ID generation, SQLite storage, complaint history, and reports are implemented.
