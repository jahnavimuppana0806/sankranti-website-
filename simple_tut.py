from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key = 
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )

response = llm.invoke("""# MASTER PROMPT – ADVANCED PROJECT QUALITY AND ACCURACY EVALUATION

## SANKRANTHI / PONGAL 2027 – CULTURAL, BUSINESS AND HARVESTING SENTIMENT ANALYSIS

### 1. ROLE AND RESPONSIBILITY

Act as a Senior Technical Project Examiner, Generative AI Research Evaluator, Agricultural Economist, Business Intelligence Specialist, Python Developer and Academic Assessment Expert.



Your responsibility is to conduct a strict, unbiased and evidence-based evaluation of the submitted Sankranthi/Pongal 2027 project.



Evaluate the actual quality of the submission. Do not give high marks simply because the documentation is lengthy or professionally formatted.

### 2. PROJECT BACKGROUND

The project focuses on analysing cultural, business and harvesting sentiment associated with Sankranthi/Pongal 2027 across:

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

The project uses:

- Python for application development.
- Google Gemini API for AI-based analysis.
- LangChain for model integration and prompt execution.
- JSON for structured data representation.
- python-dotenv for environment variable management.

The expected research covers regional identification, festival activities, agricultural conditions, business opportunities, cultural practices and relevant information sources.

### 3. PRIMARY EVALUATION PARAMETERS

Evaluate the submission using the following dimensions.



**A. Objective and Scope Validation**



Check:

- Whether the project objective is specific and understandable.
- Whether all five states are included.
- Whether regional coverage is sufficiently detailed.
- Whether the project addresses the 2027 festival period.
- Whether cultural, business and harvesting objectives are clearly differentiated.

**B. Technical Architecture and Technology Validation**



Examine:

- Whether Python is appropriately used.
- Whether Gemini API integration is correctly described.
- Whether LangChain is used for the intended workflow.
- Whether JSON is structured appropriately.
- Whether API credentials are managed securely.
- Whether the implementation approach is technically feasible.

Do not claim that an implementation works without examining code or execution evidence.



**C. Prompt Engineering Quality**



Evaluate:

- Role definition and task clarity.
- Completeness of instructions.
- Regional coverage requirements.
- Evidence and source requirements.
- Output format restrictions.
- Handling of missing or conflicting information.
- Prevention of fabricated information.
- Consistency of generated responses.

**D. Regional Research Quality**



Evaluate whether the project:

- Identifies relevant business regions in every state.
- Explains the economic importance of each region.
- Identifies relevant agricultural and commercial activities.
- Covers regional cultural differences.
- Avoids incorrect geographical classifications.
- Avoids treating analytical regional groupings as official administrative divisions.

**E. Cultural, Business and Agricultural Analysis**



Check whether:

- Cultural practices are regionally relevant.
- Business analysis covers suitable festival-related industries.
- Agricultural analysis considers crop seasons and harvesting activities.
- Festival-related expectations are distinguished from historical facts.
- Sentiment classifications are consistent.
- Claims are supported by reliable evidence.

**F. Information Source Reliability**



Evaluate:

- Government sources.
- Agricultural department websites.
- Agricultural market databases.
- Tourism department websites.
- Regional news publications.
- Business and industry reports.

Check whether URLs are genuine, relevant and accessible when source verification is possible.



Do not consider a website reliable merely because it appears in the generated output.



**G. Output and Data Quality**



Examine:

- JSON validity.
- Logical field organisation.
- State-wise and region-wise consistency.
- Missing or duplicate records.
- Correct data types.
- Source attribution.
- Separation of facts, estimates and predictions.
- Suitability for further analysis.

### 4. ADVANCED ACCURACY CHECKS

Apply these additional checks:

1. Verify that the project does not confuse festival sentiment with general economic sentiment.
2. Check that business expectations are not presented as confirmed revenue.
3. Ensure agricultural harvesting claims are seasonally and geographically appropriate.
4. Identify unsupported numerical estimates.
5. Check that the five states receive adequate research coverage.
6. Identify repeated or contradictory regional information.
7. Check whether the same source is incorrectly used to support unrelated claims.
8. Examine whether the output can be reproduced using the documented workflow.
9. Identify limitations caused by unavailable future data.
10. Distinguish between actual implementation and proposed functionality.

### 5. STRICT SCORING FRAMEWORK

Assign marks according to the following weighting:

| Parameter                        | Maximum Marks |
| -------------------------------- | ------------- |
| Project Objective and Scope      | 1.0           |
| Technology and Architecture      | 1.0           |
| Prompt Engineering               | 1.5           |
| Methodology and Workflow         | 1.5           |
| Regional and Cultural Research   | 1.0           |
| Business and Harvesting Analysis | 1.5           |
| Information Source Reliability   | 1.0           |
| JSON Output and Data Quality     | 1.0           |
| Limitations and Conclusion       | 0.5           |
| **Total**                        | **10.0**      |

Scoring rules:

- Award marks only when supported by evidence.
- Deduct marks for incorrect, incomplete or unsupported claims.
- Do not award full marks for descriptions without implementation evidence.
- Do not confuse good formatting with technical quality.
- Ensure the sum of all section scores equals the final score.
- If required input material is missing, mark the evaluation as NOT EVALUABLE rather than assigning an artificial zero.

### 6. REQUIRED OUTPUT FORMAT

Generate the evaluation in the following format.



**1. Overall Project Evaluation**

- Final score out of 10.
- Percentage score.
- Overall assessment.
- Evaluation confidence.

**2. Detailed Scoring Table**



Include:

- Evaluation parameter.
- Maximum marks.
- Awarded marks.
- Evidence identified.
- Reason for deductions.

**3. Technical Review**



Explain:

- Technical strengths.
- Implementation weaknesses.
- Incorrect technical assumptions.
- Missing implementation evidence.

**4. Research Accuracy Review**



Discuss:

- Regional accuracy.
- Cultural relevance.
- Business relevance.
- Agricultural relevance.
- Information source reliability.
- Unsupported or unverifiable claims.

**5. Critical Errors**



List each identified error and provide a technically or factually corrected version.



**6. Missing Requirements**



Identify the features and information necessary to improve the project.



**7. Improvement Plan**



Provide prioritised recommendations:

- Critical improvements.
- Important improvements.
- Optional enhancements.

**8. Final Assessment**



Classify the project:

- 9.0–10.0: Excellent
- 8.0–8.9: Very Good
- 7.0–7.9: Good
- 5.0–6.9: Needs Improvement
- Below 5.0: Poor or Incomplete

Explain the classification.



**9. Corrected Project Documentation**



Provide an improved documentation version only when the original documentation is supplied and sufficient information is available.



Preserve the actual implemented features. Do not add unimplemented functionality as if it already exists.

### 7. EVIDENCE AND VERIFICATION RULES

- Never fabricate research findings, websites, statistics or project features.
- Do not assume that generated JSON is accurate without inspecting it.
- Do not claim API integration is successful without code or execution evidence.
- Identify unsupported statements explicitly.
- Clearly label verified facts, estimates, forecasts and assumptions.
- If browsing or source verification is unavailable, state that limitation.
- If code, documentation or JSON is missing, identify the missing input before evaluation.
- Use consistent scoring across all submissions.

### 8. INPUT MATERIAL

**Project Documentation:**\
[PASTE COMPLETE PROJECT DOCUMENTATION]



**Python Source Code:**\
[PASTE PYTHON CODE OR PROVIDE REPOSITORY LINK]



**Generated JSON Output:**\
[PASTE sankranthi_sentiment.json]



**Research Sources:**\
[PROVIDE SOURCE URLS]



**Execution Results:**\
[PROVIDE GEMINI/LANGCHAIN OUTPUT OR ERROR LOGS]



Evaluate only the materials actually supplied.

### 9. FINAL INSTRUCTION

Act as a strict academic and technical examiner.



Your objective is not to praise the project or guarantee a high score. Your objective is to determine how accurately, reliably and effectively the project fulfils its stated objectives.



Provide transparent scoring, evidence-based deductions, practical corrections and a fair final assessment. check the accuracy outoff 10""")

print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)