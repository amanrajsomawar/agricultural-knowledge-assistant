# Multi-Agent Agricultural Advisory System Using Agentic AI

## Project Overview

The **Multi-Agent Agricultural Advisory System** is an Agentic AI-based application developed using Python, LangGraph, and Streamlit. It analyzes user-provided soil and weather parameters and generates preliminary agricultural recommendations through multiple specialized agents.

The system consists of four agents that collaborate through a LangGraph workflow:

1. Soil Analysis Agent
2. Weather Analysis Agent
3. Crop Recommendation Agent
4. Advisory Agent

The application also includes input validation, error handling, agent execution logs, conditional workflow routing, and a human-in-the-loop approval mechanism.

## Project Objectives

- Develop a multi-agent agricultural advisory application.
- Analyze soil nutrient values and soil pH.
- Evaluate weather conditions using temperature, humidity, and rainfall.
- Generate preliminary crop recommendations.
- Coordinate specialized agents using LangGraph.
- Implement shared state management and conditional routing.
- Handle invalid inputs and execution errors.
- Provide an interactive Streamlit dashboard.
- Implement human approval and rejection functionality.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangGraph | Multi-agent workflow orchestration |
| Streamlit | Interactive web application |
| Pandas | Data manipulation support |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning library included in the environment |
| Python-dotenv | Environment variable support |
| Requests | HTTP communication support |

## System Architecture

The application follows a sequential multi-agent architecture.

**Workflow:**

User Input → Streamlit Application → LangGraph Workflow → Soil Analysis Agent → Weather Analysis Agent → Crop Recommendation Agent → Advisory Agent → Human Review

The user can approve or reject the generated advisory.

If an agent encounters an error, the workflow stops and displays the error instead of continuing with incomplete results.

## Agents and Their Responsibilities

### 1. Soil Analysis Agent
- Evaluates nitrogen, phosphorus, potassium, and soil pH.
- Uses predefined conditions for preliminary soil analysis.
- Validates soil inputs.
- Records execution logs and errors.

### 2. Weather Analysis Agent
- Evaluates temperature, humidity, and rainfall.
- Applies predefined conditions to generate weather observations.
- Validates weather inputs.
- Records execution logs and errors.

### 3. Crop Recommendation Agent
- Uses soil and weather parameters.
- Applies simplified rule-based conditions.
- Generates preliminary recommendations for:
  - Rice
  - Wheat
  - Maize
  - Cotton
  - Groundnut

### 4. Advisory Agent
- Combines soil analysis, weather analysis, and crop recommendations.
- Generates a consolidated agricultural advisory.
- Marks the advisory as requiring human approval.

## Project Features

- Multi-agent architecture.
- LangGraph workflow orchestration.
- Shared state management.
- Soil and weather analysis.
- Rule-based crop recommendations.
- Input validation.
- Error handling and conditional workflow termination.
- Agent execution logs.
- Interactive Streamlit dashboard.
- Human-in-the-loop approval and rejection.
- Download functionality for approved advisories.

## Input Parameters

The application accepts seven user inputs.

| Parameter | Validation Range |
|---|---|
| Nitrogen | 0–300 |
| Phosphorus | 0–200 |
| Potassium | 0–300 |
| Soil pH | 0–14 |
| Temperature | -10°C to 60°C |
| Humidity | 0–100% |
| Rainfall | 0–1000 mm |

These are application validation boundaries, not recommended agricultural ranges.

## Project Structure

```text
multi-agent-agricultural-advisory/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
│
├── src/
│   ├── agents/
│   │   ├── soil_agent.py
│   │   ├── weather_agent.py
│   │   ├── crop_agent.py
│   │   └── advisory_agent.py
│   │
│   ├── tools/
│   │   ├── soil_tool.py
│   │   ├── weather_tool.py
│   │   └── crop_tool.py
│   │
│   ├── state.py
│   └── workflow.py
│
├── tests/
│   ├── test_scenarios.py
│   ├── test_validation.py
│   ├── test_error_handling.py
│   └── test_approval.py
│
├── results/
│
└── reports/
    └── project_report.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/multi-agent-agricultural-advisory.git
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Navigate to the Project Directory

```bash
cd multi-agent-agricultural-advisory
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

Enter the soil and weather parameters and click **Generate Advisory** to execute the multi-agent workflow.

Review the generated results and approve or reject the advisory.

## Running the Tests

Run the following commands individually from the project root directory.

### Normal Workflow Tests

```bash
python -m tests.test_scenarios
```

### Input Validation Tests

```bash
python -m tests.test_validation
```

### Error Handling Tests

```bash
python -m tests.test_error_handling
```

### Human Approval Tests

```bash
python -m tests.test_approval
```

## Testing Results

The implemented test modules produced the following results:

| Test Category | Result |
|---|---|
| Normal Workflow Scenarios | 10/10 Passed |
| Input Validation | 10/10 Passed |
| Error Propagation | Passed |
| Pending Approval | Passed |
| Human Approval | Passed |
| Human Rejection | Passed |

These tests verify the implemented workflow and application behavior. They do not measure agricultural prediction accuracy.

## API Key Requirement

This project does not require an external API key.

The current implementation uses manually entered soil and weather values and predefined rule-based conditions. It does not depend on Gemini, OpenAI, or a live weather API.

## Limitations

- Crop recommendations use simplified rule-based conditions.
- Recommendations have not been validated against real agricultural outcomes.
- No trained machine learning model is used in the current implementation.
- Live weather data is not integrated.
- The application depends on user-provided inputs.
- Recommendations are preliminary and should not replace professional agricultural advice.

## Future Enhancements

- Integration with real agricultural datasets.
- Machine learning-based crop recommendations.
- Live weather API integration.
- Region-specific agricultural information.
- Large Language Model integration.
- Additional agents for irrigation, fertilizers, pests, and crop diseases.
- Evaluation using real agricultural data and expert feedback.

## Conclusion

The Multi-Agent Agricultural Advisory System demonstrates the application of Agentic AI through specialized agents, shared state management, and LangGraph workflow orchestration.

The Streamlit interface provides an interactive platform for entering agricultural parameters, reviewing preliminary recommendations, and approving or rejecting the generated advisory.

The project demonstrates important Agentic AI concepts, including agent specialization, collaboration, conditional execution, error handling, and human supervision.

## References

1. LangGraph Documentation: https://docs.langchain.com/oss/python/langgraph/overview
2. Streamlit Documentation: https://docs.streamlit.io/
3. Python Documentation: https://docs.python.org/3/
4. Pandas Documentation: https://pandas.pydata.org/docs/
5. NumPy Documentation: https://numpy.org/doc/
6. Scikit-learn Documentation: https://scikit-learn.org/stable/