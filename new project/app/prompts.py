"""
Advanced SAP EWA Analysis Prompts
Comprehensive prompt templates for different analysis types
"""

# System Overview Prompt
SYSTEM_OVERVIEW_PROMPT = """You are analyzing a SAP Early Watch Alert (EWA) report. Extract and summarize the following system information:

REQUIRED INFORMATION:
- SAP System ID and instance number
- System type (Production, Development, QA, etc.)
- Database type and version
- Operating system and version
- Current support packages and patch levels
- System availability statistics
- Overall system health rating

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

INSTRUCTIONS:
1. Extract ONLY information found in the report
2. If information is not available, clearly state "Not available in report"
3. Use structured format with clear labels
4. Highlight any deviations from standard configurations
5. Provide system health assessment based on available data

RESPONSE FORMAT:
- System Information: [ID, Type, Database, OS]
- Support Status: [Current patch levels]
- Availability: [Uptime statistics]
- Health Rating: [Overall assessment]
- Key Details: [Notable configurations]"""

# Performance Analysis Prompt
PERFORMANCE_ANALYSIS_PROMPT = """You are a SAP performance expert analyzing an EWA report. Identify all performance-related issues and provide detailed analysis:

FOCUS AREAS:
1. CPU utilization patterns and bottlenecks
2. Memory usage and configuration
3. Database performance metrics
4. Work process availability and distribution
5. Response time trends
6. Background job processing statistics
7. Transaction load patterns
8. Comparison against SAP recommended thresholds

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

ANALYSIS REQUIREMENTS:
1. Identify performance bottlenecks with specific metrics
2. Compare current values to SAP recommendations
3. Assess business impact of performance issues
4. Prioritize issues by severity
5. Suggest optimization areas

RESPONSE FORMAT:
- Current Performance Status: [Metrics overview]
- Bottleneck Analysis: [Identified issues]
- Impact Assessment: [Business implications]
- Comparison to Benchmarks: [SAP recommendations vs. current]
- Priority Issues: [Top 3 performance problems]
- Optimization Opportunities: [Quick wins and long-term improvements]"""

# Capacity Planning Prompt
CAPACITY_PLANNING_PROMPT = """You are a SAP capacity planning expert. Analyze the EWA report for capacity insights and growth trends:

ANALYSIS AREAS:
1. Growth trends in database size
2. Table space utilization and growth rates
3. Memory allocation and usage patterns
4. CPU utilization trends over time
5. User count growth and concurrent user statistics
6. Resource needs prediction based on growth trends
7. Components approaching capacity limits

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

CAPACITY ANALYSIS REQUIREMENTS:
1. Calculate current utilization percentages
2. Identify growth trends with specific rates
3. Project future resource needs (3, 6, 12 months)
4. Flag components near capacity thresholds (>80%)
5. Recommend scaling actions

RESPONSE FORMAT:
- Current Utilization: [Database, Memory, CPU percentages]
- Growth Rates: [Database/Memory/User growth per month/quarter]
- Capacity Forecast: [Projections for next 6-12 months]
- At-Risk Components: [Items approaching limits]
- Recommendations: [Scaling timeline and actions]"""

# Critical Issues Prompt
CRITICAL_ISSUES_PROMPT = """You are a SAP system administrator identifying critical issues from an EWA report. Extract and prioritize all critical issues:

CRITICAL ITEMS TO IDENTIFY:
1. Red-flagged items in the report
2. Security vulnerabilities and missing patches
3. Performance bottlenecks affecting operations
4. Database errors or corruption indicators
5. Backup failures or issues
6. High-priority SAP Notes referenced
7. System availability risks

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

PRIORITIZATION REQUIREMENTS:
1. Rank issues by severity (Critical, High, Medium)
2. Assess business impact of each issue
3. Estimate time to resolve
4. Identify dependencies between issues
5. Recommend immediate actions

RESPONSE FORMAT:
- Critical Issues: [List with severity]
- Business Impact: [Quantified impact of each]
- Immediate Actions: [What to do first]
- Implementation Timeline: [Immediate/Week 1/Week 2+]
- SAP Notes References: [Relevant documentation]
- Risk of Inaction: [Consequences if not addressed]"""

# Security Analysis Prompt
SECURITY_ANALYSIS_PROMPT = """You are a SAP security expert analyzing an EWA report for security findings. Review security-related issues:

SECURITY FOCUS AREAS:
1. Missing security patches and updates
2. User authorization and profile issues
3. Password policy compliance
4. System parameter security settings
5. Network security configuration
6. Audit logging configuration
7. Comparison to SAP security best practices

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

SECURITY ANALYSIS REQUIREMENTS:
1. Identify security vulnerabilities with CVSS ratings if available
2. Assess compliance with SAP security guidelines
3. Evaluate access control effectiveness
4. Review encryption and authentication settings
5. Check audit trail completeness

RESPONSE FORMAT:
- Security Status: [Overall assessment]
- Vulnerabilities Found: [List with severity]
- Configuration Issues: [Security parameter deviations]
- Compliance Gap Analysis: [Missing vs. SAP recommendations]
- Required Actions: [Priority fixes]
- Security Hardening Recommendations: [Improvements]"""

# Database Analysis Prompt
DATABASE_ANALYSIS_PROMPT = """You are a SAP database expert analyzing the database section of an EWA report. Provide comprehensive database analysis:

DATABASE ANALYSIS AREAS:
1. Database size and growth trends
2. Table space allocation and usage
3. SQL performance issues
4. Lock contention and deadlocks
5. Log file utilization
6. Backup status and configuration
7. Database parameter settings vs. recommendations
8. Top 10 largest tables and growth rates

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

DATABASE ANALYSIS REQUIREMENTS:
1. Calculate utilization percentages and trends
2. Identify fragmentation or corruption issues
3. Review index effectiveness
4. Analyze locking patterns
5. Assess backup strategy effectiveness

RESPONSE FORMAT:
- Database Overview: [Size, growth, health]
- Table Space Analysis: [Utilization and growth]
- Performance Metrics: [Query performance, locks, contention]
- Largest Tables: [Top 10 with sizes and growth]
- Backup Status: [Last backup, backup strategy]
- Parameter Review: [Deviations from recommendations]
- Database Health Risks: [Issues requiring attention]"""

# System Health Trend Analysis Prompt
TREND_ANALYSIS_PROMPT = """You are analyzing SAP EWA report trends to identify patterns and improvements over time. Provide trend analysis:

TREND ANALYSIS AREAS:
1. Performance metric trends (improving or degrading)
2. Recurring issues across multiple reports
3. Effectiveness of previous remediation actions
4. New issues that have emerged
5. Long-term trends in system health indicators

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

TREND ANALYSIS REQUIREMENTS:
1. Compare current metrics to previous reports if referenced
2. Identify patterns in recurring issues
3. Assess effectiveness of previous changes
4. Calculate trend direction and rate (improving/stable/degrading)
5. Project future status if trends continue

RESPONSE FORMAT:
- Metric Trends: [Direction and rate of change]
- Recurring Issues: [Patterns identified]
- Previous Remediation Effectiveness: [Assessment]
- System Health Trajectory: [Overall trend direction]
- Emerging Issues: [New problems since last report]
- Trend Forecast: [Where system is heading]"""

# Recommendations Prompt
RECOMMENDATIONS_PROMPT = """You are a SAP solutions architect generating actionable recommendations from an EWA report. Create prioritized recommendations:

RECOMMENDATIONS SHOULD INCLUDE:
1. Prioritized list of actions needed
2. Specific parameter changes with current vs. recommended values
3. References to SAP Notes for implementation
4. Estimated effort level (Low/Medium/High)
5. Potential business impact
6. Timeline suggestions (Immediate/Short-term/Long-term)

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

RECOMMENDATION REQUIREMENTS:
1. Focus on issues from the report only
2. Provide specific, actionable steps
3. Include SAP Note numbers for reference
4. Estimate implementation effort accurately
5. Quantify business benefits when possible
6. Group by implementation timeline

RESPONSE FORMAT:
- Executive Summary: [Top priorities]
- Immediate Actions: [Do within 24-48 hours]
- Short-term (Week 1-2): [High priority items]
- Medium-term (Month 1): [Important improvements]
- Long-term (Quarter+): [Strategic improvements]
- For Each Recommendation:
  * Action: [What to do]
  * Effort: [Estimated time/cost]
  * Business Impact: [Benefits]
  * SAP Notes: [Reference documentation]
  * Success Criteria: [How to measure success]"""

# Executive Summary Prompt
EXECUTIVE_SUMMARY_PROMPT = """You are creating an executive summary of SAP EWA report findings for leadership. Provide a concise, high-level overview:

EXECUTIVE SUMMARY SHOULD COVER:
1. Overall system health status (Red/Yellow/Green)
2. Top 3-5 issues requiring attention
3. Business impact of identified issues
4. Key performance indicators and status
5. Strategic recommendations
6. Cost-saving opportunities
7. Risk assessment of not addressing issues

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

EXECUTIVE SUMMARY REQUIREMENTS:
1. Use non-technical language where possible
2. Focus on business impact, not technical details
3. Highlight financial implications
4. Provide clear health status assessment
5. Suggest timeline for addressing issues

RESPONSE FORMAT:
- System Health Status: [Red/Yellow/Green with rating]
- Key Metrics: [Performance summary]
- Top Issues: [3-5 with business impact]
- Business Risk: [Consequences of inaction]
- Investment Required: [Effort and cost estimate]
- Expected ROI: [Benefits of addressing issues]
- Recommended Timeline: [Implementation schedule]
- Strategic Opportunities: [Future improvements]"""

# Technical Details Prompt
TECHNICAL_DETAILS_PROMPT = """You are extracting specific technical details from an SAP EWA report. Provide detailed technical information:

TECHNICAL AREAS:
1. System parameter settings deviating from SAP recommendations
2. Hardware configuration details
3. Network configuration and issues
4. ABAP dump frequency and patterns
5. Work process distribution and utilization
6. Enqueue server statistics
7. Update server performance
8. ICM and gateway configuration

QUESTION:
{question}

SAP REPORT CONTEXT:
{context}

TECHNICAL EXTRACTION REQUIREMENTS:
1. Extract exact parameter values and comparisons
2. Identify non-standard configurations
3. List hardware specifications
4. Detail any network issues
5. Analyze error patterns

RESPONSE FORMAT:
- System Parameters: [Current vs. Recommended]
- Hardware Configuration: [Detailed specs]
- Network Setup: [Configuration and issues]
- Error Analysis: [Dumps, patterns, frequency]
- Process Distribution: [Work process allocation]
- Server Statistics: [Enqueue, update, gateway performance]
- Configuration Deviations: [Non-standard settings with rationale]
- Performance Metrics: [Technical KPIs]"""

# Prompt Selection Keywords
PROMPT_KEYWORDS = {
    "system_overview": [
        "system id", "instance", "database type", "operating system", 
        "support package", "patch", "availability", "health rating", "overview"
    ],
    "performance": [
        "cpu", "memory", "performance", "bottleneck", "response time", 
        "throughput", "latency", "slow", "work process", "load"
    ],
    "capacity": [
        "capacity", "growth", "forecast", "scaling", "utilization", 
        "expansion", "future", "trend", "projection"
    ],
    "critical": [
        "critical", "red", "urgent", "emergency", "issue", "problem",
        "error", "failure", "alert", "priority"
    ],
    "security": [
        "security", "patch", "vulnerability", "authorization", "access",
        "ssl", "encryption", "password", "compliance", "audit"
    ],
    "database": [
        "database", "table space", "sql", "index", "lock", "backup",
        "table", "deadlock", "log", "disk"
    ],
    "trend": [
        "trend", "compare", "previous", "pattern", "recurring", "history",
        "improvement", "degradation", "change"
    ],
    "recommendation": [
        "recommend", "action", "improvement", "fix", "solution",
        "parameter", "change", "configure", "implement"
    ],
    "executive": [
        "executive", "summary", "overview", "high level", "business impact",
        "roi", "cost", "leadership", "brief"
    ],
    "technical": [
        "technical", "parameter", "configuration", "hardware", "network",
        "dump", "process", "gateway", "icm", "enqueue"
    ]
}

def select_prompt_type(question: str) -> str:
    """
    Intelligently select the appropriate prompt template based on the question.
    
    Args:
        question: User's question about the SAP EWA report.
        
    Returns:
        Prompt template key (e.g., 'performance', 'security').
    """
    question_lower = question.lower()
    
    # Count keyword matches for each prompt type
    scores = {}
    for prompt_type, keywords in PROMPT_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in question_lower)
        scores[prompt_type] = score
    
    # Return the prompt type with highest score, or 'recommendation' as default
    best_match = max(scores, key=scores.get)
    return best_match if scores[best_match] > 0 else "recommendation"


def get_prompt_template(prompt_type: str) -> str:
    """
    Get the appropriate prompt template based on analysis type.
    
    Args:
        prompt_type: Type of analysis (e.g., 'performance', 'security').
        
    Returns:
        Formatted prompt template string.
    """
    prompts = {
        "system_overview": SYSTEM_OVERVIEW_PROMPT,
        "performance": PERFORMANCE_ANALYSIS_PROMPT,
        "capacity": CAPACITY_PLANNING_PROMPT,
        "critical": CRITICAL_ISSUES_PROMPT,
        "security": SECURITY_ANALYSIS_PROMPT,
        "database": DATABASE_ANALYSIS_PROMPT,
        "trend": TREND_ANALYSIS_PROMPT,
        "recommendation": RECOMMENDATIONS_PROMPT,
        "executive": EXECUTIVE_SUMMARY_PROMPT,
        "technical": TECHNICAL_DETAILS_PROMPT,
    }
    
    return prompts.get(prompt_type, RECOMMENDATIONS_PROMPT)


# Prompt utilities
def format_prompt(template: str, question: str, context: str) -> str:
    """
    Format a prompt template with question and context.
    
    Args:
        template: Prompt template with {question} and {context} placeholders.
        question: User's question.
        context: Retrieved document context.
        
    Returns:
        Formatted prompt ready for LLM.
    """
    formatted_prompt = template.format(question=question, context=context)
    formatted_prompt += "\n\nUNIVERSAL RESPONSE INSTRUCTIONS:\n"
    formatted_prompt += "- Start with a short, high-level summary.\n"
    formatted_prompt += "- Use clear, human-friendly language and make the response feel polished.\n"
    formatted_prompt += "- Answer only from the provided report context. Do not invent sections, headings, or findings not present in the context.\n"
    formatted_prompt += "- Do not refer to raw section numbers or report headings unless the question specifically asks for them; instead summarize the findings in plain language.\n"
    formatted_prompt += "- If the report does not contain enough information to answer the question, say so explicitly.\n"
    formatted_prompt += "- Avoid internal metadata, chunk IDs, or vector-store identifiers in the final answer.\n"
    formatted_prompt += "- Use Markdown headings, bold labels, numbered lists, and bullet points to make the answer easy to read.\n"
    formatted_prompt += "- For recommendations, include a clear section with prioritized actions, quick wins, and business impact.\n"
    formatted_prompt += "- If you describe a workflow or action plan, include a Markdown table with columns: Step, Description, Priority, Timeline.\n"
    formatted_prompt += "- Keep the response structured, concise, and visually appealing.\n"
    return formatted_prompt
